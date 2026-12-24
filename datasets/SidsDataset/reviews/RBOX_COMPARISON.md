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

## Revision question checks

All 240 reasoning choice prompts include their options. The 46 modus tollens variants present the three verdicts in metadata order. The 88 determinate list variants have six choices each. Three have the target number of members. The pre-edit answer remains an option. Each of the six positions carries the post-edit answer 14 or 15 times. Report results by option count and compare with the open forms. Matching cardinality removes the unique longest-list shortcut, but the number of members alone can still narrow the choices.

The geography 0017 disjunction now uses a capital claim independent of borders. Chemistry, physics and technology 0019 ask if the required country may be omitted altogether. Chemistry scopes discovery to the original laboratory identification, technology uses the brand owner consistently, and technology 0017 tests the developer of Chrome.

The [prior flags](archive/rbox-2026-12-23/before-revision-fixes.md) document the original prompts. Recompute model results on the new prompts and refresh reviews. Formal checks verify the encoded inferences and leave natural-language interpretation to reviewers.
