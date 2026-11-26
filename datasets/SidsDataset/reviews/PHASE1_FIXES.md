# Phase 1 fixes after the Codex review (2026-11-25)

Rephrasing and text fixes only: no edit, member or class axiom changed. Please re-review the records below; the
items under "Deferred" are known and intentionally left for phase 2.

## Fixed

| Codex concern | What changed | Records |
| --- | --- | --- |
| Insert context names the new answer (BUILD_RULES section 9) | Neutral topic sentence that names neither the subject nor the answer | 61 insert records, every topic but Geography (list: `codex_fix_contexts.py`) |
| Blank "(removed fact)" in contraction chains | The removed statement is written in | 108 chain steps in delete records |
| Belief-set joint question: chain ends "I don't know" but gold is No | Chain ends "So the two premises cannot both hold: no." | 0007, 0008, d104 delete, every topic but Geography (Geography already explained it) |
| TBox inclusion contraction quotes the new parent's rule | The catalogue step quotes the removed parent's rule (History 0009 also gets the axiom "no defeated power was a UN founding member") | 0009, 0010, d105 delete, every topic but Geography and Finance 0010 (already right) |
| 1:1 insert: inverse choices omit the gold | The made-up item replaces the revision's real subject among the choices | Chemistry, Literature, Mathematics, Technology insert 0004 and d102 |
| Stale made-up names | Physics insert 0007/0008 (thalmion, Halvenne), Chemistry inserts 0003/0004/d102 Spanish names, Mathematics insert d101 Morvoln, Literature insert 0013 DellmarPainting, Biology inserts 0001/0005 Spanish prompts | as listed |
| People insert 0004 and d102 gold names the wrong person | Object and all robustness golds are the made-up spouse (Elsbeth Varn, Annis Feld) | people-insert-0004, d102 |
| People insert 0007/0008/d104 derived question duplicates direct | derived[0] reads "Where was X born?" (the born_in subproperty) | people-insert-0007, 0008, d104 |
| F01 Udupi called a state capital; locality overlapping the contraction | New locality questions | geography-replace-0010, biology-delete-0014, finance-delete-0002, finance-delete-d101, mathematics-replace-0002 |
| F02 Dimon CEO since 2005 | 2006 | finance-replace/delete-0004 |
| F04 Caligula's horse | "Which office did Caligula reportedly plan to give his horse?" | history-delete-d105 |
| F05 Spielberg's voice cameo | Questions ask an on-screen acting role or the credited cast | literature-replace-0019 |
| F06 skin in the skeletal system | "bone cells" (records and encodings) | biology d102 replace/delete/insert |
| F08 ether and taxes | "Is ether money that the state issuing it must accept for paying taxes?" | finance-replace/delete-0010 |
| F18 line endings | Questions ask the default convention ("By default, ...") | Technology 0001, 0003, 0012 (all operations) |
| Lowercase first letter after "¿" or at the start of a context | Capitalised | 45 records |

## Deferred to phase 2 (known, not missed)

- Class rules with well-known exceptions (F09-F16, F19-F36): need a narrower class or another consequence.
- Technology OS parents (F17) and console release parent (F19): parent classes to be redesigned.
- Impressionism member Water Lilies (F26): member swap to a pre-1900 Monet.
- F03 Nobel venues: laureates after 1926 (member change).
- F07 Napoleon "buried in the UK": the chain needs a sovereignty relation, not located_in.
- Many-valued 0006 replace records (functional question keeps the old value, other golds drop it): waiting for the user's decision.
- 1:1 inserts occupying a real slot (made-up item becomes the best-selling, the most famous, ...): needs a made-up object too.
- Evidence failures (well-known facts tagged derived): new members or rarer properties.
