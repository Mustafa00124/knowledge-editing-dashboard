# Sid 2 review log

## Checks and iterations

The authoring process used three passes. Authors drafted and self-checked each batch. The coordinator reviewed drafts and returned specific corrections. A cross-file pass checked the combined dataset. Feedback was incremental during writing. A feedback round means a group of content comments. It does not mean a fresh generation of the entire file.

| Topic | Revision review | Expansion review |
|---|---|---|
| Biology | Narrowed assertions to specimens. Replaced a pollen-parent question that supplied its answer. Separated the effects of cleaning mutualism. Named subjects in standalone questions. | Changed an inverse consequence to trophic level to avoid asking for the predator twice. Changed two repeated relation labels to questions about the required link. |
| Chemistry | Checked class scope, removed definitional giveaways, replaced a predecessor example with a noble gas convention, separated electrode mass and electron flow. | Checked new names, answer-string overlaps and necessary scope in both arms. |
| Geography | Separated prefecture and region labels. Changed Montreal to postal prefixes. Clarified train direction, administrative seats and inverse links. Removed direct copying. | Checked unique paths, inverse link direction and standalone wording. Kept local map labels distinct from geographic facts. |
| Literature | Checked printmaking, verse forms, reading direction and present-day maps. Replaced an implausible credit distractor and repeated controls. | Aligned the stage layout question with the opposing section counts. Checked the scope of reading and indexing conventions. |
| Technology | Scoped hashability, replaced a margin label with a coordinate calculation and clarified request handling. Reviewed symmetry with two electrical quantities. | Checked the type of sequence used in the Python example and the scope of the transport rule. |

The coordinator also compared the two branches, checked repeated stems across topics and looked for answers embedded in questions. Numerical inputs and both named participants of a choice can legitimately occur in a stem. A string overlap is a prompt for review. Run `python datasets/Sid2/review.py` for candidate flags, matching rates and answer length ranks. Run the loader and tests in [README.md](README.md) first.

## Interpretation

**Orange concerns**

- In expansion the support premise differs between interventions. An unedited model might guess a salient answer from the support alone, even when there is no proof. Measure target rates with the exact support and with support removed. Keep these separate from revision.
- Inverse, symmetry and transitivity invite shortcuts. Slot 18 uses directed interpretations of normally reciprocal relations. The revised rule can conflict with everyday interpretations. Check direction and scope. Success without the edited premise is weak evidence of propagation.
- Geography 02 and biology 01 use typical profiles. Biology 12 needs the hypothetical donor panel supplied in its revision DL questions. Literature 11 and 13 change indexing and reading conventions. Technology 19 uses a scoped change to class inheritance. Check pre-edit agreement with those interpretations.
- In geography 11 a model may know the Louvre’s country directly. In biology 11 the word mule cues parentage. In technology 07 a model may remember the DNS layout. Check prerequisites and pre-edit target hits.
- The single symmetry, transitivity and subproperty pair per topic makes each a small subgroup. Report counts with disaggregated estimates. The intended derivation type may label an unchanged bridge.
- The source field is an author reference for the real-world basis. Fictional names and intentional counterfactuals have no external source. An independent citation audit is pending.

**Red errors found and corrected**

The review identified direct giveaways, incompatible premises, unbound references, a question paired with the wrong response type, and repeated unrelated controls. The corrections are in the author files. Sid 1 review marks were left untouched.

## Pending verification

Before drawing model-level conclusions, audit direct, paraphrase and both reasoning questions as well as each required premise. Report prior target hits, missing prerequisites and paired eligibility by topic, family and operation. Leave unknown expansion baselines unscored. Inspect competing derivations and consistency before treating these annotations as formal proofs. No model or GPU experiment was part of this authoring task.

## Final checks

| Topic | Revision feedback rounds | Expansion feedback rounds |
|---|---:|---:|
| Biology | 3 | 2 |
| Chemistry | 3 | 1 |
| Geography | 4 | 1 |
| Literature | 2 | 1 |
| Technology | 3 | 2 |

There were 22 groups of author feedback. The authors worked on one draft per assignment with in-place corrections. Cross-file edits followed, including standardizing both tag choices in biology 16 and changing the second USB consequence in technology 20 to the endpoint address. Review and corrections overlapped with drafting, so the counters do not isolate their cost.

The final export has 1,400 distinct normalized stems. All 200 revision–expansion DL comparisons match on target and ordered choices. All 200 paired locality questions are identical across operations, with no reused stem across unrelated pairs. Both interventions reference the same shared probes by construction. Each choice position occurs 16 or 17 times among 50 post-edit targets per operation, family and probe. The string-overlap diagnostic returned no candidates on the final export. These checks cannot rule out semantic shortcuts.

The frontend production build and five dataset tests passed. A Chromium smoke test used the built page with the actual output from the dashboard preview reader in a test route. It loaded 200 records, switched between operations, filtered for chemistry role chains, searched by pair ID, toggled answers, opened review notes and checked narrow-screen overflow. The test did not modify the running dashboard or start a server.

## Time and tokens

Times are UTC on 26 December 2026. Elapsed time includes reading, drafting, responding to feedback and self-checks. Agents ran in waves of up to three. Concurrent durations overlap.

| Assignment | Start | End | Elapsed | Input | Cached input | Uncached input | Output |
|---|---|---|---:|---:|---:|---:|---:|
| Geography revision | 08:46:26 | 08:55:00 | 8m 34s | 1,592,545 | 1,569,467 | 23,078 | 13,213 |
| Biology revision | 08:46:30 | 08:53:59 | 7m 29s | 1,418,845 | 1,390,051 | 28,794 | 12,680 |
| Chemistry revision | 08:46:35 | 08:55:41 | 9m 06s | 1,396,678 | 1,371,088 | 25,590 | 15,128 |
| Technology revision | 08:54:09 | 09:08:16 | 14m 07s | 1,340,926 | 1,293,387 | 47,539 | 18,188 |
| Literature revision | 08:55:28 | 09:08:41 | 13m 13s | 1,400,600 | 1,355,246 | 45,354 | 18,530 |
| Biology expansion | 08:55:48 | 09:03:13 | 7m 25s | 731,312 | 695,500 | 35,812 | 12,270 |
| Geography expansion | 09:03:25 | 09:10:10 | 6m 45s | 774,448 | 726,530 | 47,918 | 10,521 |
| Chemistry expansion | 09:08:27 | 09:13:58 | 5m 31s | 842,518 | 797,271 | 45,247 | 11,642 |
| Technology expansion | 09:08:50 | 09:13:46 | 4m 56s | 380,409 | 348,313 | 32,096 | 9,209 |
| Literature expansion | 09:10:19 | 09:15:38 | 5m 19s | 708,476 | 672,813 | 35,663 | 9,716 |
| All authors | | | 82m 25s | 10,586,757 | 10,219,666 | 367,091 | 131,097 |
| Coordinator through snapshot | | 09:16:09 | | 20,477,386 | 20,341,776 | 135,610 | 38,036 |
| Combined | | | | 31,064,143 | 30,561,442 | 502,701 | 169,133 |

The ten author jobs spanned **29m 12s** of wall time. The combined count includes the coordinator’s dashboard work, review, integration and checks up to the snapshot. The coordinator timer starts at 08:45:20, just before the first repository inspection. Elapsed time through the snapshot was **30m 49s**.

Usage comes from local session token counters for this task. Cached input is a subset of input. Output includes reported reasoning tokens. Repeated context and tool results count on every model call. The first three authors inherited longer context. Subsequent authors started with short assignments. These are usage counters, not a cost estimate. The snapshot excludes its own final reporting call and the chat response.
