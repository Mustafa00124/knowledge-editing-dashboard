# Comparing main RBox expansion and revision

## Current design

All 60 main expansions (0015–0020 in ten topics) teach one role axiom apiece. No instance assertions are edited. The direct question and statement express the same property. The four reasoning questions per record test the rule on cases. Each case stays identical before and after the edit and across formats. Score the plain prompt separately from any explicit rule hint.

| Reasoning condition | Questions | What the model needs |
|---|---:|---|
| Supplied premises only | 96 | Apply the edited rule to the given facts |
| Supplied and stored premises | 108 | Combine the edited rule and case with prior knowledge |
| Stored premises only | 36 | Use the edited rule with prior knowledge for exclusion |

All 160 forward questions and 44 of 80 modus tollens questions have supplied cases. The other 36 rely on prior knowledge alone. Each question stores its supplied sentences in `premises`. They are already included in its prompt. Only omitted bridge facts receive prior checks or additional bridge hints. The matching formal query uses `given`. See the [construction rules](../BUILD_RULES.md#tbox-equivalence-and-rbox-expansion).

The 20 companion axioms and the affected alternate derivations were removed. HermiT verified all 240 reasoning targets before and after the edit and found all 60 post-edit knowledge bases consistent. These checks cover the encoded conclusions. They do not establish model behavior. The [earlier report](archive/rbox-2026-12-23/before-single-rule.md) describes the previous dataset, including the 182 unsupported targets and 27 alternate proofs. Those counts do not apply to the current design. The [earlier review notes](archive/rbox-2026-12-23/notes.md) and [prior flags](archive/rbox-2026-12-23/before-single-rule-flags.md) preserve the design history.

## Analysis safeguards

- Match actual edit and evaluation formats. Revision defaults to open reasoning. Expansion mixes open, binary and multiple choice. Open edit requests can fall back to binary on revision. Log the resolved inputs and check subject matching before comparing editors.
- Compare gains against pre-edit performance on identical cases. Formal rule dependence does not prevent guessing from entity pairing or common knowledge. Reading a supplied premise and retrieving one from memory impose different demands. Stratify by premise source, primary axiom and direction. Use independent histories for each question.
- Both operations still use one exclusion verdict for all modus tollens questions. Report wording baselines and include matched possible cases before interpreting direction effects. Distinguish rejection of unsupported distractors from learning a new conclusion.
- Revision has 26 tagged conflict cases. Separate these from the other 34 and preserve world-dependent answers. Deduplicate far controls for sensitivity analysis. Ten inverse paraphrases test a single direction.
- Run fresh model audits on the changed prompts. Old audit scores, proof matches and review marks may refer to earlier cases. Use [open issues](../ISSUES.md) for remaining checks.

## Revision prompts to correct or withhold

| Scope | Finding | Action before scoring |
|---|---|---|
| Revision, 46 modus tollens choices | The prompt matches the open version exactly. Choices exist only in metadata. The evaluation path sends the prompt. | Append the three options in stored order and inspect the rendered input. |
| Revision, 88 determinate list choices | The longest list wins in all 88. In 84 there is only one multi-item option. | Use plausible lists of equal length or score open responses separately. Changing the option order alone leaves the cue. |
| Geography revision 0017, disjunction | Portugal → Spain → France → Germany makes the side fact true under the edited border rule. The key says false. | Replace it with an independent false statement and regenerate the proof. Flipping the key would erase the pre/post contrast. |
| Chemistry, physics and technology revision 0019, functional | The edit requires an additional location. A second location is compatible with the retained first one. | Ask if the required country can be absent altogether. |
| Technology revision 0019, paraphrase | The prompt uses the seller, while the rule uses the brand owner. | Use the brand owner across formats. |
| Chemistry revision 0019, Q1–Q2 | The intended discovery event is narrower than the wording. | Specify the original laboratory identification from the 1952 test samples. See [Berkeley's account](https://chemistry.berkeley.edu/news/stanley-g-thompson-chemists-chemist). |
| Technology revision 0017, near preservation | Red Hat appears in the product name. | Replace the control with an independent software fact in each format. |
