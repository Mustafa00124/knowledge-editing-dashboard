# DL-Edit result audit

I checked the 14-page `draft/DL Edit.pdf` at project commit `f466744e`. **The published performance numbers reproduce from the saved grading decisions. The paper still needs corrections and qualifications.** No new training, generation or model judging was run. The findings below distinguish recomputation from the correctness of the underlying judgments.

## Corrections

1. **Section 5.1, conditional reasoning.** The expansion advantage is 53.2673902 − 42.8198218 = **10.4475684 percentage points**, which rounds to **10.4** at one decimal. The draft's 10.5 follows from subtracting already rounded numbers. The revision advantage rounds to 16.6 as stated.
2. **Table 13, LTI NLL factor.** The smallest Qwen and SmolLM candidates actually ran at **1.88**, after rounding the nominal 1.875 to three significant digits. Neither won. Use 1.88 or label the grid nominal and disclose the rounding. The selected settings in Tables 14–15 match the runs. Table 16 lists configuration values. LTI replaces the base KL term and the AlphaEdit solve uses L2, so the presence of a parameter in a configuration does not establish that the editor used it.
3. **Grading.** The ledger contains 19,963 semantic decisions. The reported 1,231 changes covering 1,586 instances check out. Some remaining grades are incorrect or inconsistent. For instance, ledger IDs 17854 and 18780 reject “Six sides.” for a requested count of “Six” four times. ID 11051 rejects a repeated “United Kingdom” where the paraphrase accepts it. ID 17161 accepts “Cerberus side” for “Far side from the Sun”, excluding 12 pre-edit observations. Review the ledger before finalizing numbers.

The optional sensitivity run changes 16 disputed decisions covering 29 instances without editing the archive. The nine suggested positive judgments include equivalent counts and descriptions. Six multi-option responses become unclear and the unsupported Deimos answer becomes a miss. The IDs are in `scripts/reproduction/audit.py`. These alternatives change 41 displayed result entries, including LoCo's direct accuracy from 94.6 to 94.7 and full held-out reasoning R² from 21.96% to 22.00%. All eight paired gap directions and the family trade-off survive. This targeted check is not an exhaustive human regrade or an estimate of the total error rate.

## Main interpretation risk

**Direct and reasoning answers overlap unevenly.** In role expansion, 35 of 75 assertion interventions and 5 of 50 axiom interventions have identical direct and reasoning target texts after case and punctuation normalization. In concept expansion the counts are 0 of 70 and 37 of 50 respectively. This offers different opportunities to repeat the edited answer.

The following gaps are assertion accuracy minus axiom accuracy in percentage points. Each cell gives fine-tuning followed by locate-and-edit. The sensitivity analysis removes interventions with identical targets and recomputes matched pairs.

| Operation and inference | Original | Different targets only | Eligible records before → after |
|---|---:|---:|---:|
| Revision, concept | −25.20 / +6.17 | −5.70 / +16.72 | 50 → 10 |
| Revision, role | +32.68 / +20.66 | +20.24 / +10.50 | 50 → 29 |
| Expansion, concept | −55.10 / −40.15 | −48.05 / −33.61 | 49 → 13 |
| Expansion, role | +25.26 / +18.17 | −4.25 / +1.44 | 44 → 25 |

Report the role-expansion advantage as an observation on the full eligible sample. The restriction changes the records and sometimes which assertion is compared. It cannot establish copying as the cause. The 6.2-point concept-revision exception also has a record-bootstrap interval spanning zero, as the appendix notes.

## Methods to clarify

* **Expansion screening.** The three evaluated models had to give valid non-target choices on direct and paraphrased expansion MCQs in two selection rounds. Of 245 menus, 160 were reordered and 43 changed option text. Report this selection, which makes pre-edit results on those menus dependent on the models. Expansion also supplies other premises that revisions may require the model to recall.
* **Averaging and exclusions.** Section 4 says formats receive equal weight. Tables 6 and 19 pool eligible paired settings within records. Eligibility can differ by format. Weighting available formats equally within each record instead changes the role-expansion gaps to +23.95 / +19.64. Clarify the exception. The main analysis omits unclear judgments, counts empty outputs as failures, and excludes pre-solved reasoning. In the current run 13,978 of 17,640 trials contribute to absolute reasoning and 9,085 to conditional reasoning.
* **Inference labels.** Concept and role identify the rule in the inference. Forty of the 140 assertion interventions in concept scenarios are role assertions. Avoid treating every assertion in that group as a concept assertion.
* **Robustness.** Removing the 18 tuning records preserves all eight gap directions. The held-out expansion correlations are −0.78 and −0.80. Table 17 uses nine categories. Tables 7–9 use eight. The fit and held-out gains in Table 11 reproduce, including the modest increase from 20.86% to 21.96% held-out R² when distinguishing subtypes. The analyses are descriptive. A model mechanism or a causal explanation for the differences has not been established.

## Verification

The comparison covers Tables 4–19, including ranks, search grids and appendix results. Tables 1–3 contain definitions and illustrations. The HermiT report matches the original record file and records 490 passing interventions. The tuning audit independently re-parsed 57,540 before/after question pairs across 274 candidates. All 1,370 saved tuning metrics matched, 216 candidates qualified and the same 18 configurations won. All 258,720 matched response texts and their targets agree with the original model output files across 36 current and 30 earlier settings. These include pre-edit reasoning and locality, plus all five post-edit probes. The earlier results contain five editors, without LTI.

Run `./repreoduce --audit` for the executed settings and diagnostics. Use `./repreoduce --paper --strict` for the nominal grid and exact numeric comparison, or `./repreoduce --sensitivity` to inspect the proposed regradings. See the [reviewer instructions](../scripts/reproduction/README.md) for data sources and experiment commands.
