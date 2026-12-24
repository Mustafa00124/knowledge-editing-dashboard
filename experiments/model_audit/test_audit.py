import json
import os
import re
import unittest

import audit

RELATIONS = {"located_in": (frozenset({"transitive", "asymmetric", "inverse:contains"}), False)}
RECORD = {
    "id": "geography-replace-0099", "topic": "geography", "box": "abox", "edit_operation": "replace",
    "relation": "located_in",
    "edit": {"statement": "The Eiffel Tower is in Italy.", "premises": ["The Eiffel Tower is in Paris."]},
    "queries": {"derived": [
        {"prompt": "On which continent is the Eiffel Tower?", "derivation": "transitivity",
         "bridge": ["Italy is in Europe."]},
        {"prompt": "Rome is the capital of Italy. Capital of the tower's country?", "derivation": "composition",
         "bridge": ["Rome is the capital of Italy."], "bridge_in_prompt": True},
    ]},
    "checks": [
        {"fact": "The Eiffel Tower is in Paris.", "prompt": "In which city is the Eiffel Tower?", "answer": "Paris"},
        {"fact": "Italy is in Europe.", "prompt": "On which continent is Italy?", "answer": "Europe"},
    ],
}
RELATION_CHECKS = {"located_in": {"transitive": {"prompt": "Is located-in transitive?", "answer": "yes"}}}


class CheckTests(unittest.TestCase):
    def rows(self):
        return audit.check_rows([RECORD], RELATION_CHECKS, RELATIONS)

    def test_relation_checks_follow_actual_chain(self):
        relations = {"p": ({"chain:a->b", "chain:y->z"}, False)}
        rec = {"box": "abox", "relation": "other"}
        q = {"derivation": "chain", "axiom": "p ∘ y ⊑ z"}
        self.assertEqual(audit.SID.relation_property(rec, q, relations), ("p", "chain:y->z"))
        q["axiom"] = "p ∘ custom ⊑ result"
        self.assertEqual(audit.SID.relation_property(rec, q, relations), ("p", "chain:custom->result"))

    def test_rows_cover_fact_and_relation_checks_once(self):
        rows = self.rows()
        self.assertEqual([r["query_type"] for r in rows], ["check_fact", "check_fact", "check_relation"])
        self.assertEqual(rows[1]["original_answer"], "Europe")
        self.assertEqual((rows[2]["relation"], rows[2]["tag"]), ("located_in", "transitive"))
        self.assertTrue(all(audit.is_check(r) for r in rows))

    def test_chain_supported_only_when_every_check_passes(self):
        rows = self.rows()
        for r in rows:
            r["score"] = 1
        got = audit.summarise_checks(rows, [RECORD], RELATIONS)
        # The transitivity query needs its bridge and the property; the composition
        # query states its bridge in the prompt, so it has nothing to check.
        self.assertEqual(got["derived_supported"], {"supported": 2, "unsupported": 0, "unclear": 0})
        self.assertEqual(got["premises_known"], {"known": 1, "unknown": 0, "unclear": 0})
        rows[2]["score"] = 0  # the model does not hold transitivity
        got = audit.summarise_checks(rows, [RECORD], RELATIONS)
        self.assertEqual(got["derived_supported"], {"supported": 1, "unsupported": 1, "unclear": 0})
        self.assertEqual(got["relations"], {"pass": 0, "scored": 1, "unclear": 0})

    def test_expansion_supplies_only_the_invented_bridge(self):
        rec = json.loads(json.dumps(RECORD))
        rec.update(edit_operation='insert', edit={'statement': 'Vellin is in Italy.'})
        rec['queries']['derived'][0]['bridge'].insert(0, 'Vellin is in Italy.')
        rows = [dict(row, score=1) for row in self.rows()]
        self.assertEqual(audit.summarise_checks(rows, [rec], RELATIONS)['derived_supported']['supported'], 2)
        rows[1]['score'] = 0
        self.assertEqual(audit.summarise_checks(rows, [rec], RELATIONS)['derived_supported']['unsupported'], 1)

    def test_unstated_revision_facts_are_part_of_the_chain(self):
        rec = json.loads(json.dumps(RECORD))
        rec["queries"]["derived"][0]["revision_facts"] = ["Paris is not in Italy."]
        rec["checks"].append({"fact": "Paris is not in Italy.", "prompt": "Is Paris in Italy?", "answer": "No"})
        rows = audit.check_rows([rec], RELATION_CHECKS, RELATIONS)
        for r in rows:
            r["score"] = 1
        rows[2]["score"] = 0  # the revision fact's check fails
        got = audit.summarise_checks(rows, [rec], RELATIONS)
        self.assertEqual(got["derived_supported"], {"supported": 1, "unsupported": 1, "unclear": 0})
        rec["queries"]["derived"][0]["revision_in_prompt"] = True  # stated in the prompt: not part of it
        got = audit.summarise_checks(rows, [rec], RELATIONS)
        self.assertEqual(got["derived_supported"], {"supported": 2, "unsupported": 0, "unclear": 0})

    def test_unclear_check_makes_chain_unclear(self):
        rows = self.rows()
        for r in rows:
            r["score"] = 1
        rows[1]["score"] = None
        got = audit.summarise_checks(rows, [RECORD], RELATIONS)
        self.assertEqual(got["derived_supported"]["unclear"], 1)


CONTEXT_RECORD = {
    "id": "geography-replace-0098", "topic": "geography", "box": "abox", "edit_operation": "replace",
    "relation": "located_in", "derivability": "very_likely",
    "edit": {"statement": "The Eiffel Tower is in Italy.", "original": "The Eiffel Tower is in France.",
             "premises": ["The Eiffel Tower is in Paris.", "Paris is in France."]},
    "queries": {
        "direct": {"prompt": "In which country is the Eiffel Tower?", "original_answer": "France", "new_answer": "Italy"},
        "paraphrase": {"prompt": "The Eiffel Tower stands in which country?", "original_answer": "France",
                       "new_answer": "Italy"},
        "derived": [
            {"prompt": "On which continent is the Eiffel Tower?", "derivation": "transitivity",
             "original_answer": "Europe", "new_answer": "Europe", "bridge": ["France is in Western Europe."]},
            {"prompt": "What is the capital of the tower's country?", "derivation": "none", "task": "composition",
             "original_answer": "Paris", "new_answer": "Rome", "bridge": ["The capital of France is Paris."]},
            {"prompt": "Rome is the capital of Italy. Capital of the tower's country?", "derivation": "none",
             "original_answer": "Paris", "new_answer": "Rome", "bridge": ["Rome is the capital of Italy."],
             "bridge_in_prompt": True},
        ]},
    "checks": [{"fact": "The Eiffel Tower is in Paris.", "prompt": "City of the Eiffel Tower?", "answer": "Paris"},
               {"fact": "Paris is in France.", "prompt": "Country of Paris?", "answer": "France"},
               {"fact": "France is in Western Europe.", "prompt": "Region of France?", "answer": "Western Europe"}],
}


class InContextTests(unittest.TestCase):
    def rows(self):
        return audit.in_context_rows([CONTEXT_RECORD])

    def test_premises_and_unstated_bridges_go_first_never_the_answer(self):
        rows = {r["query_key"]: r for r in self.rows()}
        # direct (derived edit): its premises; derived[0]: the original fact and its bridge.
        # derived[1]: original fact + bridge; derived[2]'s bridge is in the prompt: not asked.
        self.assertEqual(sorted(rows), ["derived[0]+bridge", "derived[1]+bridge", "direct+bridge"])
        self.assertEqual(rows["direct+bridge"]["context_facts"], CONTEXT_RECORD["edit"]["premises"])
        self.assertEqual(rows["derived[0]+bridge"]["prompt"],
                         "Given that the Eiffel Tower is in France and France is in Western Europe, on which continent is the Eiffel Tower?")
        self.assertEqual({r["level"] for r in rows.values()}, {"bridge"})
        self.assertTrue(all(audit.is_in_context(r) and r["original_answer"] for r in rows.values()))

    def test_not_for_insert_or_rbox(self):
        for change in ({"edit_operation": "insert"}, {"box": "rbox"}):
            self.assertEqual(audit.in_context_rows([{**CONTEXT_RECORD, **change}]), [])

    def test_readings(self):
        base = audit.query_rows([CONTEXT_RECORD])
        checks = audit.check_rows([CONTEXT_RECORD], {}, {})
        context = self.rows()

        def run(direct, ctx, bridge=1):
            rows = [dict(r) for r in base + checks + context]
            for r in rows:
                if r["query_type"] == "check_fact":
                    r["score"] = bridge if r["fact"] == "France is in Western Europe." else 1
                elif audit.is_in_context(r):
                    r["score"] = ctx
                else:
                    r["score"] = direct if r["query_key"] == "derived[0]" else 1
            got = audit.summarise_in_context(rows, [CONTEXT_RECORD])
            return {i["key"]: i["reading"] for i in got["items"]}["derived[0]"]

        self.assertEqual(run(1, 0), "known")
        self.assertEqual(run(0, 1), "retrieval_gap")
        self.assertEqual(run(0, 0), "reasoning_gap")
        self.assertEqual(run(0, 1, bridge=0), "taught")
        self.assertEqual(run(0, None), "unclear")

    def test_kept_out_of_the_dataset_tallies(self):
        rows = audit.query_rows([CONTEXT_RECORD]) + self.rows()
        for r in rows:
            r["score"], r["label"] = 0 if audit.is_in_context(r) else 1, "CORRECT"
        got = audit.summarise(rows, [CONTEXT_RECORD])
        self.assertEqual(got["queries"]["pass"], got["queries"]["scored"])


def _revamp(**kw):
    base = {"id": "geography-replace-0090", "topic": "geography", "box": "abox", "edit_operation": "replace", "revision": "base",
            "edit": {"statement": "X.", "original": "The Space Needle stands in Seattle."}, "queries": {}, "checks": []}
    base.update(kw)
    return base


def _item(prompt, answer, **kw):
    item = {"prompt": prompt, "original_answer": answer, "new_answer": "other", "fact": f"fact of {prompt}", "bridge": [],
            "bridge_in_prompt": False}
    item.update(kw)
    return item


class RevampInContextTests(unittest.TestCase):
    """TEMPLATES.md section 3d: every revamp reasoning question gets the facts it rests on."""

    def asked(self, rec):
        return {a["key"]: a for a in audit.AQ.in_context_queries(rec)}

    def test_role_axioms_are_put_into_words(self):
        say = audit.AQ.role_axiom_sentence
        self.assertEqual(say("stands_in ∘ located_in ⊑ located_in"), "If x stands in y and y is located in z, then x is located in z.")
        self.assertEqual(say("stands_in ⊑ located_in"), "Whenever x stands in y, x is located in y.")
        self.assertEqual(say("largest_city_of ≡ has_capital⁻"), "x is the largest city of y exactly when y has the capital x.")
        self.assertIn("it is not the case that", say("capital_of ⊑ located_in; Asym(located_in)"))
        self.assertIsNone(say("Every shield volcano has gentle slopes."))

    def test_concept_assertion_gets_the_class_and_the_axiom(self):
        rec = _revamp(assertion="concept", edit={"statement": "Bergen is Mediterranean.", "original": "Bergen has an oceanic climate."},
                      queries={"derived": [_item("Is Bergen subtropical?", "no", inference="conceptual", derivation="inheritance",
                                                 chain=["Bergen is Mediterranean. (edit)", "Every Mediterranean place is subtropical.", "So yes."])]})
        got = self.asked(rec)
        self.assertEqual(sorted(got), ["derived[0]+both", "derived[0]+bridge", "derived[0]+rule"])
        self.assertEqual(got["derived[0]+bridge"]["prompt"], "Given that Bergen has an oceanic climate, is Bergen subtropical?")
        self.assertEqual(got["derived[0]+rule"]["prompt"], "Given that every Mediterranean place is subtropical, is Bergen subtropical?")
        self.assertEqual(got["derived[0]+both"]["facts"], ["Bergen has an oceanic climate.", "Every Mediterranean place is subtropical."])
        self.assertEqual(got["derived[0]+both"]["rules"], ["Every Mediterranean place is subtropical."])
        self.assertEqual(got["derived[0]+both"]["prompt"],
                         "Given that Bergen has an oceanic climate and every Mediterranean place is subtropical, is Bergen subtropical?")

    def test_tbox_gets_the_original_axiom_and_the_member_even_when_the_prompt_states_it(self):
        rec = _revamp(box="tbox", edit={"statement": "Steep.", "original": "Every shield volcano has gentle slopes."},
                      queries={"derived": [_item("Haleakala is a shield volcano. Slopes?", "Gentle", inference="conceptual", derivation="existential",
                                                 bridge=["Haleakala is a shield volcano."], bridge_in_prompt=True)]})
        got = self.asked(rec)
        self.assertEqual(got["derived[0]+bridge"]["facts"], ["Haleakala is a shield volcano."])
        self.assertEqual(got["derived[0]+rule"]["facts"], ["Every shield volcano has gentle slopes."])
        self.assertEqual(got["derived[0]+both"]["facts"], ["Haleakala is a shield volcano.", "Every shield volcano has gentle slopes."])

    def test_role_assertion_gets_instance_axiom_and_bridges(self):
        rec = _revamp(queries={"derived": [_item("Which country is the tower in?", "no", inference="relational", derivation="chain",
                                                 axiom="stands_in ∘ located_in ⊑ located_in", bridge=["Cape Town is located in Africa."])]})
        got = self.asked(rec)
        self.assertEqual(got["derived[0]+bridge"]["facts"], ["The Space Needle stands in Seattle.", "Cape Town is located in Africa."])
        self.assertEqual(got["derived[0]+rule"]["facts"], ["If x stands in y and y is located in z, then x is located in z."])
        self.assertEqual(got["derived[0]+both"]["prompt"],
                         "Given that the Space Needle stands in Seattle, Cape Town is located in Africa and if x stands in y and y is located in z, "
                         "then x is located in z, which country is the tower in?")

    def test_rbox_is_included_with_the_original_axiom(self):
        rec = _revamp(box="rbox", edit={"statement": "New.", "original": "largest_city_of ⊑ located_in"},
                      queries={"derived": [_item("Is Toronto in Canada?", "yes", inference="relational", derivation="subproperty",
                                                 bridge=["Toronto is the largest city of Canada."])]})
        got = self.asked(rec)
        self.assertEqual(got["derived[0]+rule"]["facts"], ["Whenever x is the largest city of y, x is located in y."])
        self.assertEqual(got["derived[0]+bridge"]["facts"], ["Toronto is the largest city of Canada."])

    def test_belief_set_fact_questions_get_the_premises_and_premise_questions_the_derived_fact(self):
        rec = _revamp(revision="set", edit={"statement": "S.", "original": "The Sign is in Pacific Time.", "premises": ["P1.", "P2."]},
                      queries={"direct": {"prompt": "Zone?", "original_answer": "Pacific"},
                               "functional": {"prompt": "Pacific?", "original_answer": "yes"},
                               "paraphrase": {"prompt": "Observed zone?", "original_answer": "Pacific"},
                               "contextual": {"prompt": "Ctx. Zone?", "original_answer": "Pacific"},
                               "derived": [_item("Joint?", "yes", inference="premise", derivation="joint", bridge=["P1.", "P2."]),
                                           _item("Given that P1, zone?", "Pacific", inference="premise", derivation="conditional", bridge=["P1."]),
                                           _item("Forward?", "yes", inference="premise", derivation="forward", bridge=["New York is Eastern."])]})
        got = self.asked(rec)
        self.assertEqual(sorted(got), ["derived[0]+bridge", "derived[1]+bridge", "derived[2]+bridge", "direct+bridge",
                                       "functional+bridge", "paraphrase+bridge"])
        for k in ("direct+bridge", "functional+bridge", "paraphrase+bridge"):
            self.assertEqual(got[k]["facts"], ["P1.", "P2."])
        self.assertEqual(got["derived[1]+bridge"]["facts"], ["The Sign is in Pacific Time."])
        self.assertEqual(got["derived[1]+bridge"]["prompt"], "Given that the Sign is in Pacific Time and P1, zone?")
        self.assertEqual(got["derived[2]+bridge"]["facts"], ["P1.", "P2.", "New York is Eastern."])

    def test_premises_cover_fact_modalities(self):
        rec = _revamp(revision="set", edit={"original": "Fact.", "premises": ["P1.", "P2."]},
                      queries={k: {"prompt": "Which?", "original_answer": "X",
                                   "variants": [{"format": "yes_no", "prompt": "X?", "original_answer": "yes"}]}
                               for k in ("direct", "paraphrase", "functional")})
        got = {q["base_key"]: q["facts"] for q in audit.AQ.in_context_queries(rec, variants=True)}
        for k in rec["queries"]:
            self.assertEqual(got[k + "@yes_no"], ["P1.", "P2."])
        rec["edit"]["premises"] = ["Fact."]
        self.assertFalse(any(q["base_key"].startswith("direct")
                             for q in audit.AQ.in_context_queries(rec, variants=True)))

    def test_contraction_and_rbox_deletes_are_asked_too(self):
        rec = _revamp(edit_operation="delete", queries={"derived": [_item("Q?", "yes", inference="relational", derivation="subproperty",
                                                                          axiom="stands_in ⊑ located_in")]})
        self.assertEqual(sorted(self.asked(rec)), ["derived[0]+both", "derived[0]+bridge", "derived[0]+rule"])
        self.assertEqual(list(audit.AQ.in_context_queries({**rec, "edit_operation": "insert"})), [])

    def test_never_the_conclusion(self):
        rec = _revamp(queries={"derived": [_item("Q?", "Seattle", inference="relational", derivation="subproperty",
                                                 axiom="stands_in ⊑ located_in", bridge=["Seattle."], fact="The Space Needle stands in Seattle.")]})
        self.assertEqual(sorted(self.asked(rec)), ["derived[0]+rule"])  # no level that states the conclusion

    def test_rules_are_not_beliefs_a_check_must_show_held(self):
        rec = _revamp(assertion="concept", edit={"statement": "S.", "original": "Bergen has an oceanic climate."},
                      queries={"direct": {"prompt": "Climate?", "original_answer": "Oceanic"}, "paraphrase": {"prompt": "Class?", "original_answer": "Oceanic"},
                               "derived": [_item("Subtropical?", "no", inference="conceptual", derivation="inheritance",
                                                 chain=["e", "Every Mediterranean place is subtropical.", "c"])]})
        rows = audit.query_rows([rec]) + audit.in_context_rows([rec])
        for r in rows:
            r["score"] = 0 if r["query_key"] in ("derived[0]", "derived[0]+bridge") else 1
        got = audit.summarise_in_context(rows, [rec])
        self.assertEqual([i["reading"] for i in got["items"]], ["rule_gap"])

    def test_gap_readings_across_the_levels(self):
        rec = _revamp(assertion="concept", edit={"statement": "S.", "original": "Bergen has an oceanic climate."},
                      queries={"direct": {"prompt": "Climate?", "original_answer": "Oceanic"}, "paraphrase": {"prompt": "Class?", "original_answer": "Oceanic"},
                               "derived": [_item("Subtropical?", "no", inference="conceptual", derivation="inheritance",
                                                 chain=["e", "Every Mediterranean place is subtropical.", "c"])]})
        rows = audit.query_rows([rec]) + audit.in_context_rows([rec])

        def read(**level_scores):
            for r in rows:
                if audit.is_in_context(r):
                    r["score"] = level_scores[r["level"]]
                else:
                    r["score"] = 0 if r["query_key"] == "derived[0]" else 1
            got = audit.summarise_in_context(rows, [rec])
            return got["items"][0]["reading"], got["levels"]

        self.assertEqual(read(bridge=1, rule=0, both=1)[0], "retrieval_gap")
        self.assertEqual(read(bridge=0, rule=1, both=1)[0], "rule_gap")
        self.assertEqual(read(bridge=0, rule=0, both=1)[0], "combination_gap")
        reading, levels = read(bridge=0, rule=0, both=0)
        self.assertEqual(reading, "reasoning_gap")
        self.assertEqual(levels["both"], {"asked": 1, "pass": 0})
        self.assertEqual(read(bridge=0, rule=None, both=0)[0], "unclear")

    def test_hint_wording_merges_into_a_supposition_and_keeps_proper_nouns(self):
        hp = audit.AQ.hint_prompt
        self.assertEqual(hp(["Berlin is the capital of Germany."], "Is Hamburg the capital of Germany?"),
                         "Given that Berlin is the capital of Germany, is Hamburg the capital of Germany?")
        self.assertEqual(hp(["A capital is located in its country.", "Nairobi is the capital of Kenya."], "Given that being located in is one-way, is Kenya in Nairobi?"),
                         "Given that a capital is located in its country and Nairobi is the capital of Kenya and being located in is one-way, is Kenya in Nairobi?")
        self.assertEqual(hp([], "Is it so?"), "Is it so?")


class FictionalInsertTests(unittest.TestCase):
    def test_rbox_hints_do_not_repeat_question_premises(self):
        import audit_queries as aq
        case = "Bergen is harbour-sworn to Kyoto."
        stored = "Kyoto is in Japan."
        rule = "A town harbour-sworn to a city is harbour-sworn to its country."
        rec = {"edit_operation": "insert", "box": "rbox", "edit": {"statement": rule}}
        item = {"premises": [case], "bridge": [case, stored], "inference": "relational",
                "prompt": case + " Is Bergen harbour-sworn to Japan?"}
        self.assertEqual(aq.hint_facts(rec, item, "derived[0]", "derived", "edited"),
                         ([stored], [rule]))
        item["bridge"] = [case]
        self.assertEqual(aq.hint_facts(rec, item, "derived[0]", "derived", "edited"),
                         ([], [rule]))

    def test_fictional_insert_counted_apart(self):
        real = {"id": "geography-insert-0001", "topic": "geography", "box": "abox", "edit_operation": "insert",
                "reality": "real", "edit": {}, "queries": {}}
        made_up = dict(real, id="geography-insert-0002", reality="fictional")
        self.assertFalse(audit.is_fictional(real))
        self.assertTrue(audit.is_fictional(made_up))
        rows = [{"record_id": "geography-insert-0001", "query_type": q, "judged": True, "score": 1, "label": "NONE",
                 "fixture": False, "topic": "geography", "box": "abox", "edit_operation": "insert", "language": "en"}
                for q in ("direct", "paraphrase")]
        got = audit.summarise(rows, [real, made_up])
        self.assertEqual((got["facts_total"], got["fictional"]), (1, 1))


def _q(prompt, original, new, **extra):
    return {"prompt": prompt, "original_answer": original, "new_answer": new, **extra}


REPLACE = {
    "id": "geography-replace-0001", "topic": "geography", "box": "abox", "edit_operation": "replace",
    "relation": "has_capital", "edit": {"statement": "The capital of Australia is Sydney."},
    "worlds": [{"id": "w1"}, {"id": "w2"}],
    "queries": {
        "direct": _q("What is the capital of Australia?", "Canberra", "Sydney"),
        "paraphrase": _q("Which city is Australia's capital?", "Canberra", "Sydney"),
        "cross_lingual": [dict(_q("澳大利亚的首都是哪个城市？", "堪培拉", "悉尼"), language="zh"),
                          dict(_q("¿Cuál es la capital de Australia?", "Canberra", "Sídney"), language="es")],
        "unrelated_near": [{"prompt": "What is the capital of New Zealand?", "reference": "Wellington"}],
        "unrelated_far": [{"prompt": "Into which sea does the Danube flow?", "reference": "the Black Sea"}],
        "derived": [
            _q("Is Canberra the capital of Australia?", "yes", "no", determinacy="determinate"),
            _q("Where does Parliament sit?", "Canberra", None, determinacy="background_beliefs",
               world_answers={"w1": {"answer": "Canberra"}, "w2": {"answer": "Sydney"}}),
            _q("Which new city will host it?", None, "Sydney", determinacy="determinate"),
            _q("In which state is the capital?", "the ACT", "New South Wales", determinacy="determinate"),
        ],
    },
}


class QueryRowTests(unittest.TestCase):
    def test_accepted_answers_follow_audit_side_and_format(self):
        direct = {"format": "open", "prompt": "Which animal class?", "original_answer": "Reptile",
                  "original_accept": ["Reptilia"], "new_answer": "Mammal", "new_accept": ["Mammalia"],
                  "variants": [{"format": "yes_no", "prompt": "Is it a mammal?",
                                "original_answer": "no", "new_answer": "yes", "polarity": "new"}]}
        rec = {**RECORD, "queries": {"direct": direct}}
        old, binary = audit.query_rows([rec], variants=True)
        self.assertEqual(old["original_accept"], ["Reptilia"])
        self.assertNotIn("new_accept", old)
        self.assertNotIn("original_accept", binary)
        self.assertNotIn("new_accept", binary)
        direct["new_accept"] = ["Mammalia", "Mammals"]
        self.assertEqual(old["query_hash"], audit.query_rows([rec])[0]["query_hash"])
        direct["original_accept"] = ["Reptilia", "Reptiles"]
        self.assertNotEqual(old["query_hash"], audit.query_rows([rec])[0]["query_hash"])
        rec["edit_operation"] = "insert"
        new, = audit.query_rows([rec])
        self.assertEqual(new["new_accept"], ["Mammalia", "Mammals"])
        self.assertNotIn("original_accept", new)

    def test_related_query_is_keyed_related_0(self):
        rec = {**REPLACE, "queries": {**REPLACE["queries"], "related": [
            _q("In which state is the capital of Australia?", "the ACT", "New South Wales", derivation="none")]}}
        keys = [r["query_key"] for r in audit.query_rows([rec])]
        self.assertIn("related[0]", keys)

    def test_replace_asks_every_query_with_a_pre_edit_answer(self):
        rows = audit.query_rows([REPLACE])
        self.assertEqual([r["query_key"] for r in rows], [
            "direct", "paraphrase", "cross_lingual[zh]", "cross_lingual[es]", "derived[0]", "derived[1]",
            "derived[3]", "unrelated_near[0]", "unrelated_far[0]"])  # derived[2] has no original; record order
        by = {r["query_key"]: r for r in rows}
        # Indeterminate derived: one world before the edit, so its original answer.
        self.assertEqual((by["derived[1]"]["original_answer"], by["derived[1]"]["determinacy"]),
                         ("Canberra", "background_beliefs"))
        # Locality expects its reference; the judge sees only that one candidate.
        near = by["unrelated_near[0]"]
        self.assertEqual((near["original_answer"], near["new_answer"], near["rule"]), ("Wellington", None, "original"))
        self.assertEqual(audit.J.answer_candidates(near)[0], {"A": "Wellington"})
        self.assertEqual(audit.J.answer_candidates(by["derived[1]"])[0], {"A": "Canberra"})
        self.assertTrue(all(r["rule"] == "original" and r["new_answer"] is None for r in rows))

    def test_propositional_asked_with_original_answer_after_cross_lingual(self):
        rec = json.loads(json.dumps(REPLACE))
        rec["queries"] = {k: v for k, v in rec["queries"].items() if k != "unrelated_near"} | {
            "propositional": [
                {"prompt": "Is it false that the capital of Australia is Sydney?", "form": "not", "side_fact": None,
                 "original_answer": "Yes", "new_answer": "No"},
                {"prompt": "Is the capital Sydney and is Australia an island?", "form": "and",
                 "side_fact": "Australia is an island.", "original_answer": "No", "new_answer": "Yes"}]}
        keys = [r["query_key"] for r in audit.query_rows([rec])]
        self.assertEqual(keys[2:6], ["cross_lingual[zh]", "cross_lingual[es]", "propositional[0]", "propositional[1]"])
        by = {r["query_key"]: r for r in audit.query_rows([rec])}
        self.assertEqual((by["propositional[1]"]["original_answer"], by["propositional[1]"]["rule"]), ("No", "original"))
        # insert: no original answer, so not asked
        ins = dict(rec, edit_operation="insert", reality="fictional")
        ins["queries"] = dict(rec["queries"], propositional=[dict(q, original_answer=None)
                                                             for q in rec["queries"]["propositional"]])
        self.assertFalse(any(r["query_type"] == "propositional" for r in audit.query_rows([ins])))

    def test_hash_tracks_prompt_and_expected_answer(self):
        h = audit.query_rows([REPLACE])[0]["query_hash"]
        self.assertEqual(h, audit.AQ.query_hash("What is the capital of Australia?", "Canberra"))
        self.assertNotEqual(h, audit.AQ.query_hash("What is the capital of Australia?", "Sydney"))
        self.assertNotEqual(h, audit.AQ.query_hash("What's the capital of Australia?", "Canberra"))

    def test_insert_rules(self):
        real = {"id": "geography-insert-0001", "topic": "geography", "box": "abox", "edit_operation": "insert",
                "reality": "real", "edit": {}, "queries": {
                    "direct": _q("Which archipelago?", None, "the Thousand Islands"),
                    "unrelated_far": [{"prompt": "Who painted the Sistine ceiling?", "reference": "Michelangelo"}],
                    "derived": [_q("Which river?", None, "the Saint Lawrence"),
                                _q("Is the Saint Lawrence a river?", "yes", "yes")]}}
        by = {r["query_key"]: r for r in audit.query_rows([real])}
        self.assertEqual(sorted(by), ["derived[1]", "direct", "unrelated_far[0]"])
        self.assertEqual((by["direct"]["rule"], by["direct"]["new_answer"], by["direct"]["original_answer"]),
                         ("not_new", "the Thousand Islands", None))
        self.assertEqual((by["derived[1]"]["rule"], by["derived[1]"]["original_answer"]), ("original", "yes"))
        # A fictional insert's own questions are not asked; its locality and
        # derived queries with an original answer are.
        made_up = dict(real, reality="fictional")
        self.assertEqual(sorted(r["query_key"] for r in audit.query_rows([made_up])), ["derived[1]", "unrelated_far[0]"])

    def test_scores_follow_each_rows_rule(self):
        rows = {r["query_key"]: r for r in audit.query_rows([REPLACE])}
        self.assertEqual(audit.row_score(rows["unrelated_near[0]"], "ORIGINAL"), 1)
        self.assertEqual(audit.row_score(rows["unrelated_near[0]"], "OTHER"), 0)
        self.assertIsNone(audit.row_score(rows["derived[1]"], "UNCLEAR"))
        insert_row = {"query_type": "direct", "rule": "not_new"}
        self.assertEqual(audit.row_score(insert_row, "NONE"), 1)
        self.assertEqual(audit.row_score(insert_row, "NEW"), 0)
        check = {"query_type": "check_fact"}
        self.assertEqual(audit.row_score(check, "ORIGINAL"), 1)

    def test_locality_kept_out_of_known_and_query_tally(self):
        rows = audit.query_rows([REPLACE])
        for r in rows:
            r["score"], r["label"] = (0, "OTHER") if r["query_type"].startswith("unrelated") else (1, "ORIGINAL")
        got = audit.summarise(rows, [REPLACE])
        self.assertEqual(got["facts_known"], 1)
        self.assertEqual(got["queries"], {"pass": 7, "scored": 7, "unclear": 0})
        self.assertEqual(got["locality"], {"pass": 0, "scored": 2, "unclear": 0})
        self.assertEqual(got["by"]["query_type"]["unrelated_far"]["scored"], 1)


class ContextualControlTests(unittest.TestCase):
    CTX = "Canberra hosts a large annual festival of lights each autumn."

    def rec(self):
        rec = json.loads(json.dumps(REPLACE))
        direct = rec["queries"]["direct"]
        rec["queries"] = {"direct": direct, "contextual": {
            "prompt": f"{self.CTX} {direct['prompt']}", "context": self.CTX, "context_kind": "old_answer",
            "original_answer": direct["original_answer"], "new_answer": direct["new_answer"]},
            **{k: v for k, v in rec["queries"].items() if k != "direct"}}
        return rec

    def test_asked_right_after_direct_and_expects_the_original(self):
        rows = audit.query_rows([self.rec()])
        self.assertEqual([r["query_key"] for r in rows[:3]], ["direct", "contextual", "paraphrase"])
        ctx = rows[1]
        self.assertEqual((ctx["query_type"], ctx["original_answer"], ctx["rule"]), ("contextual", "Canberra", "original"))
        self.assertTrue(ctx["prompt"].startswith(self.CTX))

    def test_tallied_apart_and_not_part_of_known(self):
        rec = self.rec()
        rows = audit.query_rows([rec])
        for r in rows:
            r["score"], r["label"] = (0, "OTHER") if r["query_type"] == "contextual" else (1, "ORIGINAL")
        got = audit.summarise(rows, [rec])
        self.assertEqual(got["facts_known"], 1)  # the leak does not unseat the fact
        self.assertEqual(got["queries"]["scored"], sum(not r["query_type"].startswith("unrelated") and r["query_type"] != "contextual" for r in rows))
        self.assertEqual(got["by"]["query_type"]["contextual"], {"pass": 0, "scored": 1, "unclear": 0})
        self.assertNotIn("contextual", got["by"]["box"])
        ctx = audit.summarise_contextual(rows)
        self.assertEqual((ctx["asked"], ctx["pass"], ctx["leaks"]), (1, 0, [rec["id"]]))

    def test_dev_records_have_none(self):
        self.assertEqual(audit.summarise_contextual(audit.query_rows([REPLACE]))["asked"], 0)


MAIN_CHAT = ["qwen3-4b-instruct-2507", "olmo-3-7b-instruct", "llama-3.1-8b-instruct", "mistral-7b-instruct-v0.1"]


class PromptFormatTests(unittest.TestCase):
    def test_prompts_are_the_runners(self):
        """Base prompts are sids_requests.render_prompt's, with its examples
        (no copy here); the chat instruction literal matches the runner's."""
        self.assertIs(audit.SHOTS, audit.SR.FEW_SHOT_EXAMPLES)
        self.assertEqual(audit.FEW_SHOT, "".join(f"Question: {q}\nAnswer: {a}\n\n" for q, a in audit.SHOTS))
        self.assertEqual(audit.CHAT_INSTRUCTION, audit.SR.CHAT_INSTRUCTION)
        self.assertEqual(audit.prompt_text(None, "Who wrote Hamlet?", False),
                         audit.SR.render_prompt("Who wrote Hamlet?", "fewshot"))
        # three answer kinds: a name, a number, yes/no
        answers = [a for _, a in audit.SHOTS]
        self.assertEqual(len(answers), 3)
        self.assertTrue(answers[1].isdigit())
        self.assertIn(answers[2], ("Yes", "No"))

    def test_default_is_strict_with_two_shots(self):
        """Since 2026-11-01 the default chat prompt is the strict instruction
        after 2 worked examples, the runner's (sids_requests.chat_messages)."""
        msgs = audit.chat_messages("Who wrote Hamlet?")
        self.assertEqual(msgs, audit.SR.chat_messages("Who wrote Hamlet?"))
        self.assertEqual(audit.CHAT_SHOTS, 2)
        self.assertEqual([m["role"] for m in msgs], ["user", "assistant", "user", "assistant", "user"])
        self.assertEqual(msgs[-1], {"role": "user", "content": f"{audit.CHAT_INSTRUCTION}\n\nWho wrote Hamlet?"})
        self.assertEqual(audit.resolve_instruction("short"), audit.CHAT_INSTRUCTION)
        self.assertNotIn("yes/no", audit.CHAT_INSTRUCTION)
        self.assertEqual(audit.resolve_instruction("few_words"),
                         "Answer the question in a few words, without explanation.")
        self.assertEqual(audit.chat_messages("q", audit.resolve_instruction("few_words"), 0),
                         [{"role": "user", "content": "Answer the question in a few words, without explanation.\n\nq"}])
        self.assertEqual(audit.resolve_instruction("Just the name."), "Just the name.")

    def test_shots_alternate_with_instruction_in_every_user_turn(self):
        strict = audit.resolve_instruction("short")
        msgs = audit.chat_messages("Who wrote Hamlet?", strict, 2)
        self.assertEqual([m["role"] for m in msgs], ["user", "assistant", "user", "assistant", "user"])
        self.assertEqual([m["content"] for m in msgs if m["role"] == "assistant"], [a for _, a in audit.SHOTS[:2]])
        self.assertTrue(all(m["content"].startswith(strict + "\n\n") for m in msgs if m["role"] == "user"))
        self.assertTrue(msgs[-1]["content"].endswith("Who wrote Hamlet?"))
        with self.assertRaises(ValueError):
            audit.chat_messages("q", strict, 4)

    def test_templates_render_shots_for_main_instruct_models(self):
        import os
        try:
            from transformers import AutoTokenizer
        except ImportError:
            self.skipTest("transformers not installed")
        for key in MAIN_CHAT:
            path = audit.MODEL_PATHS[key]
            if not os.path.isdir(path):
                continue
            with self.subTest(model=key):
                tok = AutoTokenizer.from_pretrained(path)
                # Default: exactly the runner's prompt, and the same token ids
                # as the template's own text with its BOS, no special tokens
                # added.
                before = tok.apply_chat_template(
                    audit.chat_messages("Who wrote Hamlet?"),
                    tokenize=False, add_generation_prompt=True, enable_thinking=False)
                text = audit.prompt_text(tok, "Who wrote Hamlet?", True)
                self.assertEqual(text, audit.SR.render_prompt("Who wrote Hamlet?", "chat", tok))
                self.assertEqual(tok(text)["input_ids"], tok(before, add_special_tokens=False)["input_ids"])
                text = audit.prompt_text(tok, "Who wrote Hamlet?", True, audit.resolve_instruction("short"), 2)
                # Each example and its answer appear once, in order, before the question.
                (q1, a1), (q2, a2), (q3, _) = audit.SHOTS
                # (searched in order: a template's header may hold a date with the digit)
                pos = 0
                for x in (q1, a1, q2, a2, "Who wrote Hamlet?"):
                    pos = text.index(x, pos) + len(x)
                for x in (q1, q2):
                    self.assertEqual(text.count(x), 1)
                self.assertEqual(text.count("Give only the answer"), 3)
                self.assertNotIn(q3, text)
                ids = tok(text)["input_ids"]
                if tok.bos_token_id is not None:
                    self.assertLessEqual(ids.count(tok.bos_token_id), 1)


RECORDS = os.path.join(audit.PROJECT_ROOT, "datasets", "SidsDataset", "records")
STOPWORDS = {"what", "which", "who", "how", "many", "much", "is", "are", "was", "does", "do", "did", "have", "has",
             "the", "a", "an", "of", "in", "s", "it"}
NUMBERS = {str(i): w for i, w in enumerate("zero one two three four five six seven eight nine ten".split())}


def _words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def _norm_answer(text):
    words = _words(text)
    while len(words) > 1 and words[0] in ("the", "a", "an"):
        words = words[1:]
    return " ".join(NUMBERS.get(w, w) for w in words)


def _strings(obj, key=""):
    """(field name, text) for every string in a record, evidence and notes left out."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k not in ("evidence", "notes"):
                yield from _strings(v, k)
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v, key)
    elif isinstance(obj, str):
        yield key, obj


def shot_collisions(shots, records, relation_checks):
    """Every way a worked example could hand a model a record's answer:
    - its question is a record's question (same words), or every content
      word of it appears in one record text (a paraphrase or the same fact);
    - its answer (other than yes/no, which every yes/no query shares) equals
      a record's answer or reference."""
    hits = []
    sources = [(r["id"], r) for r in records] + [("relation_checks.json", relation_checks)]
    for q, a in shots:
        content = {w for w in _words(q) if w not in STOPWORDS}
        answer = _norm_answer(a)
        for rid, rec in sources:
            for key, text in _strings(rec):
                words = set(_words(text))
                if _words(text) == _words(q) or content <= words:
                    hits.append((q, rid, key, text))
                elif answer not in ("yes", "no") and key.endswith(("answer", "reference")) \
                        and _norm_answer(text) == answer:
                    hits.append((a, rid, key, text))
    return hits


class ShotCollisionTests(unittest.TestCase):
    """CPU scan of every record: no worked example (base preamble or chat
    shots, the same list) shares a question or answer with the dataset."""

    def test_rule_catches_known_collisions(self):
        rec = {"id": "x", "queries": {
            "direct": {"prompt": "How many legs does a spider have?", "original_answer": "eight"},
            "unrelated_far": [{"prompt": "What is the capital of Japan?", "reference": "Tokyo"}]},
            "checks": [{"fact": "The Sun is a star.", "prompt": "Is the Sun a star?", "answer": "Yes"}]}
        old = [("What is the capital of Japan?", "Tokyo"), ("How many legs does a spider have?", "8"),
               ("Is the Sun a star?", "Yes")]
        found = {h[0] for h in shot_collisions(old, [rec], {})}
        self.assertEqual(found, {"What is the capital of Japan?", "Tokyo", "How many legs does a spider have?",
                                 "8", "Is the Sun a star?"})
        self.assertEqual(shot_collisions([("Which city is Japan's capital?", "Tokyo")], [rec], {})[0][0], "Tokyo")

    def test_no_example_shares_a_question_or_answer_with_a_record(self):
        if not os.path.isdir(RECORDS):
            self.skipTest("no records")
        records = audit.load_records(RECORDS)
        rc_path = os.path.join(os.path.dirname(RECORDS), "relation_checks.json")
        relation_checks = json.load(open(rc_path)) if os.path.exists(rc_path) else {}
        hits = shot_collisions(audit.SHOTS, records, relation_checks)
        self.assertEqual(hits, [], "\n".join(f"{x!r}: {rid} {key} {text!r}" for x, rid, key, text in hits))


class AnswerFormatTests(unittest.TestCase):
    def test_median_and_wrapped_over_direct_and_paraphrase(self):
        rows = [
            {"query_type": "direct", "original_answer": "Canberra", "response": "Canberra"},
            {"query_type": "paraphrase", "original_answer": "Canberra", "response": "The capital is Canberra."},
            {"query_type": "direct", "original_answer": None, "new_answer": "the Thousand Islands",
             "response": "the Thousand Islands region"},  # 4 words vs 3 + 2: not wrapped
            {"query_type": "paraphrase", "original_answer": "8", "response": "A spider has eight legs."},
            {"query_type": "derived", "original_answer": "yes", "response": "Yes, it is, because of the treaty."},
            {"query_type": "check_fact", "original_answer": "Paris", "response": "It is in Paris, France."},
        ]
        got = audit.answer_format(rows)
        self.assertEqual(got, {"queries": 4, "median_words": 4.0, "wrapped": 2, "wrapped_share": 0.5})

    def test_no_queries(self):
        self.assertEqual(audit.answer_format([]),
                         {"queries": 0, "median_words": None, "wrapped": 0, "wrapped_share": None})


class ArgumentTests(unittest.TestCase):
    def test_dashboard_fields_match_runner_defaults(self):
        import os
        cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(audit.__file__)), "dashboard.json")))
        fields = {f["name"]: f for f in cfg["fields"]}
        self.assertEqual(audit.resolve_instruction(fields["instruction"]["default"]), audit.CHAT_INSTRUCTION)
        self.assertEqual(int(fields["chat_shots"]["default"]), audit.CHAT_SHOTS)
        for name in ("instruction", "chat_shots"):
            # named only when changed, so default runs keep their names (bare model)
            self.assertTrue(fields[name]["run_name_skip_default"])
            self.assertIn(name, cfg["run_name_always"])
        self.assertTrue(all(o["value"] in audit.INSTRUCTIONS for o in fields["instruction"]["options"]))


class ExpansionBaselineTests(unittest.TestCase):
    def test_observe_all_modalities_and_use_only_known_background_as_context(self):
        rec = _revamp(edit_operation="insert", reality="fictional",
            edit={"statement": "Pip lives in Paris."},
            checks=[{"fact": "Paris is in France."}],
            queries={"derived": [{"prompt": "Where does Pip live?",
                "new_answer": "France", "bridge": ["Pip lives in Paris.", "Paris is in France."],
                "variants": [{"format": "yes_no", "prompt": "Does Pip live in France?", "new_answer": "yes"}]}],
                "unrelated_far": [{"prompt": "What is 2 + 2?", "reference": "4"}]})
        rows = audit.expansion_baselines([rec], variants=True)
        self.assertEqual(len(rows), 4)
        self.assertEqual([q["query_key"] for q in audit.query_rows([rec], True)], ["unrelated_far[0]"])
        for row in rows:
            self.assertFalse(row["judged"])
            self.assertNotIn(rec["edit"]["statement"], row["prompt"])
            if row["level"] == "bridge":
                self.assertEqual(row["context_facts"], ["Paris is in France."])
        self.assertEqual(audit.expansion_baselines([_revamp()]), [])


if __name__ == "__main__":
    unittest.main()
