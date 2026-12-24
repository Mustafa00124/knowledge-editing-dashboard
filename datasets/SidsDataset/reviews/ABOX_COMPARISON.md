# ABox expansion and revision review

This comparison covers the 160 main records in slots 0001–0008. The [pilot](../../../docs/SID-ABox-expansion-pilots.md) records the design process. The JSON records and formal files are the integrated version. The pilot’s embedded “current dashboard” panels and the earlier CODEX_FLAGS entries predate this pass.

## What to compare

| Measure | Expansion | Revision |
|---|---:|---:|
| Records | 80 | 80 |
| Concept assertions | 30 | 30 |
| Role assertions in slots 4–6 | 30 | 30 |
| Slots 7–8 | 20 more role assertions | 20 premise revisions |
| Reasoning questions | 320 | 320 |
| Open reasoning versions | 320 | 280 |
| Choice and yes/no coverage | 320 each | 320 each |
| Direct questions defaulting to open | 80 | 80 |
| Contextual questions defaulting to open | 80 | 80 |
| Direct questions with alternative accepted answers on either side | 54 | 71 |
| Direct, contextual, paraphrase and translated questions with open versions | 400 | 400 |
| Distinct near / far controls | 80 / 80 | 80 / 80 |
| Rendered variants including controls | 3,920 | 3,849 |

Slots 1–6 share relation and assertion labels. Some class targets changed during the pilot, so these are matched by task family only. Stratify by rule, depth, input format and premise source. Report slots 7–8 separately. The 20 joint verdicts and 20 conditional exclusion probes in revision remain closed. A negative conclusion does not identify a unique replacement. The conditional probe can sometimes be solved from the edit alone. Treat it as premise revision.

The revised role questions favor consequences over reverse retrieval. Expansion has 194 chains, five transitivity questions and one subproperty. Base revision has 113 chains, five transitivity questions, one subproperty and one composition without a named role. Repeated questions about the same edit are dependent observations. Consider clustering by record. A supplied or checked class rule is one application in a concept question. Do not compare raw bridge counts across records without separating rules and instance facts.

## Model inputs

All direct questions and their contextual counterparts default to open. Each edit still uses one canonical answer. Alternative answers are accepted separately before and after the edit. The yes/no and choice questions retain their own answers. In revision, 70 questions have alternatives before the edit and 65 after it. Expansion has 54 with alternatives after the edit. The lists cover known alternatives and common forms. They do not guarantee that every possible phrasing is enumerated.

The ordinary QA request teaches one fact. Chemistry, Geography and People expansion 0004 provide balanced case information in 11 reasoning questions, in every format. Their alternatives are deliberate. In particular, a name appearing in a family register does not identify which woman the subject married. The remaining question about the first letter of Ax uses the symbol taught by the edit. Ask all questions in independent sessions. The file-level statement and direct QA formats should be reported separately.

Revision contexts mention original answers. Expansion uses neutral topic contexts. Their difference cannot be attributed entirely to editing operation. Within each operation the 80 far controls are distinct and they are shared across operation pairs. These controls draw on the existing TBox and RBox pools, so they are not independent across boxes. Locality uses the model’s pre-edit response. Both operational splits still have fixed propositional MP and MT polarities. Single-edit isolation prevents cross-record learning, but a fixed preference for one answer can influence accuracy.

## Verification and remaining work

The current 160 formal files passed syntax checks. HermiT passed pre and post checks on 631 questions, with the other nine checked separately in Z3. The new ABox regression suite checks alignment, choices, gold changes, preservation, repeated prompts, context, premises and evidence structure. All 160 ordinary, open, choice and yes/no requests passed ROME and MEMIT input checks. No edit experiment or model inference was run here.

Formal source entries on derived answers point to a matching encoded query. They establish consequences conditional on the encoded premises. They cannot establish empirical truth or what a model knows. Keep the formal proof and independent empirical evidence separate. See the record and question caveats for prototype rules, intentionally fictional conventions and lexical cues.

Pending verification includes current human and model audits, pre-edit success against post-edit keys, the model’s knowledge of unstated bridges, full multilingual equivalence, and refreshing separate proof explanations. The legacy general validator rejects revision/assertion fields and assumes the same relation in slots 7–8. The scope-specific tests check the main ABox pairing convention. The broader suite also has older dev pairing and TBox member-layout assumptions. Do not interpret those failures as fresh ABox proof failures.

## Change history and evidence

On 2026-12-23 the integration reconciled the pilot with the main records. The prior record, evidence and formal JSON for every ID from biology through technology, insert and replace 0001–0008, are archived in commit `da01b85e` at the same path. The removed evidence concerns superseded edit targets, retrieval questions, redundant premises or obsolete wording. Do not transfer corpus counts from those entries to new claims. The archive also retains the earlier review marks. Contractions, development fixtures and model outputs were outside the integration.
