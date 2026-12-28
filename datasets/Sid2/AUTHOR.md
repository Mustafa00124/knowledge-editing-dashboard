# Sid Reasoning Dataset authoring

Edit one of the ten topic files in each operation folder. A pair shares a topic and slot, with a related real revision and fictional expansion. The slot mapping in [build.py](build.py) assigns 01–05 to concepts and 06–10 to roles. A slot is not a guarantee that a scenario survived the redesign unchanged.

## Inputs

- Supply `slot`, `title`, `type`, `background` and `basis`. Background records bridges, assumptions and other fixed knowledge for review only. Basis may name a source or a topic to verify.
- Write one `reasoning` object with a prompt, five distinct choices and an original answer for revision or null for expansion. Paired operations share the same option set. The builder assigns one order across both operations and every intervention.
- Write `edits.p1`, optionally `edits.p2`, and `edits.rule`. Each has a direct prompt, a paraphrase, an original answer, an edit target, a list of foils and its own reasoning answer. Include three foils for revision and four for expansion. Each reasoning answer must be one of the shared choices. A revision must change the original reasoning answer.
- For expansion, include a self-contained `statement` in each intervention. The builder withholds that statement and supplies every other statement for the selected reasoning test. Check that the missing link cannot be recovered from the supplied text alone.
- Write `near` and `far` as arrays of prompt, stable answer and four foils. Keep both controls identical across the paired operations.
- Universal restrictions have a concept assertion, a role assertion and a concept axiom. Role chains and transitivity have two role assertions and a role axiom. The other patterns use one editable assertion and one axiom. Additional fixed background is outside this count.

## Open and MCQ authoring

The builder emits an `open` object next to each MCQ. Write each stem so it works without a list of options. Use `open_direct` or `open_paraphrase` on an edit, and `open_prompt` on reasoning when an option-dependent stem needs revision. The two formats should test the same link and consequence. All locality stems must stand alone. Keep expansion support separate from the edit.

Reasoning can supply `open_answers` mapping a choice to its short-answer equivalent and `accept` mapping a choice to a list of additional valid responses. Check the unedited answer and every intervention in both formats. Choose a precise question over an unbounded set of acceptable examples. A change of wording alone can retain the original proof. When a fact changes, check all dependent answers, explanations, expansion links, controls and evidence before updating the formal binding.

## Explaining and checking the inference

Supply a `chain` of exactly three plain-language sentences or short passages. State both premises where applicable, explain the rule and relevant background, then give the consequence. In revision, include each intervention’s `explanation` of what changes and why. In expansion, the completed world must be the same regardless of which link is supplied last. A contrasting fact can accompany an expansion support sentence if its subject is distinct and it cannot provide a second path.

Revision also needs `claim`, `why` and two distinct `probes`. Use short phrases or two clauses joined by AND to test the original consequence. Save the web samples for the exact searches produced by `evidence.searches` in `evidence.json`, with links for the sampled results. Read the results for direct assertions and change the scenario if the conclusion looks commonplace. Use `python datasets/Sid2/evidence.py --count` for missing corpus entries. The script counts both probes in Dolma 1.7 and repeats the higher-count query in RedPajama, taking the first in a tie. It calls the SID 1 shared counter and observes its cache, rate limits and stop signal. A changed prompt or answer requires a new search. A count of 100 or more in either corpus requires a documented review or a replacement. When a full Wikipedia article is available through the shared quote checker, store its URL, terms and match count under `articles` using the question and answer as the key. Check whole words after normalizing with `check_quotes.norm`. Write a review note for any matches. Keep unavailable pages separate from zero matches.

## Review

Check every edit in isolation. Confirm that changing one link selects the intended path, that a different path cannot still prove the old answer, and that no edited value needs another simultaneous change. Check the alternative source and its properties, entity identity, direction, witness existence and the scope of the edited rule. Keep each probe intelligible on its own and avoid directly copying the target into the reasoning answer. Review the actual ordered export after rebuilding. Use [Sid 1 common issues](../SidsDataset/COMMON_ISSUES.md) as an additional checklist.
