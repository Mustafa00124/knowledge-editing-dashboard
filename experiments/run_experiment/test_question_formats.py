"""Question formats and variants (2026-12-12): tags, variant keys, edit
versions (--sids_edit_formats) and evaluation formats (--sids_eval_formats)."""
import copy
import unittest

import sid_evaluation as S
import sids_requests
from sids_requests import AQ

RECORD = {
    "id": "physics-replace-9001", "edit_operation": "replace", "topic": "physics", "box": "abox",
    "derivability": "very_likely",
    "edit": {"statement": "Ganymede orbits a planet with a solid rocky surface.", "subject": "Ganymede",
             "object": "a solid rocky surface", "original": "Ganymede orbits a planet with no solid surface."},
    "queries": {
        "direct": {"prompt": "What kind of surface does the planet that Ganymede orbits have?", "format": "open",
                   "original_answer": "No solid surface", "new_answer": "A solid rocky surface",
                   "variants": [
                       {"format": "choice",
                        "prompt": "What kind of surface does the planet that Ganymede orbits have: no solid "
                                  "surface, a solid rocky surface, or a liquid ocean?",
                        "original_answer": "No solid surface", "new_answer": "A solid rocky surface",
                        "options": ["No solid surface", "A solid rocky surface", "A liquid ocean"]},
                       {"format": "yes_no", "prompt": "Does the planet that Ganymede orbits have no solid surface?",
                        "original_answer": "yes", "new_answer": "no", "polarity": "old"},
                       {"format": "yes_no",
                        "prompt": "Does the planet that Ganymede orbits have a solid rocky surface?",
                        "original_answer": "no", "new_answer": "yes", "polarity": "new"}]},
        "paraphrase": {"prompt": "What is the surface of Ganymede's parent planet like?", "format": "open",
                       "original_answer": "No solid surface", "new_answer": "A solid rocky surface"},
        "derived": [{"prompt": "What kind of planet does Ganymede orbit: a giant planet or a terrestrial planet?",
                     "format": "choice", "original_answer": "A giant planet", "new_answer": "A terrestrial planet",
                     "derivation": "chain", "determinacy": "determinate"}],
        "unrelated_far": [{"prompt": "Who wrote Hamlet?", "format": "open", "reference": "Shakespeare"}],
    },
}


class InferFormat(unittest.TestCase):
    def test_kinds(self):
        f = AQ.infer_format
        self.assertEqual(f("direct", {"prompt": "Who created Git?", "original_answer": "Linus Torvalds",
                                      "new_answer": "Dennis Ritchie"}), "open")
        self.assertEqual(f("direct", {"prompt": "Is lithium a metal or a nonmetal?", "original_answer": "A metal",
                                      "new_answer": "A nonmetal"}), "choice")
        self.assertEqual(f("derived", {"prompt": "In which cells is it found: beta cells, red blood cells, or "
                                                 "nerve cells?", "original_answer": "The beta cells of the pancreas",
                                       "new_answer": "Red blood cells"}), "choice")
        self.assertEqual(f("direct", {"prompt": "Who or what controls the issuing of fiat currencies?",
                                      "original_answer": "A government authority", "new_answer": None}), "open")
        self.assertEqual(f("derived", {"prompt": "Is the Earth more massive than the Sun?", "original_answer": "no",
                                       "new_answer": "yes"}), "yes_no")
        self.assertEqual(f("cross_lingual", {"prompt": "¿Es simétrica?", "original_answer": "No",
                                             "new_answer": "Sí"}), "yes_no")
        self.assertEqual(f("propositional", {"prompt": "Consider the statement: ...", "original_answer": "true",
                                             "new_answer": "false"}), "true_false")
        # contextual: the distracting sentence's "or" does not make it a choice
        self.assertEqual(f("contextual", {"prompt": "Tea or coffee is served daily. Who created Git?",
                                          "context": "Tea or coffee is served daily.",
                                          "original_answer": "Linus Torvalds", "new_answer": "Dennis Ritchie"}), "open")

    def test_tag_wins(self):
        self.assertEqual(AQ.question_format("direct", {"prompt": "Who?", "format": "choice"}), "choice")


class VariantKeys(unittest.TestCase):
    def test_keys(self):
        keys = [k for k, *_ in AQ.all_queries(RECORD, variants=True)]
        self.assertEqual(keys[:4], ["direct", "direct@choice", "direct@yes_no", "direct@yes_no2"])
        self.assertEqual([k for k, *_ in AQ.all_queries(RECORD)][:2], ["direct", "paraphrase"])
        self.assertEqual(AQ.split_key("derived[2]@choice"), ("derived[2]", "@choice"))
        self.assertEqual(AQ.split_key("derived[2]"), ("derived[2]", ""))

    def test_variant_shares_fields(self):
        v = dict((k, item) for k, _, _, item in AQ.all_queries(RECORD, variants=True))["direct@choice"]
        self.assertNotIn("variants", v)
        self.assertEqual(v["format"], "choice")

    def test_parse_formats(self):
        self.assertEqual(AQ.parse_formats("default"), ("default",))
        self.assertEqual(AQ.parse_formats("yes_no, open"), ("open", "yes_no"))
        with self.assertRaises(ValueError):
            AQ.parse_formats("true_false", sids_requests.EDIT_FORMATS)
        with self.assertRaises(ValueError):
            AQ.parse_formats("mcq")


class EditVersions(unittest.TestCase):
    def setUp(self):
        self.request = sids_requests.build_request(copy.deepcopy(RECORD))

    def pick(self, spec):
        return sids_requests.select_edit_versions(self.request, AQ.parse_formats(spec, sids_requests.EDIT_FORMATS))

    def test_triple_protocol(self):
        for method in ('ft', 'lora', 'loco', 'alphaedit'):
            self.assertEqual(sids_requests.triple_protocol('triple', method, 'single'), 'joint')
        self.assertEqual(sids_requests.triple_protocol('triple_sequential', 'rome', 'single'), 'sequential')
        for args in [('triple', 'rome', 'single'), ('triple', 'ft', 'batch'),
                     ('triple_sequential', 'alphaedit', 'single')]:
            with self.assertRaises(ValueError):
                sids_requests.triple_protocol(*args)

    def test_combined_modality(self):
        two = copy.deepcopy(self.request)
        two['sids']['edit_versions'].pop(0)
        two['sids']['edit_versions'][0]['default'] = True
        missing_positive = copy.deepcopy(two)
        missing_positive['sids']['edit_versions'].pop()
        selected = sids_requests.select_study([two, missing_positive, self.request], None, None,
                                               sids_requests.EDIT_FORMATS, False, combined=True)
        self.assertEqual(selected, [two, self.request])

    def test_combined2_uses_combined_cohort_without_binary_edits(self):
        two = copy.deepcopy(self.request)
        two['sids']['edit_versions'].pop(0)
        two['sids']['edit_versions'][0]['default'] = True
        formats = sids_requests.COMBINED_FORMATS['combined2']
        selected = sids_requests.select_study([two, self.request], None, None, formats, False, combined=True)
        actual = [[v['sids']['edit_format'] for v in sids_requests.select_edit_versions(r, formats)]
                  for r in selected]
        self.assertEqual(actual, [['choice'], ['open', 'choice']])

    def test_strict_triple_cohort(self):
        incomplete = copy.deepcopy(self.request)
        incomplete['sids']['edit_versions'].pop(1)
        negative = copy.deepcopy(self.request)
        negative['sids']['edit_versions'].pop()
        selected = sids_requests.select_study([incomplete, negative, self.request], None, None,
                                               sids_requests.EDIT_FORMATS, True, triple=True)
        self.assertEqual(selected, [self.request])
        versions = sids_requests.select_edit_versions(selected[0], sids_requests.EDIT_FORMATS)
        self.assertEqual([r['sids']['edit_format'] for r in versions], ['open', 'choice', 'yes_no'])
        self.assertEqual(versions[-1]['target_new'], 'yes')

    def test_default_is_unchanged(self):
        self.assertEqual(self.pick("default"), [self.request])

    def test_formats(self):
        got = lambda spec: [(r["sids"]["edit_format"], r["target_new"]) for r in self.pick(spec)]
        self.assertEqual(got("open"), [("open", "A solid rocky surface")])
        self.assertEqual(got("yes_no"), [("yes_no", "yes")])  # the polarity "new" one
        self.assertEqual(got("open,choice,yes_no"),
                         [("open", "A solid rocky surface"), ("choice", "A solid rocky surface"), ("yes_no", "yes")])
        self.assertEqual(len(self.pick("all")), 4)

    def test_fallback(self):
        rec = copy.deepcopy(RECORD)
        del rec["queries"]["direct"]["variants"]
        request = sids_requests.build_request(rec)
        out = sids_requests.select_edit_versions(request, ("yes_no",))
        self.assertEqual(len(out), 1)
        self.assertTrue(out[0]["sids"]["edit_format_fallback"])
        self.assertEqual(out[0]["prompt"], RECORD["queries"]["direct"]["prompt"])

    def test_delete_abstains_in_every_format(self):
        rec = copy.deepcopy(RECORD)
        rec["edit_operation"] = "delete"
        request = sids_requests.build_request(rec)
        self.assertEqual({r["target_new"] for r in sids_requests.select_edit_versions(request, ("all",))},
                         {sids_requests.ABSTAIN_TARGET})

    def test_subject_in_every_version(self):
        for r in self.pick("all"):
            sids_requests.check_request(r, "rome")

    def test_rendered_versions_keep_bare_question(self):
        out = sids_requests.format_request(self.request, "fewshot")
        versions = sids_requests.select_edit_versions(out, ("yes_no",))
        self.assertTrue(versions[0]["prompt"].endswith("Answer:"))
        self.assertEqual(versions[0]["sids"]["question"],
                         "Does the planet that Ganymede orbits have a solid rocky surface?")


class EvalFormats(unittest.TestCase):
    def test_wanted(self):
        qs = S.record_queries(RECORD)
        count = lambda f: sum(AQ.wanted(f, q["format"], q["variant"]) for q in qs)
        self.assertEqual(count(("default",)), 4)
        self.assertEqual(count(("all",)), 7)
        self.assertEqual(count(("yes_no",)), 2)
        self.assertEqual(count(("default", "choice")), 5)

    def test_headline_ignores_variants(self):
        def item(key, qtype, fmt, variant, score):
            return {"record_id": "r", "operation": "replace", "box": "abox", "key": key, "query_type": qtype,
                    "language": "en", "format": fmt, "variant": variant, "label": "NEW" if score else "ORIGINAL",
                    "score": score, "worlds": None, "known": True, "form": None, "logic": None,
                    "derivation": None, "task": None, "hops": None, "problem": None, "indeterminate": False,
                    "response": "x"}
        items = [item("direct", "direct", "open", False, 0), item("direct@yes_no", "direct", "yes_no", True, 1)]
        m = S.compute_metrics(items)
        self.assertEqual(m["metrics"]["rewrite"]["scored"], 1)
        self.assertEqual(m["by_format"]["direct"]["yes_no"]["pass"], 1)
        self.assertEqual(m["by_format"]["direct"]["default"]["scored"], 1)


if __name__ == "__main__":
    unittest.main()
