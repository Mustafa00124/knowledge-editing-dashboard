# RBox revision pilots

Drafts for joint review. No live records, variants or flags have changed. People and Geography already use the new format. History 0020 is included as an existing example.

Each link opens six edits with four open questions apiece. Ready means the draft has no identified blocker. Discuss means we need to decide on wording, scope or a premise. Rework means the current proposal has a concrete obstacle. These are provisional judgments, independent of dashboard colors.

| Topic | 0015 | 0016 | 0017 | 0018 | 0019 | 0020 |
|---|---|---|---|---|---|---|
| [History](history.md) | Ready | Discuss | Ready | Ready | Discuss | Ready |
| [Literature](literature.md) | Ready | Ready | Discuss | Ready | Rework | Discuss |
| [Biology](biology.md) | Discuss | Discuss | Discuss | Discuss | Discuss | Discuss |
| [Chemistry](chemistry.md) | Discuss | Rework | Discuss | Ready | Ready | Discuss |
| [Finance](finance.md) | Ready | Discuss | Discuss | Discuss | Ready | Ready |
| [Mathematics](mathematics.md) | Discuss | Ready | Ready | Discuss | Ready | Discuss |
| [Physics](physics.md) | Ready | Ready | Ready | Discuss | Discuss | Discuss |
| [Technology](technology.md) | Ready | Discuss | Ready | Discuss | Rework | Discuss |

## Instructions for each topic

Read the workspace guide and project instructions. Work in the project root. Inspect datasets/SidsDataset/records/<topic>/replace/<topic>-replace-0015.json through 0020 and matching owl/formal/<id>.json. Check the edit, background, discarded facts, retained premises, conflict tags, stored and unrelated questions. Compare People and Geography as examples. Follow the actual axiom direction. Flag a mismatch between prose and formalization. Preserve the edit unless a separate replacement proposal is necessary.

Write one Markdown file per topic here, named <topic>.md. For each of six IDs give the edit, a readiness decision (Ready, Discuss or Rework), the two reasoning paths and any assumption or risk with a suggested fix. Include a table with exactly four numbered rows and columns for standalone open question, original answer and revised answer. Include compact source links for specialized background facts checked online. Distinguish external facts from consequences of the hypothetical edit.

1. Apply the edited rule to a concrete case using prior knowledge.
2. Independently ask for a different endpoint requiring that inference and one additional stable fact.
3. Apply the same rule to a different concrete case.
4. Extend that case through another independent fact, preferably a different relation from question 2.

Each question must work alone given the edit. Hide intermediate answers. Avoid paraphrases, reversing the same lookup, copying stored questions, answer leakage, counting, multiple choice, binary prompts and shortcuts that bypass the rule. Check that every answer actually changes. Prefer natural, specific questions. Scope by time, category or place if necessary. For multiple results ask for all, comma separated, up to three. Require a complete unordered set. None means a demonstrably empty set within scope. Unknown means insufficient information. Do not infer negation from absence alone. Keep existing answers when the axiom adds facts without displacing them. Distinguish alternative possible revisions from cumulative answers. Allow alternative complete gold sets only if each differs from the original. If an unchanged interpretation survives, explicitly condition on a retained premise or flag the case. Definition conflicts alone are acceptable in revision.

If a clean quartet is impossible, still show four best attempts, mark affected rows and explain what blocks them. Never fabricate facts. Keep drafts concise. No experiments, commits, pushes or dataset changes.
