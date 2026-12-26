# Sid 2 authoring guide

Each `revision/<topic>.json` and `expansion/<topic>.json` contains 20 records in slot order. Slots 01–10 are concepts and 11–20 are roles. The sequence in [build.py](build.py) fixes the intended inference in each slot. The same slot in both files identifies one pair.

## Record fields

| Field | Meaning |
|---|---|
| `slot`, `type`, `title` | Two-digit slot string, intended inference and short reviewer title |
| `fact`, `rule` | Alternative edit targets, each with its own direct and paraphrase prompts |
| `premises` | Shared background, including bridges from the interventions to the intermediate and the two conclusions |
| `before`, `after` | Intermediate conclusion before editing and after either intervention. Use null for expansion’s unknown baseline |
| `support` | Expansion only. Key `fact` contains the complementary rule. Key `rule` contains the complementary assertion |
| `dl` | Two distinct shared reasoning questions |
| `near`, `far` | Stable nearby and unrelated controls |
| `basis` | Source information for the underlying real-world claims |

The editable question arrays have these layouts.

```text
revision   [prompt, paraphrase, old, new, foil]
expansion  [prompt, paraphrase, null, new, foil, foil]
locality   [prompt, stable, foil, foil]
```

Use null in place of the paraphrase for each DL question. The builder assigns MCQ positions and creates the export. Never present raw author arrays to a model.

## Review each intervention independently

1. Check the original fact, rule and background independently. Prefer familiar stored knowledge. For revision, change only one assertion or one rule. Check the original answer, the fact replacement with the old rule, and the old fact with the rule replacement.
2. For expansion, use a related fictional entity, class or relation. Supply only the complementary premise for the selected edit. Remove the edit and confirm the DL answers no longer follow. State any necessary invented case facts in the relevant question. Reviewer notes are unavailable during evaluation.
3. Both interventions must produce the same intermediate conclusion and the same answer to each shared DL question. Check two different properties, without relying on the other question. A paraphrase, negation, direct answer copy or second name for the same outcome does not qualify. A missing premise cannot establish a negative answer.
4. Check scope, witnesses, inverse direction, uniqueness and alternative proofs. A universal restriction alone cannot supply an instance. For transitivity, establish both links. If a property normally works in both directions, make the queried direction explicit.
5. Read every question in isolation. Avoid pronouns without referents and answer clues. Give three plausible options with one defensible target. Keep the direct answer options and order unchanged in the paraphrase. Match DL targets and choices across operations wherever valid.
6. Verify that neither edit changes either locality answer. Reuse controls within a pair. Avoid reusing stems across pairs.
7. Rebuild, run tests and inspect the diagnostic report and rendered record. Preserve the distinction between a structural check, a semantic review and a model audit. See [Sid 1 common issues](../SidsDataset/COMMON_ISSUES.md) for additional examples.
