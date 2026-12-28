# Sid Reasoning Dataset review

## Ten-topic edition, 27 December 2026

The unit is one shared reasoning question. The 100 pairs yield 200 records and 500 independent edits. Each topic contributes five questions per family per operation, including two role chains. One- and two-premise cases match between families within each topic. See [coverage and evaluation](README.md) for the subtype counts. IDs are local to this edition. Do not join old results by ID alone.

Three authors worked in parallel across nine topics. Technology was rewritten separately. Review covered the real and constructed versions together, with follow-up checks on the direction of relations, how alternative answers follow, shortcut clues and missing expansion links. The technology examples now use familiar systems, products, licenses and software. The opening question connects the Walkman to its maker and the currency of the maker’s country. In geography, a simultaneous broadcast requires applying a time difference in place of asking for a landmark’s time zone.

- Every question has three explanatory steps and each intervention has its own account of the effect. The steps are for readers. They are excluded from the experiment prompt and do not encode reasoning depth.
- Changing the selected edit changes the target within 62 revisions, including 28 concept and 34 role records. The other 38 revisions have a common target. Every expansion describes one completed world, with a different missing part selected for each edit.
- Validation checks coverage, matched choices and controls, prompt uniqueness across pairs, support exclusion, distinct targets, search freshness and counts. Within each operation, family and edit position, the A–E frequencies are equal for both direct and reasoning targets.
- The 1,600 slots per format include controls shared within each pair. The controls are intentionally shared between paired operations. Run the diagnostic script for possible lexical clues. It is a review aid.

## Two-format update

The five-choice and open export keeps the 100 scenario pairs, original reasoning stems and their stored MCQ conclusions. The prerequisite review led to wording changes for 79 revision links across 52 records. Three answer pairs were rephrased without changing their meaning. The 26 reasoning prompts with dedicated open wording include questions about examples, time intervals and relationships previously expressed through the choices. In the clock example the original and edited clock times have been checked against the corresponding MCQ intervals.

**Orange** — A short-answer example can be valid even if the author did not anticipate it. Check alternative answers particularly for instruments, landmarks, snack brands and images from other works. Open wording can affect scores independently of response format. The Saturn text category and Rome’s twin city remain candidates for replacement after retesting. The original search samples are about the canonical questions. The per-format pre-edit audit is the evidence for knowledge of individual premises and rules.

## Evidence for derivation

Open the premise and rule chip and expand the evidence panel for the queries, sampled URLs and counts. The dataset treats real conclusions as candidates for derivation. A different path or a remembered answer may still work.

- Two web searches per real revision combine the reasoning prompt with the original answer and check a shorter pair of phrases. One per expansion checks the fictional question with its completed answer for possible collisions. The 300 final web searches produced 1,682 sampled URLs counting repeats across searches. Two returned no sampled links.
- The SID 1 infini-gram counter checked two probes per revision in Dolma 1.7. RedPajama repeats whichever query has the higher Dolma count, taking the first in a tie. A dash means the second count was not requested. There is no real pre-edit gold answer for fictional expansions, so these do not receive corpus counts.
- Of 200 Dolma probes, 163 returned zero. Of 100 RedPajama cross-checks, 83 returned zero. The highest counts were 16 in Dolma and 19 in RedPajama. On 68 of the 100 real questions all three counts were zero. A nonzero count can result from two phrases appearing together without stating the conclusion. A zero count can miss other phrasings.
- The SID 1 Wikipedia checker provided 54 article texts including cached pages. Requests stopped on an HTTP 429. The other 46 revisions have no full article check. The screen checks selected terms in normalized article text. Four articles had matches and each includes a note explaining what was found. This can miss paraphrases, tables and captions.

## Revisions after screening

The Apollo 11 question now asks about releasing a pencil in a cabin. The previous radio blackout story could be answered directly. The Wright brothers question uses a timeline in place of recalling a particular US state. The Jupiter question asks how a probe could travel at a specified layer. The Miss Trunchbull question changed from the capital of the writer’s birth nation to a landmark in that nation. A probe pairing her name with Cardiff had 45 Dolma and 162 RedPajama matches, and the web sample included [theatre coverage](https://www.buzzmag.co.uk/matilda-musical-richard-hurst-interview-wales-millennium-centre-cardiff/). The Rubik’s Cube rule edit now puts the mark in the internal mechanism, matching the explanation and the need to remove a piece. All five transitivity rule targets have regression tests.

## Interpretation

**Orange** — The fictional support, a familiar association or the wording of an answer choice may cue a model. The diagnostic report flags Deimos and the asteroid belt, which are the objects being compared, and the Nintendo publishing rule, where the original publisher is also the platform brand. Inspect pre-edit performance and compare with support removed. The real question selection does not establish that a particular small model knows all prerequisites.

**Red** — No unresolved structural errors found in this edition. Changes to definitions, inverse links and everyday physical relations remain scoped counterfactuals. Check acceptance of the edited link before interpreting a failure to propagate. Model audits and formal checks have separate status indicators. No scores or proof results are assigned by this review.

## Formal and prior-knowledge review, 27 December 2026

The full export has 200 records, 500 interventions and 40 topic, operation and family combinations. The dashboard returned checks for all of them. HermiT evaluated 516 distinct abstract axiom sets, including subsets, with 2,049 endpoint checks. The verifier checked 500 before and 500 after states, including 250 deliberately incomplete expansion states. All 750 determinate states had one minimal proof and every post-edit proof used the selected edit. The proof type was confirmed on each full chain. See [scope and reproduction](README.md#formal-checks-and-justifications).

**Red, fixed.** Three expansion statements were tightened. Biology 05 explicitly defines a velch in both directions. Chemistry 09 now preserves the narel relation itself when the liquids exchange roles. Technology 09 previously excluded the reverse link, which expressed asymmetry. The new premise blocks Nuro in one direction and the rule applies the same restriction in both directions. The shared reasoning questions, options and correct outcomes are unchanged. The replacement audit is pinned to the updated export.

**Orange, interpretation.** Among 250 revision edits, 75 first-premise edits, 25 second-premise edits and 24 rule edits change which original links matter. These 124 interventions span 83 records. The edited link remains necessary. In the current encoding each omitted link is replaced by background information. Do not infer lower reasoning depth from this observation. For a comparison that specifically requires the original route, stratify by which links the final proof uses. The complete and filtered rows are in `proof_coverage.csv` and `revision_bypasses.csv`.

### Prior model knowledge

The review compared revision questions and their paraphrases with the saved SID 1 prompts and reference answers for Qwen3-4B, SmolLM3-3B and Llama-3.1-8B-Instruct. Candidate retrieval used TF-IDF word overlap, normalized references and targeted searches for the same entities. The selected matches were reviewed for the same fact and direction. This is evidence of shared content. It cannot establish author provenance or measure SID Reasoning performance directly.

For 38 prerequisite links in 31 revision scenarios, 63 comparable SID 1 prompts were retained. All three models passed every selected prompt for 32 links. The remaining six links varied by model or wording. Each cell gives correct responses over the matched prompts for that model.

| Link | Qwen | SmolLM | Llama |
| --- | ---: | ---: | ---: |
| Biology 10, panda habitat | 5/5 | 5/5 | 3/5 |
| History 01, Brazil's coalition | 3/4 | 3/4 | 4/4 |
| History 10, Napoleon's final exile | 4/4 | 3/4 | 4/4 |
| People 01, Michael Collins's role | 2/4 | 4/4 | 4/4 |
| People 01, command module pilot's location | 4/7 | 3/7 | 6/7 |
| People 06, Prince Philip's wife | 3/4 | 4/4 | 4/4 |

Check People 01 first when current MCQ scores arrive. All three models recognized Collins's role with explicit choices. Some open answers and questions about where the pilot stayed were weaker. In Literature 09, SID 1 used two different references for London's country. The present question asks for the UK nation. In Technology 07 all three models correctly identified C and Dennis Ritchie separately. On the joint question all missed the open version and passed the replacement record's MCQ version. These findings support retaining those scenarios until there is direct evidence about their prerequisites.

The local results folder contains `sid1_matches.csv` with the actual source runs, prompts, responses and scores, plus `sid1_coverage.csv` covering all 250 revision links. A blank is a missing match. Related questions, intermediate answers and controls are separate from the 38 links. Several old wordings can test the same fact and should not count as independent observations. Unmatched links require the current audit. Fictional expansions have no pre-edit gold for their inserted links.

---

## Historical validation of the five-topic, 240-record design

The following material applies only to older exports.

The 240-record redesign retains 50 paired scenarios from the earlier collection in the single-premise format, with one of their two reasoning questions. The remaining 70 pairs use newly authored or revised material. The new structure supports 600 independent interventions. The original record identifiers remain local identifiers, without longitudinal equivalence.

## Checks for the 240-record edition

- Check the 24-slot design independently within each topic and operation. Verify family, subtype and editable premise counts, paired options, stable controls, direct targets, support exclusion, option balance and export freshness.
- The second-link edit in each transitivity revision has a regression check tying its direct target to its expected consequence. This catches inconsistent mappings between outer categories and answers.
- Direct targets are balanced across A, B and C by operation, family and edit position. Shared reasoning choices can support several targets. Their positions differ by at most two counts within each corresponding group.
- The diagnostic script reports repeated stems, literal copies of direct targets and possible option clues. It cannot establish semantic validity.

## Interpretation

- A premise count measures independently edited assertions. Scenarios may also require fixed knowledge, including facts about the alternative intermediate entity. The type labels describe intended inferences. They do not guarantee that a model follows that proof.
- Expansion uses complementary context and fictional names. Removing the support or the edit is a useful shortcut check. Do not score a null pre-edit answer as incorrect.
- Some counterfactuals conflict with ordinary definitions, physical regularities or familiar associations. Review them as scoped interventions and check alternative proofs and pre-edit performance before making claims about reasoning. Interpretation of reciprocal links and modified transitivity rules needs particular attention.
- Thirty-two revision records use different answers across their interventions. The remaining revisions and all expansions have a common target. Compare each with its own gold control.
- The basis fields vary in specificity. Independent source verification, formal proof checks and pre-edit model audits are pending.

---

# Historical review of the previous 200-record design

The following notes describe the earlier export only. Its question counts, slots and review rounds do not apply to the current dataset.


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
