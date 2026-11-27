# Literature review of the current editing-method suite

Reviewed 27 November 2026. Scope: all 21 catalog entries, including 19 runnable methods and the two unavailable entries. This is a literature and implementation review, not a new performance evaluation. Recommendations below are judgments for Sid's study of knowledge structure and reasoning portability.

The 19 runnable entries comprise 17 parameter-editing configurations and two contextual methods. “Runnable” means available on at least some supported combinations, not that every method supports every model, dataset or edit operation.

The literature supports retaining methods that test different explanations of editing success: ordinary optimization, low-rank adaptation, associative-memory updates, attention preservation, neuron selection, and explicit portability objectives. Citation counts help establish recognition, but do not establish reliability. Several influential papers directly question the assumptions behind widely used editors; these objections strengthen the case for a granular portability study.

My recommendation is to protect FT-M, LoRA, ROME, AlphaEdit, SADR, FiNE, IFMET and LTI from being discarded solely by an aggregate screening score. Treat LoCo as an experimental adaptation, and FiDAL as a configurable locating experiment. MEMIT and PMET remain valuable matched controls for LTI and IFMET even when batch-editing scalability is outside the study. This review does not change the suite or launch experiments.

## Citation snapshot

Counts are source-paper citations retrieved on **2026-11-27**, using **Semantic Scholar as the primary consistent index** and OpenAlex as a separate cross-check. They are not Google Scholar counts. Indexes differ substantially in coverage and record merging. Do not add their counts, or add preprint and conference records. A citation may discuss a method critically or only mention it.

The accompanying [JSON snapshot](method_citation_snapshot_2026-11-27.json) preserves paper identifiers, titles, API responses, retrieval times, selected OpenAlex records and duplicate-record notes. Each number below links to its indexed paper record.

| Method | Status | Semantic Scholar | OpenAlex |
| --- | --- | ---: | ---: |
| FT-M | core | not a distinct paper | not a distinct paper |
| FT-L | non-core | not a distinct paper | not a distinct paper |
| LoRA | core | [26,604](https://www.semanticscholar.org/paper/a8ca46b171467ceb2d7652fbfb67fe701ad86092) | [39,127](https://openalex.org/W3168867926) |
| ROME | core | [3,883](https://www.semanticscholar.org/paper/996445d847f06e99b0bd259345408a0cf1bce87e) | [4,376](https://openalex.org/W7133236469) |
| SADR (ROME) | core | [10](https://www.semanticscholar.org/paper/c2c438832f28e3bf5f3200808eb20e2fc7a1fd70) | [8](https://openalex.org/W4407819926) |
| MEMIT | non-core | [1,423](https://www.semanticscholar.org/paper/2fe1ac0b09cc0f50eb83eef6c7c6b45ac8b12413) | [1,243](https://openalex.org/W4306313145) |
| PMET | non-core | [265](https://www.semanticscholar.org/paper/a95ee02fd85a3734bf19bb4bbc6ef3ea22c96cc9) | [298](https://openalex.org/W4393147125) |
| AlphaEdit | core | [354](https://www.semanticscholar.org/paper/f212ca51d941ee686341d43eb167fcbd7e78807c) | [334](https://openalex.org/W4403882889) |
| WilKE | non-core | [62](https://www.semanticscholar.org/paper/dfbbc9373a575fb3031cd195c7aa616e183f0b60) | [75](https://openalex.org/W4402670752) |
| FiDAL | core | [0](https://www.semanticscholar.org/paper/32571da756f36857bba51d5ee673b837eb4d3bec) | [2](https://openalex.org/W7166888331) |
| FiNE | core | [33](https://www.semanticscholar.org/paper/d9a219d07e35d22c027e510cf7604c3280e39416) | [38](https://openalex.org/W6948129218) |
| Knowledge Neurons | non-core | [826](https://www.semanticscholar.org/paper/2c871df72c52b58f05447fcb3afc838168d94505) | [1,016](https://openalex.org/W3152884768) |
| NMKE | non-core | [11](https://www.semanticscholar.org/paper/3d2189fc18e58589b8666f9884791d0e056424d7) | [4](https://openalex.org/W7196925100) |
| SNKE | unavailable | [0](https://www.semanticscholar.org/paper/95481161d2afd3233a6ab45ab9dd043cebd9a989) | [0](https://openalex.org/W7204209632) |
| CaKE | non-core | [16](https://www.semanticscholar.org/paper/9612f21153f328bbe2d3a293d37e836e1a7b4cec) | [22](https://openalex.org/W4416036759) |
| MCircKE | unavailable | [1](https://www.semanticscholar.org/paper/fbf7c7bf0299c46ac11c53e0d1d2352ff0d87c07) | [2](https://openalex.org/W7152117782) |
| IFMET | core | [49](https://www.semanticscholar.org/paper/617f7134afe5b18408a1bd605b199558b5ed58cb) | [49](https://openalex.org/W4403344795) |
| LTI | core | [49](https://www.semanticscholar.org/paper/e4148c7b73aeb7602070d605df13473c7748bc97) | [40](https://openalex.org/W4403364891) |
| LoCo | core | [41](https://www.semanticscholar.org/paper/6be2e46c18967da1b8cc550a63041025b2b0c1d8) | [42](https://openalex.org/W4403752329) |
| IKE | non-core | [421](https://www.semanticscholar.org/paper/ff2a0fb125e7f03428420230c6ecbeafd4cf07a8) | [426](https://openalex.org/W4389518797) |
| SCR | non-core | [18](https://www.semanticscholar.org/paper/b70ba33f9e5546e2c78e4124db0b0d02d0d5ad2d) | [19](https://openalex.org/W6966831806) |

FT-M and FT-L are baseline variants rather than separately indexed publications. Related references include [Modifying Memories in Transformer Models](https://arxiv.org/abs/2012.00363), with 302 Semantic Scholar citations, and the ROME paper. Assigning ROME's entire citation count to either FT variant would be misleading.

LoRA's count covers its much broader adaptation literature, not just knowledge editing. LoCo's count belongs to the source consistency-training paper, not to this project's editing adaptation. The same distinction applies to paper-derived reimplementations.

Record-resolution details matter particularly for these entries:

- **Knowledge Neurons:** OpenAlex contains separate conference and preprint records; the table uses the conference record, not their sum.
- **FiDAL:** the conference record has two OpenAlex citations; a separate poster record has zero. Zero Semantic Scholar citations is an indexing/adoption observation, not evidence of poor results.
- **SNKE:** online publication is in 2026, but Semantic Scholar assigns its journal issue to 2027. The paper is already available online.
- **SCR:** the catalog points to the March 2025 paper. A closely related May paper, [Revisiting Knowledge Editing: A Contextual Reasoning Perspective](https://arxiv.org/abs/2505.18690), has 0 Semantic Scholar / 1 OpenAlex citations in this snapshot. These are separate records; their counts are not combined.
- **FiNE:** this review counts the original 2025 paper, not the later similarly named extended paper. **CaKE** here means circuit-aware editing, not other papers that reuse that acronym.

## What counts as evidence against a method?

The distinctions used throughout this report are:

1. **Direct empirical challenge:** a paper evaluates the named editor and demonstrates a failure under stated conditions.
2. **Challenge to a shared principle:** evidence questions localization, sparse storage or another assumption; it may not evaluate a newer method using that assumption.
3. **An original paper's own limitations:** these define its demonstrated scope and are not an independent replication.
4. **Project-specific assessment:** observations from the current implementation and my inferences about the proposed comparison.

For several newer methods, I found no dedicated independent rebuttal. That means the search did not locate one; it does not establish that their claims have been independently confirmed. Original method comparisons are also not independent replications of their own proposed method.

## The main debates that affect this suite

### 1. Finding a causal location does not necessarily find the best editing location

Hase et al., **Does Localization Inform Editing?** (NeurIPS 2023), find that causal-tracing results do not reliably predict the best layer for an effective edit. The experiment distinguishes where a representation contributes to recovering an answer from where an intervention can successfully change it. This challenges a simple localization-to-editing story, rather than proving that local edits cannot work. [Paper](https://arxiv.org/abs/2301.04213).

This is central to interpreting ROME and related fixed-layer methods. It also means that tracing and editing performance in this project should be compared empirically. It does not directly refute WilKE's relative-update criterion or FiDAL's Fisher criterion: those use different signals.

### 2. A neuron associated with a fact may encode query processing, and facts may have redundant representations

Niu et al., **What does the Knowledge Neuron Thesis Have to do with Knowledge?** (ICLR 2024), show that successful neuron interventions need not uniquely identify factual storage; related interventions also affect linguistic phenomena. [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/013d743db3c684957305d32017f13339-Abstract-Conference.html).

Chen et al., **Knowledge Localization: Mission Not Accomplished? Enter Query Localization!** (ICLR 2025), question rigid localization to a few neurons and emphasize query-dependent processing. [Paper](https://arxiv.org/abs/2405.14117). **Cracking Factual Knowledge** (ACL 2025) finds multiple, overlapping neuron sets associated with the same fact, complicating one-fact/one-neuron-set interpretations. [Paper](https://aclanthology.org/2025.acl-long.505/).

These are especially relevant to KN and to the interpretation of FiNE, NMKE and SNKE. They do not demonstrate that every later neuron editor fails. A useful test is whether an edit transfers across paraphrases and reasoning forms that access the same fact differently.

### 3. Recalling an edited association is weaker than using its consequences

**MQuAKE** (EMNLP 2023) exposes cases where successful edited-fact recall does not translate into successful multi-hop answers. Its original evaluations concern the editors available at that time; they cannot establish failure of every later portability method. [Paper](https://arxiv.org/abs/2305.14795).

**RippleEdits**, introduced in **Evaluating the Ripple Effects of Knowledge Editing in Language Models** (TACL 2024), evaluates consequences of an edit beyond the edited statement. Its contextual baseline is strong in its evaluation. [Paper](https://aclanthology.org/2024.tacl-1.16/).

These directly motivate this study. Your role chains, inheritance, subproperties, existential and universal restrictions can distinguish *which* consequences fail, rather than treating portability as a single score. The recommendation to use those distinctions is my synthesis, not a claim that these benchmarks already cover your full logic taxonomy.

### 4. Forward changes need not transfer to reverse questions

**Untying the Reversal Curse via Bidirectional Language Model Editing** introduces BIRD and BAKE and investigates failures of reverse queries after forward edits. [Paper](https://arxiv.org/abs/2310.10322).

For this dataset, reverse-direction tests should respect the relation's semantics. A role need not be functional or bijective: “A teaches B” does not make A the unique answer to every inverse question about B. This is a reason to separate valid inverse-role entailments from assumptions of unique reversibility. It is also a reason not to interpret high forward efficacy as complete relational updating.

### 5. Specificity metrics can miss contextual side effects, and MLP edits can alter attention

**Detecting Edit Failures In Large Language Models: An Improved Specificity Benchmark** (Findings ACL 2023) introduces CounterFact+ and demonstrates unwanted effects that simpler specificity tests miss. [Paper](https://aclanthology.org/2023.findings-acl.733/).

The SADR paper gives a more mechanistic diagnosis: editing feed-forward weights can produce excessive attention to the subject, and selective attention regularization can mitigate that behavior. [SADR paper](https://arxiv.org/abs/2502.14838).

This makes SADR a meaningful ROME comparison even though it primarily targets specificity. Preserving attention is not a guarantee of correct logical consequences; your evaluation can test whether its restraint also helps, hurts or leaves portability unchanged.

### 6. Strong target-fitting can damage general capabilities; implementation details also matter

**Model Editing Harms General Abilities of Large Language Models: Regularization to the Rescue** (EMNLP 2024) demonstrates capability damage and proposes RECT to constrain relative weight changes. [Paper](https://aclanthology.org/2024.emnlp-main.934/).

However, **Rebuilding ROME** (EMNLP 2024) identifies an implementation-related source of collapse during sequential editing and proposes r-ROME. Some failures therefore concern a particular implementation rather than an unavoidable consequence of rank-one updating. [Paper](https://aclanthology.org/2024.emnlp-main.1210/).

These motivate capability/locality checks and precise implementation descriptions. Neither RECT nor r-ROME is counted as a current catalog method here. Long sequential collapse and failure of a single independent edit are also different findings.

### 7. AlphaEdit has both supportive reproduction evidence and substantive qualifications

The **2026 AlphaEdit reproducibility study** reproduces the original results broadly, while reporting a fluency/consistency discrepancy, uneven transfer to additional architectures, and degradation over much longer editing sequences. This is a supportive reproduction with important scope limits, not a failed replication. It is a preprint. [Study](https://arxiv.org/abs/2606.26783).

**The Labyrinth and the Thread** (ICML 2026) questions whether specialized null-space operations explain stability, emphasizing accumulated editing constraints and equivalence between one-time and sequential formulations. Its null-space ablation includes a “Memorize-the-Latest” setting without the requirement to preserve historical edits; that qualification matters before transferring its conclusion to preservation tasks. [Paper](https://arxiv.org/abs/2605.26670).

AlphaEdit's linear constraint protects selected key directions under its formulation. It is not a guarantee that every output distribution or every logical consequence of all untouched facts stays invariant. Keep AlphaEdit as a strong modern reference, and test preservation and reasoning directly.

### 8. Changing an answer need not erase the old knowledge

**Exposing the Illusion of Erasure in Knowledge Editing for LLMs**, accepted to NeurIPS 2026, recovers original information through adversarial elicitation after edits. It evaluates ROME, MEMIT, FT-L and MEND, and includes KN experiments. Its interpretation is that several interventions suppress expression rather than fully erase knowledge. [Paper](https://arxiv.org/abs/2606.23276).

This is particularly relevant to this project's deletion operation. Training an “I don't know” response establishes behavioral deletion under evaluated prompts, not certified removal of the underlying information. The paper does not directly evaluate all your newer editors, and its theoretical assumptions should not be promoted to an unrestricted impossibility theorem.

### 9. Some literature challenges parameter editing more broadly

**Emptying the Ocean with a Spoon: Should We Edit Models?** (Findings EMNLP 2023) is a position paper questioning whether editing is a dependable general solution to factual correction. It is a conceptual critique, not a controlled ranking of all current methods. [Paper](https://aclanthology.org/2023.findings-emnlp.1012/).

**Revisiting Parameter-Based Knowledge Editing** (ICML 2026) evaluates multiple weight editors, including ROME, MEMIT, PMET, AlphaEdit and FT-L, and reports capability and complex-knowledge failures relative to contextual reasoning. Its theory depends on assumptions about representation geometry and perturbations; it does not prove every possible parameter edit must fail. [Paper](https://proceedings.mlr.press/v306/ren26p.html).

The latter paper shares authors with the SCR papers, so these should not be counted as independent replications by unrelated groups. Contextual methods also receive information at inference time that parameter editors must internalize. They are useful controls with different costs and inputs.

### 10. Fine-tuning should not be dismissed using a weak historical configuration

**Fine-tuning Done Right in Model Editing** (ICLR 2026) argues that training organization and localization explain some poor fine-tuning results. Its main contribution concerns multi-edit training, so it is not direct evidence of superiority in this project's independent single-edit setting. It does support keeping a competent FT baseline. [Paper](https://arxiv.org/abs/2509.22072).

**LoRA Learns Less and Forgets Less** (TMLR 2024) finds a capacity/preservation tradeoff relative to full fine-tuning in adaptation tasks. Those are substantially larger training settings than single-fact editing; the relevance here is a hypothesis about limited update capacity, not a demonstrated knowledge-editing ranking. [Paper](https://arxiv.org/abs/2405.09673).

## Review of every catalog entry

### FT-M — core; a necessary optimization baseline

**Purpose.** Establish how much carefully configured gradient training alone achieves, without a special storage-location or logical-propagation mechanism. There is no distinct FT-M paper to rank by citations.

**Evidence and concerns.** The fine-tuning reassessment above argues against treating historical poor results as a verdict on all fine-tuning. Capability damage and prompt overfitting remain relevant failure modes; whether they occur depends on the layers, budget and objective.

**Project assessment.** [checkpointed_ft.py](../experiments/run_experiment/checkpointed_ft.py) trains the full target continuation with prompt/padding masks and an answer terminator. **Keep in the main comparison.** Report its layer selection and tuning budget so a weak configuration does not become an artificial justification for more elaborate editors.

### FT-L — non-core; a historical constrained baseline

**Purpose.** Represent the constrained fine-tuning baseline associated with the ROME comparison, rather than a separately published method. [ROME paper](https://arxiv.org/abs/2202.05262).

**Evidence and concerns.** FT-L is directly included in the 2026 broad parameter-editing and erasure critiques discussed above. Those findings concern the evaluated variant; they should not be generalized to FT-M.

**Project assessment.** In [checkpointed_ft.py](../experiments/run_experiment/checkpointed_ft.py), `prompt_last` scores all target token IDs against the same last-prompt next-token distribution, alongside a weight-change constraint. For multi-token answers this differs materially from autoregressive continuation training. **Use as a historical or appendix control**, not the sole representative of fine-tuning.

### LoRA — core; widely recognized, but its citations are not editing validations

**Purpose.** A low-rank trainable update provides a useful contrast with direct weight optimization and closed-form associative updates. The original paper establishes parameter-efficient adaptation, not universal single-fact editing reliability. [Original paper](https://arxiv.org/abs/2106.09685).

**Evidence and concerns.** Its 26,604 citations primarily establish broad recognition. The TMLR study above suggests a capacity/forgetting tradeoff, with indirect relevance to this task. Do not read “low rank” as either automatically sufficient for a structured edit or automatically too weak.

**Project assessment.** **Keep as a main baseline.** Current Qwen3-4B-Base defaults use rank 8 and query/value projections; LoCo uses rank 128 across attention and MLP projections. Actual run overrides must be checked, and a LoCo comparison needs a matched adapter control.

### ROME — core; the canonical single-fact associative editor

**Purpose.** A covariance-aware rank-one MLP update changes a factual association. Its 3,883 citations make it the strongest recognizable editing anchor in this inventory. [Original paper](https://arxiv.org/abs/2202.05262).

**Evidence and concerns.** The localization paper challenges its mechanistic interpretation; MQuAKE and ripple-effect evaluations challenge the inference that edited recall establishes complete updating. CounterFact+, r-ROME and the erasure study expose other failures under specific conditions. These are different objections, not interchangeable evidence that ROME always fails.

**Recommendation.** **Keep.** It supplies a particularly interpretable baseline for testing whether ABox associations transfer differently from TBox/RBox consequences, and it is the required control for SADR. Record the implementation and layer choice.

### SADR (ROME) — core; a targeted attention-preservation intervention

**Purpose.** The ICLR 2025 paper **Revealing and Mitigating Over-Attention in Knowledge Editing** regularizes attention heads selected for excessive subject attention during target-vector optimization. It augments an editor rather than introducing a new memory architecture. [Original paper](https://arxiv.org/abs/2502.14838).

**Evidence and concerns.** The paper's direct rationale is a failure of existing editing behavior. I found no dedicated independent refutation of SADR. Its attention criterion is a limited behavioral proxy, and improved specificity is not a demonstrated guarantee of description-logic portability.

**Project assessment.** [sadr.py](../experiments/run_experiment/sadr.py) implements the ROME combination. **Keep paired with ROME** under comparable budgets; its 10 citations should not disqualify a clean test of a distinct mechanism.

### MEMIT — non-core; more than a batch-scalability reference

**Purpose.** Distribute associative updates over multiple MLP layers. Its original main advantage is mass editing, which is outside your priority. [Original paper](https://arxiv.org/abs/2210.07229).

**Evidence and concerns.** MQuAKE, capability-preservation and erasure results include this family. Multi-layer writing does not by itself ensure that the right inference pathway uses a changed fact. Its 1,423 citations establish substantial influence, not immunity to those concerns.

**Recommendation.** You need not reinstate a large batch-editing campaign. **Retain single-edit MEMIT as a matched control for LTI and the default FiDAL combination**, at least on the development subset used to establish their added value. Otherwise a gain could come from the underlying editor rather than the new mechanism.

### PMET — non-core; an important IFMET control

**Purpose.** **Precise Model Editing in a Transformer** refines target-value optimization and multi-layer editing. Its original emphasis includes multiple edits. [Original paper](https://arxiv.org/abs/2308.08742).

**Evidence and concerns.** The 2026 parameter-editing critique includes PMET. IFMET's motivation also challenges the adequacy of shallow, explicit-subject editing for indirect multi-hop retrieval. That is a reason to test PMET against its extension, not proof it fails every multi-hop question.

**Recommendation.** Its 265 citations make it an established reference, but fame alone need not earn a full matrix. **Use single-edit PMET as the matched base control for IFMET.** This answers whether the furtherance step contributes without requiring a batch-scaling experiment.

### AlphaEdit — core; a strong modern preservation reference

**Purpose.** Project updates to reduce interference with preserved key directions. The ICLR 2025 paper has 354 citations in the primary index. [Original paper](https://arxiv.org/abs/2410.02355).

**Evidence and concerns.** The reproduction and regularization debate above are unusually informative: original-scope results are supported, while architecture transfer, long sequences and interpretations of the projection's necessity are qualified. The broader 2026 evaluation also includes AlphaEdit.

**Project assessment.** **Keep.** State what its covariance-derived projection protects, rather than describing it as preserving all unrelated knowledge or logical consequences. The reproduction's findings on additional model families are reasons for architecture-specific evaluation; they do not establish failure on all four families in this project.

### WilKE — non-core; a useful adaptive-location alternative

**Purpose.** Select editing layers dynamically using a criterion related to the required relative weight change, rather than always choosing one fixed layer. [Original paper, Findings ACL 2024](https://aclanthology.org/2024.findings-acl.207/).

**Evidence and concerns.** Its 62 citations indicate more accumulated use than FiDAL. I found no dedicated independent falsification. The causal-tracing critique is relevant background but does not directly test WilKE's distinct selection rule.

**Project assessment.** [wilke.py](../experiments/run_experiment/dynamic/wilke.py) evaluates candidates using ROME-style computations, making the scan potentially costly. **Screen as an adaptive-location alternative**, logging selected layers and total locating cost. It need not occupy the full experiment matrix if FiDAL already supplies that contrast and WilKE adds little on dev.

### FiDAL — core; promising locator, but this is a hybrid implementation

**Purpose.** **Fisher-Driven Adaptive Locating** uses proxy adaptation and Fisher information to select matrices for editing. It is recent: 0 Semantic Scholar / 2 OpenAlex citations. [Original paper, ACL 2026](https://aclanthology.org/2026.acl-long.957/).

**Evidence and concerns.** No dedicated independent rebuttal was located. Fisher sensitivity to adapting an edit is not, by itself, proof that a selected matrix uniquely stores that fact; that is my interpretation of the measurement, not a published refutation.

**Project assessment.** [fidal.py](../experiments/run_experiment/dynamic/fidal.py) documents a paper-based reimplementation. The paper's main write step uses UnKE; yours defaults to MEMIT and narrows candidates to writable matrices. **Label it “FiDAL locator + MEMIT” and compare against MEMIT.** Retain if adaptive location is a study question; otherwise it is a reasonable screening candidate.

### FiNE — core; the strongest current reason to include a modern neuron editor

**Purpose.** **Precise Localization of Memories** combines fine-grained neuron localization with a targeted edit rather than a whole-layer rewrite. [Original paper, ICLR 2025](https://arxiv.org/abs/2503.01090).

**Evidence and concerns.** Its 33 citations offer less independent scrutiny than KN's older literature. Query localization and redundant neuron sets challenge simple interpretations of localized knowledge, but are not direct experiments showing that FiNE fails. No dedicated independent rebuttal was located.

**Project assessment.** [fine.py](../experiments/run_experiment/dynamic/fine.py) records architectural and numerical adaptations of author code. **Keep as the modern neuron representative**, and test transfer across different ways of querying a fact. Distinguish this implementation's source paper from the newer similarly named FiNE extension.

### Knowledge Neurons (KN) — non-core; foundational, with unusually direct conceptual criticism

**Purpose.** Attribute factual behavior to particular feed-forward neurons and intervene on them. [Original paper, ACL 2022](https://aclanthology.org/2022.acl-long.581/).

**Evidence and concerns.** Its 826 citations make it influential, but the knowledge-neuron thesis and query-localization papers directly challenge its interpretation. Degenerate-neuron findings complicate uniqueness, while the erasure study includes KN. These results give KN a useful historical role rather than making it the default modern editor.

**Project assessment.** The current wrapper needs the original answer for attribution, limiting its eligibility for insertions with no known old answer. **Keep on an eligible diagnostic subset or in the appendix.** Report missing eligibility as such, rather than scoring unsupported edits as failures or silently changing the comparison population.

### NMKE — non-core; a sparse-update test built on AlphaEdit

**Purpose.** **Edit Less, Achieve More** adds dynamic sparse neuron masking to lifelong editing. [Original paper, NeurIPS 2025](https://arxiv.org/abs/2510.22139).

**Evidence and concerns.** It has 11 citations; no dedicated independent rebuttal was located. Neuron-localization critiques and the distinction between long-sequence retention and single-edit portability remain relevant, but are not direct negative NMKE evaluations.

**Project assessment.** [nmke.py](../experiments/run_experiment/dynamic/nmke.py) applies neuron masks within an AlphaEdit-style update loop. A subsequent coordinate mask does not automatically inherit an unmasked projection's algebraic guarantees; that is a technical caution, not an observed failure or a literature result. **Screen against AlphaEdit with matched settings** if sparse intervention is a hypothesis of interest; otherwise FiNE already supplies a neuron-level contrast.

### SNKE — unavailable; weak practical case for immediate inclusion

**Purpose.** **Structure-guided neural mask knowledge editing for large language models via graph-aware attribution** proposes incorporating structural relationships into neuron-mask selection. [Publisher record](https://doi.org/10.1016/j.ins.2026.124051).

**Evidence and concerns.** It has zero citations in both indexes. The publisher's full text was inaccessible during this search; the mechanism assessment is therefore limited to the accessible abstract/metadata. There is insufficient evidence here for a detailed independent technical verdict, and no dedicated rebuttal was located.

**Project assessment.** The catalog marks it unavailable. **Defer on implementation and validation grounds**, not because zero citations establish that its principle is unsound. Graph-aware attribution is potentially relevant to your structural questions, but that relevance does not substitute for a verified implementation.

### CaKE — non-core; relevant portability mechanism with a data-budget confound

**Purpose.** **Circuit-aware Editing Enables Generalizable Knowledge Learners** uses circuit-derived information and augmented training to improve generalization. [Original paper, EMNLP 2025](https://aclanthology.org/2025.emnlp-main.572/).

**Evidence and concerns.** MCircKE explicitly motivates a more direct circuit intervention in contrast to indirect training-based realignment. This is a newer method's criticism, not an independently settled refutation of CaKE. Shared concerns include whether derived circuits and generated examples transfer across query forms.

**Project assessment.** [cake.py](../experiments/run_experiment/cake.py) currently supports specific MQuAKE subsets and requires CaKE data. **Defer a Sid-dataset comparison until its generation and data-access protocol exists.** A gain using additional reasoning examples needs an appropriate training-data control; do not train on your held-out crafted reasoning chains.

### MCircKE — unavailable; a direct mechanistic portability proposal

**Purpose.** **Addressing the Reasoning Gap** maps reasoning-related circuits and directly intervenes on them. Its criticism of CaKE is that indirect training pressure need not precisely realign the relevant circuit. [Original paper, Findings EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.303/).

**Evidence and concerns.** With 1 Semantic Scholar / 2 OpenAlex citations, independent scrutiny is very limited. No dedicated rebuttal was located. Its circuit-dependent account is an interesting hypothesis, not a demonstrated solution to all quantified or role-compositional reasoning.

**Project assessment.** It remains unimplemented here. A [third-party CircuitKIT implementation](https://github.com/Lexsi-Labs/CircuitKIT/blob/main/CHANGELOG.md) surfaced in the search, so “no implementation exists anywhere” would be too strong; fidelity was not established. **Defer until a verified port is affordable**, rather than adding an unvalidated entry to the main matrix.

### IFMET — core; directly targets a retrieval-path explanation of portability failure

**Purpose.** **Locate-then-edit for Multi-hop Factual Recall** argues that an implicit subject in a multi-hop query can access knowledge at a different location from explicit-subject recall. IFMET adds a deeper furtherance edit using indirect descriptions. [Original paper, ICML 2025](https://proceedings.mlr.press/v267/zhang25aq.html).

**Evidence and concerns.** Its 49 citations do not amount to an independent validation across all logical structures. Generated supporting descriptions can be wrong or unhelpful; compositional factual recall also differs from universal/existential reasoning. No dedicated independent rebuttal was located.

**Project assessment.** [ifmet.py](../experiments/run_experiment/portability/ifmet.py) documents a paper-based PMET reimplementation, custom support prompts and depth scaling. **Keep**, compare with PMET, and distinguish support-generation failure from failure to internalize a valid support path.

### LTI — core; a clean test of transferring contextual inference into weights

**Purpose.** **Uncovering Overfitting in Large Language Model Editing** constrains edited behavior using the model's behavior with the new fact in context. [Original paper, ICLR 2025](https://arxiv.org/abs/2410.07819).

**Evidence and concerns.** The paper acknowledges that the contextual teacher must reason correctly, and that its treatment of structured triples does not establish generality to complex knowledge. It has 49 citations; no dedicated independent rebuttal was located. This dependence is particularly relevant to your harder logical families.

**Project assessment.** [lti.py](../experiments/run_experiment/portability/lti.py) ports the MEMIT-based objective and documents corrected token alignment relative to upstream code. **Keep with a MEMIT control.** Its teacher is the same pre-edit model supplied the edit in context; measure that teacher's success so weak reasoning is not confused with failed parameter writing.

### LoCo — core; highly relevant experiment, with a different evidential status

**Purpose.** The source **Logically Consistent Language Models via Neuro-Symbolic Integration** trains beliefs to satisfy logical constraints using semantic loss. It is a consistency-training paper with 41 citations, not an established single-edit benchmark method. [Original paper, ICLR 2025](https://arxiv.org/abs/2409.13724).

**Evidence and concerns.** Its own limitations include prompt dependence, reliance on correct constraints and a conditional-independence approximation for fact beliefs. Consistency over supplied propositions does not guarantee factual truth or complete quantified entailment. No dedicated independent rebuttal was located.

**Project assessment.** [loco.py](../experiments/run_experiment/portability/loco.py) generates implications and adds completion training. **Keep as “LoCo-inspired editing adaptation”**, with matched LoRA/data controls. Check exclusivity only where an old/new pair really is contradictory: a non-functional role can legitimately have multiple fillers. This is my semantic caution about applying the encoding, not a verdict that the current dataset contains such an error.

### IKE — non-core; a strong contextual comparator outside the parameter-only ranking

**Purpose.** **Can We Edit Factual Knowledge by In-Context Learning?** uses demonstrations to make a model apply an edit through its context. It has 421 citations, substantial recognition for a contextual baseline. [Original paper, EMNLP 2023](https://aclanthology.org/2023.emnlp-main.296/).

**Evidence and concerns.** The main mismatch with your primary comparison is methodological: IKE receives contextual information at answer time and does not store the update solely in model parameters. A good result therefore establishes something different. Context length, demonstration selection and inference cost should be reported.

**Recommendation.** **Use separately as a contextual comparator**, not as evidence that a weight editor had the same information or compute budget. Your own edit-in-context control may be simpler for diagnosing base-model reasoning ability than a full IKE experiment.

### SCR — non-core; a useful competing position, but not an independent weight editor

**Purpose.** **Knowledge Updating? No More Model Editing! Just Selective Contextual Reasoning** retrieves updated facts and decides when to use them. [Original March 2025 paper](https://arxiv.org/abs/2503.05212).

**Evidence and concerns.** The 2026 broad critique supports this direction in its tested settings, but has overlapping authors and should not be counted as independent confirmation. SCR's result depends on access to the right fact and the confirmation/reasoning step. Its 18 citations belong to the March paper, not the related May record.

**Project assessment.** [scr.py](../experiments/run_experiment/scr.py) explicitly documents a best-effort reconstruction. **Keep in a separate contextual section** if retrieval/selection is a research question. A parameter-only main table should not pool it with weight editors.

## Selection strategy for this project's screening stages

The recommendations below concern scientific coverage, not predictions of who will win.

| Role | Methods | Reason |
| --- | --- | --- |
| Essential optimization references | FT-M, LoRA | Establish whether specialized editing beats competent ordinary optimization and efficient adaptation. |
| Associative editing references | ROME, AlphaEdit | A recognizable single-fact anchor and a strong modern preservation formulation. |
| Attention-preservation contrast | SADR paired with ROME | Tests a specific diagnosed side effect using an otherwise closely related editor. |
| Neuron-level contrast | FiNE | A modern sparse intervention representative; KN is useful history, NMKE an optional second hypothesis. |
| Portability specialists | IFMET, LTI | Test retrieval-path augmentation and contextual-inference transfer, respectively. |
| Experimental logical objective | LoCo-inspired adaptation | Directly related to the study's motivation, but requires matched adapter and data controls. |
| Optional adaptive location | FiDAL, or WilKE | Include if location adaptation is a question you want to answer; their cost and implementation differences matter. |
| Matched base-editor controls | MEMIT for LTI/FiDAL; PMET for IFMET | Attribute gains to the proposed extension without conducting batch-scaling studies. |
| Historical/secondary diagnostics | FT-L, KN, NMKE | Useful targeted comparisons, weaker justification for a full cross-product by default. |
| Defer | CaKE on Sid, SNKE, MCircKE | New dataset preparation or verified implementation is still required. |
| Separate contextual controls | IKE, SCR | Measure the contextual alternative without confusing the information budget or the location of the update. |

For the first development screen, keep the distinction between **engineering eligibility**, **successful direct editing**, **portability by logical structure**, **preservation**, and **total cost**. Unsupported combinations are not zero-scoring experiments. A method that helps role chains but hurts inheritance is potentially informative for this study even if its average is mediocre. Avoid screening away the very differences the benchmark is designed to expose.

Protect a small set of representatives from each mechanism before selecting extra methods by dev performance. Tune only on dev. Choose the final configurations and inclusion criteria before examining test performance; this review supplies a rationale, not a test-informed selection policy.

The following controls offer especially high value without reinstating every method across every model:

1. **An edit-in-context condition by logical family.** If the original model cannot answer a valid question even with the edit supplied, the editor faces a reasoning limitation as well as a storage problem. This is a diagnostic reference, not an absolute upper bound: weight changes could conceivably improve behavior beyond it.
2. **MEMIT versus LTI and PMET versus IFMET on a planned subset.** Hold model, base hyperparameters and evaluation records fixed as far as feasible. Account for additional generation, optimization and layers changed.
3. **LoCo versus matched LoRA.** Match rank, modules and optimization budget, then separate the value of generated implications from the semantic-loss term. Current shipped defaults are not matched; actual run configurations may override them.
4. **ROME versus SADR.** Preserve a comparable edit budget and inspect both specificity and portability. Attention restraint could have different effects on different query types.
5. **A small held-out elicitation test for deletion claims.** Report behavioral deletion and possible recovery of old answers separately; do not describe abstention training as proven erasure.

## How to justify the suite in a paper

A defensible selection paragraph is:

> We select parameter editors to span distinct intervention mechanisms rather than rank methods solely by aggregate benchmark accuracy or citation count. FT-M and LoRA provide optimization baselines; ROME and AlphaEdit represent associative updating and constrained preservation; SADR tests attention stabilization; FiNE represents neuron-level intervention; and IFMET and LTI explicitly target transfer beyond edited-fact recall. We separately evaluate a LoCo-inspired logical-consistency adaptation and an adaptive locating configuration. Matched base-editor comparisons attribute extension gains, while contextual baselines are reported separately because they receive updated information at inference time. Selection and tuning use the development split, with test performance reported by knowledge structure and reasoning requirement.

Adjust that paragraph to the methods actually retained and run. If FiDAL or LoCo is dropped, remove its sentence rather than implying a comparison was performed.

The strongest contribution available here is not another aggregate claim that one editor “works.” It is a documented account of where mechanisms succeed or fail: explicit versus implicit subjects, forward versus inverse use, subrole versus concept inheritance, role composition, and quantified restrictions. The reviewed literature gives substantial reasons to investigate those distinctions; it does not already settle them.

## Search scope and limits

The search matched every catalog method to its primary publication, checked Semantic Scholar and OpenAlex paper identities and counts, examined original-paper mechanisms/limitations, and followed literature on localization, neurons, multi-hop/ripple effects, specificity, sequential damage, erasure and general critiques. Original papers and proceedings were preferred over summaries. The project implementation was inspected to check whether each publication describes the actual variant being compared.

This is a targeted literature review, not a formal systematic review or an exhaustive classification of every citing paper. Citation totals do not reveal how many citations endorse a claim. Newer papers naturally have less opportunity for independent challenge. The inaccessible SNKE full text and the absence of dedicated rebuttals for several recent methods limit the conclusions. No new experimental results are claimed, and no inference that a method is unsound follows solely from a low citation count.
