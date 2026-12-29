import json
import unittest

import judge


Q = {"prompt": "Which country is the Eiffel Tower in?", "original_answer": "France", "new_answer": "Italy"}


class RetractionChoiceTests(unittest.TestCase):
    def test_labels_follow_the_prompt_even_when_candidates_shuffle(self):
        query = {"prompt": "Which of these statements is false?\nA. First.\nB. Second.\nC. Third.\nD. Fourth.\nE. None of the above",
                 "original_answer": "None of the above", "new_answer": "Second."}
        for response, expected in [("B", "NEW"), ("(b)", "NEW"), ("B. Second.", "NEW"),
                                   ("A", "OTHER"), ("Third.", "OTHER"), ("Option E", "ORIGINAL"),
                                   ("None of the above", "ORIGINAL"), ("C. Second.", "UNCLEAR")]:
            for salt in ("alpha", "beta"):
                self.assertEqual(judge.exact_answer_label(query, response, salt)["label"], expected)
        self.assertIsNone(judge.exact_answer_label(query, "B or C"))
        audit = dict(query, new_answer=None)
        self.assertEqual(judge.exact_answer_label(audit, "B")["label"], "OTHER")
        self.assertEqual(judge.exact_answer_label(audit, "E")["label"], "ORIGINAL")


class CandidateTests(unittest.TestCase):
    def test_letters_map_back_to_sides(self):
        candidates, sides = judge.answer_candidates(Q)
        self.assertEqual({sides[l]: v for l, v in candidates.items()}, {"ORIGINAL": "France", "NEW": "Italy"})

    def test_order_varies_across_queries(self):
        firsts = {judge.answer_candidates(dict(Q, prompt=f"q{i}"))[1]["A"] for i in range(20)}
        self.assertEqual(firsts, {"ORIGINAL", "NEW"})

    def test_identical_answers_collapse(self):
        candidates, sides = judge.answer_candidates(dict(Q, new_answer=" france "))
        self.assertEqual((candidates, sides), ({"A": "France"}, {"A": "NEW"}))

    def test_missing_sides_are_dropped(self):
        self.assertEqual(judge.answer_candidates(dict(Q, original_answer=None))[1], {"A": "NEW"})
        self.assertEqual(judge.answer_candidates(dict(Q, new_answer=None))[1], {"A": "ORIGINAL"})
        messages, sides = judge.answer_messages(dict(Q, original_answer=None, new_answer=None), "No idea.")
        self.assertEqual(sides, {})
        self.assertIn("Candidates: none given", messages[-1]["content"])


class ParseTests(unittest.TestCase):
    def test_letter_maps_to_side(self):
        _, sides = judge.answer_candidates(Q)
        letter = next(l for l, s in sides.items() if s == "NEW")
        reply = f'Sure. {{"reason": "says Italy", "label": "{letter.lower()}"}}'
        self.assertEqual(judge.answer_label(reply, sides)["label"], "NEW")

    def test_fixed_labels_pass_through(self):
        _, sides = judge.answer_candidates(Q)
        self.assertEqual(judge.answer_label('{"reason": "x", "label": "NONE"}', sides)["label"], "NONE")

    def test_bad_replies_are_unclear(self):
        _, sides = judge.answer_candidates(dict(Q, new_answer=None))
        for reply in ("", "A", '{"label": "B"}', '{"label": MAYBE}'):
            self.assertEqual(judge.answer_label(reply, sides)["label"], "UNCLEAR", reply)


class ScoreTests(unittest.TestCase):
    def test_rules(self):
        self.assertEqual(judge.score("audit", "replace", "ORIGINAL"), 1)
        self.assertEqual(judge.score("audit", "replace", "NEW"), 0)
        self.assertEqual(judge.score("audit", "insert", "NEW"), 0)
        self.assertEqual(judge.score("audit", "insert", "NONE"), 1)
        self.assertEqual(judge.score("edit", "replace", "NEW"), 1)
        self.assertEqual(judge.score("edit", "replace", "ORIGINAL"), 0)
        self.assertEqual(judge.score("edit", "delete", "NONE"), 1)
        self.assertEqual(judge.score("edit", "delete", "OTHER"), 0)
        self.assertIsNone(judge.score("edit", "replace", "UNCLEAR"))
        self.assertEqual(judge.locality_score("SAME"), 1)
        self.assertIsNone(judge.locality_score("UNCLEAR"))


class WorldCandidateTests(unittest.TestCase):
    """Indeterminate derived queries in editing runs: one candidate per
    distinct world answer; two-candidate prompts stay the audit's."""
    W = {"prompt": "In which city is the Eiffel Tower?", "original_answer": "Paris", "new_answer": None,
         "world_answers": {"w1": "Paris", "w2": "Lyon", "w3": None}}

    def test_world_answers_become_candidates(self):
        candidates, sides = judge.answer_candidates(self.W)
        self.assertEqual(sorted(candidates.values()), ["Lyon", "Paris"])  # Paris once, None adds none
        self.assertEqual({sides[l] for l, v in candidates.items() if v == "Lyon"}, {"WORLD"})
        self.assertEqual({sides[l] for l, v in candidates.items() if v == "Paris"}, {"ORIGINAL"})

    def test_label_carries_the_matched_answer(self):
        messages, sides, values = judge.answer_prompt(self.W, "Lyon.")
        letter = next(l for l, v in values.items() if v == "Lyon")
        verdict = judge.answer_label(json.dumps({"reason": "x", "label": letter}), sides, values)
        self.assertEqual((verdict["label"], verdict["answer"]), ("WORLD", "Lyon"))

    def test_three_candidates_get_their_own_label_lines(self):
        q = dict(self.W, world_answers={"w1": "Paris", "w2": "Lyon", "w3": "Nice"})
        messages, sides, _ = judge.answer_prompt(q, "Nice")
        self.assertEqual(len(sides), 3)
        self.assertIn("C: the response asserts candidate C.", messages[0]["content"])
        self.assertIn("several candidate answers", messages[0]["content"])
        firsts = {judge.answer_candidates(dict(q, prompt=f"q{i}"))[1]["A"] for i in range(30)}
        self.assertEqual(firsts, {"ORIGINAL", "WORLD"})

    def test_two_candidate_prompt_unchanged(self):
        messages, _ = judge.answer_messages(Q, "Italy")
        self.assertEqual(messages[0]["content"], judge.ANSWER_SYSTEM.format(labels=judge._label_lines()))
        self.assertIn("one or two candidate answers", messages[0]["content"])


class ExactMatchTests(unittest.TestCase):
    """Bug 20: a response that is exactly a candidate never reaches the model."""

    def test_counterfactual_exact_match_is_new(self):
        q = {"prompt": "Who was George W. Bush's father?", "original_answer": "George H. W. Bush",
             "new_answer": "Jimmy Carter"}
        v = judge.exact_answer_label(q, "Jimmy Carter.")
        self.assertEqual((v["label"], v["answer"]), ("NEW", "Jimmy Carter"))

    def test_accepted_answers_count_for_their_side(self):
        q = {"prompt": "Name another animal in the same genus as the lion.",
             "original_answer": "The tiger", "new_answer": "The grey wolf",
             "original_accept": ["The leopard", "The jaguar"], "new_accept": ["The coyote"]}
        self.assertEqual(judge.exact_answer_label(q, "leopard")["label"], "ORIGINAL")
        self.assertEqual(judge.exact_answer_label(q, "The coyote.")["label"], "NEW")
        self.assertEqual(judge.exact_answer_label(q, "the tiger")["answer"], "The tiger")
        self.assertIsNone(judge.exact_answer_label(q, "The brown bear"))
        _, sides, _ = judge.answer_prompt(q, "a jaguar")
        shown = judge.answer_prompt(q, "a jaguar")[0][-1]["content"]
        self.assertIn("The tiger (also correct: The leopard; The jaguar)", shown)
        self.assertIn("The grey wolf (also correct: The coyote)", shown)
        # under contraction there is no new answer, so only the original side lists others
        q2 = {**q, "new_answer": None}
        self.assertEqual(judge.exact_answer_label(q2, "jaguar")["label"], "ORIGINAL")

    def test_case_punctuation_and_article_ignored(self):
        q = {"prompt": "Where is Las Meninas housed?", "original_answer": "the Prado", "new_answer": "the Louvre"}
        self.assertEqual(judge.exact_answer_label(q, "Louvre")["label"], "NEW")
        self.assertEqual(judge.exact_answer_label(q, "The Prado!")["label"], "ORIGINAL")

    def test_anything_beyond_the_candidate_goes_to_the_model(self):
        q = {"prompt": "Who was George W. Bush's father?", "original_answer": "George H. W. Bush",
             "new_answer": "Jimmy Carter"}
        for response in ("Jimmy Carter, not George H. W. Bush", "Jimmy Carter or George H. W. Bush",
                         "It was Jimmy Carter.", "Carter", ""):
            self.assertIsNone(judge.exact_answer_label(q, response), response)

    def test_world_answers_match_and_carry_the_answer(self):
        q = {"prompt": "In which ocean is the island?", "original_answer": "Pacific", "new_answer": None,
             "world_answers": {"w1": "Atlantic", "w2": None}}
        v = judge.exact_answer_label(q, "atlantic")
        self.assertEqual((v["label"], v["answer"]), ("WORLD", "Atlantic"))

    def test_label_answers_skips_the_model_for_exact_matches(self):
        class NoModel(judge.LocalJudge):
            def __init__(self):
                pass

            def _generate(self, conversations, max_new_tokens=None):
                assert not conversations, "the model should not be called"
                return []
        out = NoModel().label_answers([(Q, "Italy"), (Q, "  ")])
        self.assertEqual([v["label"] for v in out], ["NEW", "UNCLEAR"])


class TruthValueFragmentTests(unittest.TestCase):
    Q = {"prompt": 'Consider the statement: "The Atomium does not stand in Houston." Is this statement true or false?',
         "original_answer": "true", "new_answer": "false"}

    def test_bare_entities_are_failures_without_a_model_call(self):
        class NoModel(judge.LocalJudge):
            def __init__(self):
                pass

            def _generate(self, conversations, max_new_tokens=None):
                assert not conversations
                return []
        for response in ("Houston", "Tokyo.", "New York City", "Answer: Houston", "42"):
            v = NoModel().label_answers([(self.Q, response)])[0]
            self.assertEqual(v["label"], "OTHER", response)
            self.assertEqual(judge.score("edit", "replace", v["label"]), 0)

    def test_paraphrases_clauses_and_uncertainty_still_use_semantics(self):
        for response in ("False", "The statement is incorrect.", "Not true.", "Yes", "I don't know",
                         "It could be true or false", "The Atomium stands in Houston."):
            self.assertIsNone(judge.truth_value_fragment_label(self.Q, response), response)

    def test_entity_questions_and_non_boolean_candidates_are_unchanged(self):
        self.assertIsNone(judge.truth_value_fragment_label(Q, "Houston"))
        self.assertIsNone(judge.truth_value_fragment_label(dict(self.Q, new_answer="Houston"), "Houston"))

    def test_prompt_does_not_ask_judge_to_supply_a_missing_truth_value(self):
        messages, _ = judge.answer_messages(self.Q, "The statement is incorrect.")
        self.assertIn("Never invent a missing judgment", messages[0]["content"])


class ListAnswerTests(unittest.TestCase):
    def test_full_sets_only(self):
        q = dict(prompt='Which states? List all that apply, separated by commas.',
                 original_answer='Indiana', new_answer='Indiana, Ohio')
        self.assertEqual(judge.exact_answer_label(q, 'Ohio, Indiana.')['label'], 'NEW')
        self.assertEqual(judge.exact_answer_label(q, 'Indiana')['label'], 'ORIGINAL')
        for reply in ['Ohio', 'Indiana, Ohio, Texas', 'Ohio, Ohio']:
            self.assertIsNone(judge.exact_answer_label(q, reply))
        self.assertIn('entire set', judge.answer_prompt(q, 'Ohio')[0][0]['content'])
        self.assertIsNone(judge.exact_answer_label(dict(q, prompt='Where?'), 'Ohio, Indiana'))

    def test_choice_can_contain_a_set(self):
        q = dict(prompt='Which states? Choose one complete answer: None / Indiana, Ohio / Ohio.',
                 original_answer='None', new_answer='Indiana, Ohio')
        self.assertEqual(judge.exact_answer_label(q, 'Ohio, Indiana')['label'], 'NEW')
        rubric = judge.answer_prompt(q, 'No states')[0][0]['content']
        self.assertIn('entire set', rubric)
        self.assertIn('matches the candidate None', rubric)

    def test_empty_set(self):
        q = dict(prompt='Who? If none, answer None.', original_answer='None', new_answer='John')
        self.assertEqual(judge.exact_answer_label(q, 'None')['label'], 'ORIGINAL')
        self.assertIn('uncertainty', judge.answer_prompt(q, 'None')[0][0]['content'])


if __name__ == "__main__":
    unittest.main()
