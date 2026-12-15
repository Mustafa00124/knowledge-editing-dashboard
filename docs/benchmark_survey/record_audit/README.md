# Record-level audit of knowledge-editing benchmarks

Snapshot of 2026-12-15. Every flagged question, per benchmark, with its fact, gold answer,
error code, explanation and verification status; plus a dataset-level confound report per
benchmark.

## Files
| Path | Contents |
|---|---|
| `summary.csv` | One row per benchmark: records audited, records with ≥1 invalidating issue (with 95% Wilson interval and a verification-adjusted estimate), share of questions invalid, top codes and patterns, high-severity confounds. |
| `overall.json` | Totals across benchmarks, verification rates, most common patterns. |
| `problems/<benchmark>.json` | `header` (release year, files, sample size and strata, scoring assumed for severity) and `records`: each flagged record with its edit (or a compact record excerpt) and its `issues`. |
| `confounds/<benchmark>.json` | Dataset-level biases computed over the full evaluation data, with numbers and the comparison each one makes unfair. |
| `AUDIT_CODEBOOK.md` | Error codes E1–E11, severity rules, multi-valued-relation rule, pattern tags. |
| `CONFOUND_RULES.md` | Confound checks C1–C9. |
| `scorer_checks.md` | Claims about released scoring code that were checked by reading the code. |

## Issue fields
`field`, `question`, `gold`, `code` (after verification; `original_code` if changed), `pattern`,
`severity` (`invalidating` = a correct model could be scored wrong, or a wrong model right,
under the benchmark's own scoring), `invalid_under_generation` (would it be invalidating under
free generation with exact/alias match), `first_pass_confidence`, `explanation`,
`alternative_answer`, `verification` (`confirmed`, `rejected`, `uncertain`, `unverified`,
`unverified_needs_lookup`), `verification_method`, `verification_evidence`.

Counting rule used in `summary.csv`: an issue counts if it was confirmed, or unverified with
first-pass confidence certain/likely. Rejected, uncertain and unchecked needs-lookup issues
are kept in the files but not counted.

## Method
- 43 benchmarks with released data; 1810 records (21020 questions); 50 records
  per benchmark for the most-used and SID-relevant ones, 30 for the rest; seeded stratified
  random samples.
- One LLM auditor per benchmark following the codebook (calibrated on two benchmarks with two
  independent auditors each: record-level kappa 0.70 and 1.00 after calibration).
- Verification: every `needs_lookup` factual flag checked on the web (346 flags: 240 confirmed,
  90 rejected, 16 uncertain; factual-error claims were rejected far more often than ambiguity
  claims); an independent second opinion on 214 sampled invalidating flags
  (85.5% still invalidating after review); a full re-audit
  of 75 records judged clean (1/75 had a missed invalidating issue).
- The estimated rate weights unverified invalidating flags by the second-opinion keep rate.

## Headline numbers
- Records with ≥1 invalidating issue: 1029/1810 (56.9%);
  verification-adjusted estimate 53.7%; median benchmark 56.7%.
- Most common patterns: `one_to_many_single_gold` (1440), `prompt_contains_target` (325), `garbled_question` (311), `name_implies_answer` (268), `granularity_mismatch` (212), `subject_name_contains_answer` (174), `wrong_background_fact` (165), `empty_gold` (160).
