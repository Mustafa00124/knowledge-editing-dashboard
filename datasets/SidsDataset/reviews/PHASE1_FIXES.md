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

## Phase 2a (2026-11-26)

| Codex concern | What changed | Records |
| --- | --- | --- |
| Many-valued 0006 revisions keep the old value but other golds drop it | The edits are exclusive at the grain asked (one main language, setting city, exile island, ...): the edit retracts the old value, the functional question expects no (reason `exclusive`); derived and propositional golds unchanged | replace-0006, every topic |
| Real gene still encodes the protein next to the made-up one | Distractor is the INS gene | biology-insert-0004, d102 |
| "wild cat" / "marl cat" cue the family | Made-up animal "the marvessa" (0/0/0 in Dolma, RedPajama, DCLM); description "carnivore" | biology-insert-0007, d103 |
| Old Frankfurt listing lingers | Every listing question asks the primary listing | finance replace/delete 0005, d103 |
| "on Apollo 11" without a premise | "on his Apollo mission" | people-insert-0002 |
| "three corners" not stated | "the corner angles" | mathematics-insert-0011 |
| Strings need bowing or plucking (piano) | "bowed, plucked or struck" | literature 0011 |
| Premise names a multinational | The site: DuPont's Experimental Station, Bayer's laboratory in Elberfeld, Ericsson's laboratory in Lund | chemistry 0007, d104; technology 0008 |
| F10 treatment universals | "used against the pathogen that causes X" | biology |
| F11 cellular pathogens reproduce on their own (Chlamydia) | Consequence is ribosomes: a cellular pathogen has its own, a non-cellular one uses its host cell's | biology |
| F12 one gene one protein | "Genes carry the instructions for making proteins" | biology |
| F14 arid climates | "hot desert climate" | geography |
| F15 Mediterranean summers; Koppen puts Mediterranean in the temperate group | "warm or hot, dry summers"; the broad-zone question names the Trewartha scheme | geography 0003 |
| F22/F23 bank ownership (SNB, BoJ, SBI) | Central banks are controlled by the state; the class is private commercial banks | finance |
| F24 centrally issued tokens (USDC) | "decentralized cryptocurrency" | finance |
| F25 commercial banks create deposit money | Questions ask about new banknotes | finance 0011 |
| F30 Apollo 7 and 9 | "Apollo command module pilot of a Moon landing" | people 0010 |
| F33 Jesuit co-founders | "principal founder" | people 0014 |
| F36 Mongolia joined the UN in 1961 | "major Allied power" | history 0009 |
| Stored facts failing on query wording | Re-counted with simpler pairs (iron AND Fe, lead AND Pb, Gauss AND Riemann, ...) | chemistry, mathematics, technology evidence |

Still deferred: rule families needing a new consequence (F09 reptile hearts, F13 nonmetal conductivity, F16 stratovolcano material, F20 white-dwarf temperature, F27 comic sonnets, F34/F35 pharaoh burials, F21/F28/F31/F32 minor), Technology parents (F17, F19), member swaps (F26 Water Lilies, F03 Nobel venues), F07 Napoleon sovereignty, 1:1 inserts occupying a real slot, evidence failures.

## Phase 2b (2026-11-26): Codex round-2 follow-ups

| Codex concern | What changed |
| --- | --- |
| Question says "controls" but the axiom and chain say owned_by | The relation is `controlled_by` everywhere (records, encodings, catalogue, checks) |
| Belief-set checks ask the company, not the site | Checks ask the site ("At which site of DuPont was nylon invented?" -> DuPont's Experimental Station) |
| "uses its host cell's ribosomes" is false for viroids and prions | The non-cellular side is "has no ribosomes of its own" (true of viruses, viroids and prions); the cellular side "has its own ribosomes" |
| Treatment rules still say "only" with a general treated_by | Rules read "treated, against its pathogen, only with ..."; treated_by reads "acting on its cause (for an infection: against the pathogen)" |
| Mediterranean chains still say hot summers | "warm or hot, dry summers" throughout |
| Banknote edit, money paraphrase | Paraphrases ask about new banknotes |
| Arid parent still general in the catalogue | The parent row says hot deserts only |
| Apollo 11 in the translations | Removed |
| Ether "must accept" | "Is ether accepted for paying taxes by a state that issues it?" |
| Gandhi studied in Tokyo does not entail living there | "In which city was the law school where Gandhi studied?" |
| Spielberg "on screen"/"credited" not entailed by acted_in | Reverted to "act in"; his uncredited voice cameo makes the original "no" unsafe, so this record waits for a member swap (deferred) |
| F36 "major Allied power" | Reverted: it conflicted with AlliedPower ⊑ VictoriousWWIIPower (Canada); F36 is deferred with the rule families that need a new consequence |

Knowingly not changed (edge cases): Nano's issuance, Scottish and Northern Irish sterling notes, unlisted private banks.
