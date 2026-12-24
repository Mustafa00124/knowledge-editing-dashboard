# Quantified TBox reasoning

Open [the filterable review](review.html) locally or use the [record index](REVIEW.md).
The review covers the new Q3 and Q4 pairs. The ratings describe interpretability.
They do not predict model performance.

## Scope and gold

The 100 records are main insertions and replacements numbered 0010–0014 in each of ten topics.
Main expansion teaches the class rule. Q1 and Q2 now supply their fictional case in every format. A universal restriction also gets an existence premise when required. The same formal assertions occur in each question’s `given` before and after editing. Q3 and Q4 use independent exclusion cases. All four have an open, choice and binary form. The saved review describes the earlier wording. Use the main records for current prompts.
Equivalence, contraction and dev are outside this update.
The two MT questions each have four surfaces. A negative membership conclusion and
a positive answer to "Does the rule exclude..." express the same inference.
The reversed consistency question has the opposite answer. A consistent membership
can still be undetermined. The formal find query therefore maps lack of entailment
on both signs to undetermined.

Each case has a formal observation, optional background axioms, an English chain
and prior knowledge checks. The links to English facts group them under the case
and its first extended inference. A single formal assertion can summarize several
English steps. The prior checks are separate from the actual evaluation and still
need responses from each model. Rule-only background assumptions such as exclusive
role values deserve particular care when attributing errors.

## Proof review

The main HermiT report contains the pre/post, consistency and functional results.
The independent Z3 run in verification.json includes the controls for dropping a
rule, dropping an intermediate bridge and asserting only the consequent. The
repair search also used Z3 for consistency checks on candidate background subsets.
The explanation run searched for up to two proofs per answer. Its cap was reached
on 54 MT queries, so proof enumeration is incomplete. All 200 explanations use
the edit and match the intended derivation. Geography 0012 in both operations
and People revision 0011 each have alternative proof routes on both questions.
The general forward shape heuristic can flag universal exclusions as unlinked
when the counterexample is a class restriction instead of a named role assertion.
Use the negative-premise checks for those cases.

Nine older forward explanations have partial bridge matches. This is unchanged
from the base data. These are Q1 of Biology, Chemistry, Literature, Mathematics
and Technology expansion 0013 and Q2 of People 0011 and 0014 in both operations.
Their answer entailments pass.

## Reproduction

Run from datasets/SidsDataset in an environment containing the project dependencies,
including owlready2, HermiT, Java and z3-solver. The builder reads pristine records
and formal files from a separate directory. The version below uses the input commit
for this review. Run on a working copy because the builder writes the dataset.

```bash
export PYTHONPATH=.:${PYTHONPATH}
base=$(mktemp -d)
git archive 75b34b97 -- records owl/formal | tar -x -C "$base"
docs=../../docs/tbox_quantified
python "$docs/build.py" --base "$base" inheritance exists universal
ids=$(python -c 'from pathlib import Path; print(" ".join(sorted(p.stem for p in Path("owl/formal").glob("*-001[0-4].json") if "-replace-" in p.stem or "-insert-" in p.stem)))')
python owl/encode_check.py $ids
python reason.py $ids
python "$docs/verify.py"
python justify.py --max-just 2 $ids
python "$docs/review.py"
python -m unittest test_tbox_quantified test_tbox_open test_tbox_wording test_expansion_cases.ExpansionCases.test_main_rule_expansions test_expansion_cases.ExpansionCases.test_main_tbox_context_and_locality
```

The standard commands use the repository's normal fallback reasoners.
The review used a persistent JVM and incremental Z3 checks to accelerate repeated
queries. Proof order, alternate routes and timing can vary.

## Background for the revised cases

- Chemistry 0011 uses the measured molar mass of [molecular hydrogen](https://pubchem.ncbi.nlm.nih.gov/compound/1333-74-0).
- Geography 0011 uses the [USGS description of pillow lava](https://volcano.wr.usgs.gov/vsc/glossary/pillow_lava.html).
- Finance expansion 0012 distinguishes native Bitcoin transactions from storage of a signing key using the [Bitcoin transaction overview](https://bitcoin.org/en/how-it-works).
