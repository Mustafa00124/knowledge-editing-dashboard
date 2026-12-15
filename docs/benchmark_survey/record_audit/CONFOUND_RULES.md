# Dataset-level confound check (step 4 of each benchmark audit)

Goal: find properties of the WHOLE dataset (not single records) that bias scores or make some
comparisons unfair: between editing methods, between models, between question types/subsets of
the benchmark, or between this benchmark and others.

Compute over the full evaluation split with `python3 -I` (read-only, scripts in your scratch
folder). Report numbers, not impressions. Check whichever apply:

C1  Relation / topic imbalance: share of the top relation and top-5 relations; question types
    that come almost entirely from a few relations (so a "type" effect may be a relation effect).
C2  Answer-prior skew: share of the most frequent gold answers (e.g. "English", "France",
    "United States"); a model that always guesses the majority answer, and what it would score.
C3  Target asymmetry: new targets that are systematically more/less frequent, shorter, or
    more popular than old targets (favours probability-based scoring and some methods).
C4  Popularity / recency skew: subjects concentrated on famous or on obscure entities; facts
    after typical model cut-offs; mixing pre- and post-cutoff facts without separating them.
C5  Duplicates and overlap: repeated edits/subjects/questions; the same subject in edit and
    locality sets; train/test or edit/eval overlap; leakage between splits.
C6  Unequal difficulty across compared groups: subsets, languages, hop counts or question types
    that differ in size, answer length, or answerability, so averaging them or comparing them is
    unfair (e.g. one language with 10x the items, 2-hop vs 4-hop mixed).
C7  Pre-edit answerability: questions whose original (pre-edit) facts are unlikely known by
    the evaluated models, so failure measures missing knowledge rather than editing.
C8  Scoring-format interaction: properties that interact with the metric (multi-token answers
    under first-token scoring, aliases that only some methods produce, exact match on long-form).
C9  Systematic record-level patterns from your audit that bias one group more than another
    (e.g. all Forgetfulness items in one subset are broken).

Write confounds/{SLUG}.json:
{"benchmark", "checks": [{"code": "C2", "finding": "one sentence", "evidence": {numbers},
  "affected_comparison": "which comparison becomes unfair and in which direction",
  "severity": "high|medium|low"}], "not_applicable": ["C7", ...]}
Only report findings with numeric evidence or a concrete record-level basis.
