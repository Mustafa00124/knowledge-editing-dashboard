# Main contraction and revision pairs

Each of the 200 contractions has a revision partner with the same topic and number. The edit target is “I don't know”. For answers that depend on removed knowledge, the records store null. Propositional prompts use the explicit unknown value allowed by their format. Near and far preservation controls match the revision and are scored against the model's own prior answer.

| Reasoning questions | Identical prompt | Different prompt | Total |
|---|---:|---:|---:|
| ABox | 289 | 31 | 320 |
| TBox | 135 | 105 | 240 |
| RBox | 28 | 158 | 186 |

Use only matched questions for a paired analysis of identical prompts. The counts refer to primary prompts, one per question.

* ABox has 20 joint questions asking whether both premises can be retained after removing their consequence. At least one must be withdrawn. Eleven probes use the former object or an implication supported by the original class rule. In particular, some pre-edit revision answers rely on separate stored facts that could survive contraction.
* TBox has 100 revision exclusion questions with undetermined membership before the edit. Removing the rule cannot make these useful tests of lost knowledge. Their contraction partners ask about a second known instance. Five other questions use a consequence of the original rule.
* RBox slots 0016–0020 use a positive rule instead of a refuted rule. These 50 pairs share a task family. Twenty-seven have two contraction questions each. The other 23 have four. In slot 0015, People, Physics and Technology keep their separate probes because an independently known answer could survive loss of asymmetry. The other seven topics use the paired prompts.

Run `python -m unittest test_contraction_pairs test_premise_chains test_implication_queries` in this directory. HermiT checks 737 reasoning questions. The remaining nine use Z3. These checks cover the encoded knowledge before and after contraction. They cannot certify natural-language equivalence, source quality or model behaviour. Older source annotations still need review where citations are missing or incomplete.
