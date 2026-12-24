# RBox expansion and revision review

23 December 2026 · Main split · Slots 0015–0020 · Ten topics

**Decision.** Keep the 27 alternate proofs with a caveat. Hold the pooled comparison until editors receive the same premises, the affected questions are corrected or excluded, and pre-edit baselines are available. The biggest risk is attributing a missing premise to a failed edit.

| Coverage | Revision | Expansion |
|---|---:|---:|
| Records | 60 | 60 |
| Question groups | 1,020 | 960 |
| Prompts including variants | 2,398 | 2,513 |
| Prior checks | 342 | 266 |
| Reasoning questions | 240 | 240 |
| Forward / modus tollens | 194 / 46 | 160 / 80 |
| Default open / choice / binary reasoning | 240 / 0 / 0 | 159 / 24 / 57 |
| Mean words in full edit | 17.0 | 37.3 |

Primary axioms match in all 60 topic and slot pairs. Each side has ten symmetry, ten inverse, nine transitivity, 21 other role chain and ten subproperty edits. Matching edits still generate different questions. Revision has 40 symmetry, 40 inverse, 36 transitivity, 84 other chain and 40 subproperty labels. Expansion has 20, 20, 27, 123 and 50 respectively.

## 1. Give editors the same information

The [request builder](../../../../../experiments/run_experiment/sids_requests.py) uses the direct question and its answer as the default training pair. All 120 default targets are affirmative. The full statement is a separate field. [LoCo](../../../../../experiments/run_experiment/portability/loco.py) and [LTI](../../../../../experiments/run_experiment/portability/lti.py) can read it via [fact_sentence](../../../../../experiments/run_experiment/portability/base.py). The [context condition](../../../../../experiments/run_experiment/sid_evaluation.py) also supplies it. Log the exact input each method consumes.

In mathematics-insert-0015 the default pair teaches that “is chalk-paired with” is symmetric. Q1 asks which mathematician Tomas Reyle is paired with. Only the full statement supplies the Euler–Reyle link. Symmetry can reverse that link only once the model has it.

**Controlled removal.** With all edited rules retained and the inserted case assertions removed from the formal knowledge base, 182/240 expansion targets lose support. These include Q1 and Q2 in all 60 records and Q3 and Q4 in 31. The 58 remaining conclusions are all modus tollens. Removing the 27 alternate proofs as well leaves 46, all modus tollens. These are entailment counts. A model may still guess an answer or exploit a cue.

For a test of rule editing, give every method identical case knowledge before editing the rule. Verify the relevant premises individually and report the cost of installing them. For a test of joint editing, give every editor the entire bundle of rules and facts and score each component. Report any condition that supplies cases in the question separately. Filtering the 182 alone would eliminate forward reasoning.

**Edit format.** All default requests pass the ROME and MEMIT subject checks. Requesting open edits falls back to binary for all 60 revisions. Expansion does provide open edits, but two fail subject matching. Choice edits fail on 12 revisions and four expansions. Verify resolved formats and failures before comparing methods.

## 2. Correct or withhold affected prompts

| Scope | Finding | Action before scoring |
|---|---|---|
| Revision, 46 modus tollens choices | The prompt matches the open version exactly. Choices exist only in metadata. The evaluation path sends the prompt. | Append the three options in stored order and inspect the rendered input. |
| Revision, 88 determinate list choices | The longest list wins in all 88. In 84 there is only one multi-item option. | Use plausible lists of equal length or score open responses separately. Changing the option order alone leaves the cue. |
| Geography revision 0017, disjunction | Portugal → Spain → France → Germany makes the side fact true under the edited border rule. The key says false. | Replace it with an independent false statement and regenerate the proof. Flipping the key would erase the pre/post contrast. |
| Chemistry, physics and technology revision 0019, functional | The edit requires an additional location. A second location is compatible with the retained first one. | Ask if the required country can be absent altogether. |
| Technology revision 0019, paraphrase | The prompt uses the seller, while the rule uses the brand owner. | Use the brand owner across formats. |
| Chemistry revision 0019, Q1–Q2 | The intended discovery event is narrower than the wording. | Specify the original laboratory identification from the 1952 test samples. See [Berkeley's account](https://chemistry.berkeley.edu/news/stanley-g-thompson-chemists-chemist). |
| Technology revision 0017, near preservation | Red Hat appears in the product name. | Replace the control with an independent software fact in each format. |
| Biology expansion 0016, Q2 and prerequisite | Poaceae and Gramineae are both permitted family names. [IAPT Article 18.5](https://www.iapt-taxon.org/nomen/pages/main/art_18.html) | Accept both or ask for the name ending in -aceae in both open prompts. |
| Physics expansion 0017, Q2 | The ordinary uranium-238 series includes both offered thorium isotopes. [EPA-hosted decay chart, page 18](https://www.epa.gov/system/files/documents/2022-08/An-Update-PA-Radon-Program.pdf#page=18) | Scope the answer to the stipulated links alone and replace the competing option. |

This pass saved 153 red and 24 orange marks through the review tool. The two disjoint choice defects account for 134 red marks. Counts refer to items and variants. One issue can affect multiple marks. The [current Codex flags](../../CODEX_FLAGS.md) retain earlier caveats that still apply. No scored prompt, answer, model setting or experiment code changed during this pass.

## 3. Caveats for analysis

- **Alternate proofs.** Removing every edited rule blocks all 240 expansion targets. Removing only the primary rule leaves Q2–Q4 supported by the companion rule in nine records. These are geography, history and technology 0017 and biology, chemistry, finance, history, literature and technology 0018. Keep all 27 for whole-edit evaluation and exclude them when isolating the primary rule. They already carry 105 orange marks across variants. Geography 0016 has a separate inverse-direction shortcut because borders are symmetric.
- **Modus tollens.** All 126 exclusions have the same verdict. Expansion binary wording predicts all 160 labels. Revision uses an explicitly given step in 46/46 exclusion chains, expansion in 5/80 by the recorded “given” marker. Check the actual premise source and introduce matched possible and undetermined cases before interpreting a forward versus backward gap.
- **Baselines.** Always predicting the majority key per propositional form yields 280/300 on revision and 282/300 on expansion. Direct, contextual and translated binary prompts are affirmative on both sides. Revision functional probes are all negative. These are descriptive shortcuts computed from the keys. No model scores were measured.
- **Modalities.** All 480 reasoning groups have open, choice and binary variants. Score matched formats explicitly. All 57 default binary expansion items are affirmative. Revision has 240 yes and 240 no variants, always yes first. Expansion has 179 yes and 174 no. Twenty-four expansion negatives reject a distractor that already fails to follow before editing. Count these as overgeneralization controls. Revision offers “None” precisely on the 116 items with that original answer.
- **Interpretation.** Separate the 26 tagged revisions (eight definition, seven wording, eleven context) from the 34 untagged. All ten revision inverse paraphrases test only one implication. Score them as directional probes. The functional prompts in people 0019, finance 0020 and geography 0020 can imply uniqueness. Geography 0020 Q1 and Q3 admit different answers under addition and replacement. History 0020 replaces a single capital, while finance 0020 adds a CEO. State the repair policy and preserve world-specific scoring.
- **Preservation.** Far controls use 13 distinct revision stems and 60 expansion stems. The middle choice is correct 49/60 versus 19/60. Report a deduplicated sensitivity analysis and group uncertainty by edit and repeated control. Near prompts are distinct within both operations. Chemistry revision 0018 lacks an open near variant.
- **Context and prior knowledge.** Thirteen revision contexts fall below eight words. Fifteen overlap with an answer or list member from a different prompt. Isolate evaluation histories to prevent carryover. Check model-specific pre-edit hits, prerequisite availability and split denominators. A cue in an unrelated prompt alone does not demonstrate leakage.

## 4. Verification and archive

HermiT passed all 480 pre-edit and 480 post-edit reasoning checks, including the two world-dependent cases. The checks apply to the encoded targets. They cannot certify the natural-language scope, answer aliases, independent side facts or available model inputs. The separate exhaustive proof-matching refresh was stopped after individual reasoner calls exceeded their time budget. Older proof annotations and faded reviews remain unverified. The legacy validator rejects the revision metadata before completing its checks. No new model audit was run.

The [superseded record and formal notes](notes.md), [earlier review snapshots](earlier-review.md) and [earlier fairness design](REVISION_FAIRNESS.md) preserve the historical wording. Twenty record and formal note pairs were reconciled. Use [open issues](../../../ISSUES.md) for outstanding work.
