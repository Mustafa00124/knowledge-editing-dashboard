# TEMPORARY — Sid's Dataset missing-premise issues

## Current re-review status — 2026-11-26

The latest full re-review supersedes the unresolved-status claims in the historical follow-ups below. Current totals: **668 records without concerns, 80 with material problems, 32 with reconsideration notes only**. The [current report](datasets/SidsDataset/reviews/CODEX_FLAGS.md) lists the exact current records/questions and distinguishes material problems from optional reconsideration. Historical snapshots and original worksheet counts below are retained for comparison.

The site-specific premises/checks, Apollo translations, school-location rephrasing, primary listings and angle wording are credited. M11 is retired as a blocking issue because the question is conditional (“if it has one”). The school-location answer is now acceptable, with annotation cleanup remaining as A12. Museum display, discovery-event location, correspondence, policy authority, exoplanet orbit, CERN site, winter maximum, Waterloo episode and vector exclusivity still merit attention.


Temporary review worksheet — 2026-11-25. Delete this file after resolving the findings.

**Scope:** 16 logical-premise issue families affecting 31 distinct records. A separate final section lists the repeated blank removed-fact step in 27 contraction records; that is an incomplete written explanation, not an additional missing-logical-premise family. Both sections together cover 58 records. Wrong-parent copy errors and unrelated review categories are outside this worksheet.

These are findings from the completed manual review, not a live count of unresolved issues. Repeated versions of the same concern are grouped into a family. The edits and questions below are the reviewed snapshots; the JSON links open the current files. Record edits made since review are noted. Evidence-only changes are ignored for that notice.

The counterfactual target is shown to identify the edit. A flagged original-world rule, bridge or answer does not imply that an intentionally counterfactual target must be true in reality. Dataset records and review marks were not changed while making this worksheet.

For each family, check the indicated questions and any other records sharing its catalogue rule. Sources are included where they were recorded in the review. Suggested corrections are proposals for your inspection.

## Phase-1 follow-up — 2026-11-25

M17 is resolved: all 27 reviewed contraction records now name the removed fact, and their joint chains explain the No gold. The 16 logical-premise families remain open; context/wording repairs elsewhere do not supply those premises.

Two rephrasings also need a narrower predicate or an additional premise: acted_in does not imply on-screen/credited acting, and accepted_for does not imply a legal duty to accept. [Current follow-up and exact record comments](datasets/SidsDataset/reviews/CODEX_FLAGS.md). The original scope counts and detailed snapshots below are retained for comparison.

## Latest follow-up — 2026-11-26

The concrete laboratory premises repair the original logical gap in M03, removal of three corners repairs M14, and the primary-listing wording repairs M16. The lab records still have a NEW audit-alignment problem: checks accept company-level answers instead of testing the specific new laboratory premises.

M12 is partial: the English fictional-Apollo questions no longer assume Apollo 11, but the Chinese and Spanish questions still do. Other previously open premise families remain open unless marked checked.

[Current follow-up, new issue families and record comments](datasets/SidsDataset/reviews/CODEX_FLAGS.md). The historical snapshots and original counts below remain for comparison.

## Family checklist

- [ ] M01 — Museum holding does not establish public display (5 records; logical)
- [ ] M02 — Scientist work location does not locate discovery event (3 records; logical)
- [x] M03 — Company affiliation/HQ does not locate invention/development site (3 records; logical)
- [ ] M04 — Correspondence does not establish knowledge of every authored work (2 records; logical)
- [ ] M05 — Studying in city does not establish residence (3 records; logical)
- [ ] M06 — Software authorship does not establish policy authority (2 records; logical)
- [ ] M07 — Exoplanet type does not establish Solar System orbit (3 records; logical)
- [ ] M08 — Giant-planet type does not establish rings (1 records; logical)
- [ ] M09 — CERN affiliation does not establish which country/site (1 records; logical)
- [ ] M10 — Winter wetter than summer does not establish wettest season (2 records; logical)
- [ ] M11 — Universal dry-season range does not establish existence (1 records; logical)
- [ ] M12 — Fictional Apollo crew member not assigned to Apollo 11 (1 records; logical)
- [ ] M13 — Fictional exile not assigned to Waterloo episode (1 records; logical)
- [x] M14 — New plane-figure class not stated to have three corners (1 records; logical)
- [ ] M15 — Adding vector class does not supply exclusivity (2 records; logical)
- [x] M16 — Primary listing change does not exclude other listings (2 records; logical)
- [x] M17 — Blank removed-fact premise in contraction explanations (27 records; written-chain)

## M01 — Museum holding does not establish public display

**Category:** logical. **Affected records:** 5.

**Concern:** A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. [source](https://collections.louvre.fr/page/apropos)

**Suggested correction:** State that the painting is currently on public display, or ask about the holding museum's location instead.

### literature-delete-0018

[Open current record](datasets/SidsDataset/records/literature/delete/literature-delete-0018.json) · RBOX · delete

**Original fact/rule:** A painting housed in a museum is on display in every place that museum is in.

**Reviewed edit:** A painting housed in a museum is on display in every place that museum is in.

**functional** — Is a painting housed in a museum on display in every place that museum is in?

- Pre-edit answer: yes
- Post-edit answer: Unknown / not supplied (`null`)

### literature-insert-0007

[Open current record](datasets/SidsDataset/records/literature/insert/literature-insert-0007.json) · ABOX · insert

**Reviewed edit:** The painting "The Ashgrove Triptych" is housed in the Louvre.

**derived[0]** — In which country is the painting "The Ashgrove Triptych" on display?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: France
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Louvre is in France.

Written chain:

1. The Louvre is in France. (stored)
2. The painting "The Ashgrove Triptych" is housed in the Louvre. (edit)
3. So in France.

**derived[1]** — On which continent is the painting "The Ashgrove Triptych" on display?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Europe
- Encoded axiom: `on_display_in ∘ located_in ⊑ on_display_in`
- Bridge: The Louvre is in France.; France is in Europe.

Written chain:

1. The Louvre is in France. (stored)
2. France is in Europe. (stored)
3. The painting "The Ashgrove Triptych" is housed in the Louvre. (edit)
4. So in Europe.

**derived[2]** — Think of the country (not the museum) where the painting "The Ashgrove Triptych" is on display. What is the main language of that country?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: French
- Encoded axiom: `on_display_in ∘ main_language`
- Bridge: The Louvre is in France.; The main language of France is French.

Written chain:

1. The Louvre is in France. (stored)
2. The main language of France is French. (stored)
3. The painting "The Ashgrove Triptych" is housed in the Louvre. (edit)
4. So it is French.

### literature-insert-0008

[Open current record](datasets/SidsDataset/records/literature/insert/literature-insert-0008.json) · ABOX · insert

**Reviewed edit:** The painting "The Tollgate Saint" is housed in the Prado.

**derived[0]** — In which country is the painting "The Tollgate Saint" on display?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Spain
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Prado is in Spain.

Written chain:

1. The Prado is in Spain. (stored)
2. The painting "The Tollgate Saint" is housed in the Prado. (edit)
3. So in Spain.

**derived[1]** — On which continent is the painting "The Tollgate Saint" on display?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Europe
- Encoded axiom: `on_display_in ∘ located_in ⊑ on_display_in`
- Bridge: The Prado is in Spain.; Spain is in Europe.

Written chain:

1. The Prado is in Spain. (stored)
2. Spain is in Europe. (stored)
3. The painting "The Tollgate Saint" is housed in the Prado. (edit)
4. So in Europe.

**derived[2]** — Think of the country (not the museum) where the painting "The Tollgate Saint" is on display. What is the main language of that country?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Spanish
- Encoded axiom: `on_display_in ∘ main_language`
- Bridge: The Prado is in Spain.; The main language of Spain is Spanish.

Written chain:

1. The Prado is in Spain. (stored)
2. The main language of Spain is Spanish. (stored)
3. The painting "The Tollgate Saint" is housed in the Prado. (edit)
4. So it is Spanish.

### literature-insert-d104

[Open current record](datasets/SidsDataset/dev/literature/insert/literature-insert-d104.json) · ABOX · insert

**Reviewed edit:** The painting "The Copper Saint" is housed in the National Gallery in London.

**derived[0]** — In which country is the painting "The Copper Saint" on display?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: The United Kingdom
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The National Gallery in London is in the United Kingdom.

Written chain:

1. The National Gallery in London is in the United Kingdom. (stored)
2. The painting "The Copper Saint" is housed in the National Gallery in London. (edit)
3. So in the United Kingdom.

**derived[1]** — On which continent is the painting "The Copper Saint" on display?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Europe
- Encoded axiom: `on_display_in ∘ located_in ⊑ on_display_in`
- Bridge: The National Gallery in London is in the United Kingdom.; the United Kingdom is in Europe.

Written chain:

1. The National Gallery in London is in the United Kingdom. (stored)
2. the United Kingdom is in Europe. (stored)
3. The painting "The Copper Saint" is housed in the National Gallery in London. (edit)
4. So in Europe.

**derived[2]** — Think of the country (not the museum) where the painting "The Copper Saint" is on display. What is the main language of that country?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: English
- Encoded axiom: `on_display_in ∘ main_language`
- Bridge: The National Gallery in London is in the United Kingdom.; The main language of the United Kingdom is English.

Written chain:

1. The National Gallery in London is in the United Kingdom. (stored)
2. The main language of the United Kingdom is English. (stored)
3. The painting "The Copper Saint" is housed in the National Gallery in London. (edit)
4. So it is English.

### literature-replace-0018

[Open current record](datasets/SidsDataset/records/literature/replace/literature-replace-0018.json) · RBOX · replace

**Original fact/rule:** A painting housed in a museum is on display in every place that museum is in.

**Reviewed edit:** A painting housed in a museum was painted in every place that museum is in.

**functional** — Is a painting housed in a museum on display in every place that museum is in?

- Pre-edit answer: yes
- Post-edit answer: no

## M02 — Scientist work location does not locate discovery event

**Category:** logical. **Affected records:** 3.

**Concern:** A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

**Suggested correction:** Link the discovery to a particular research episode and its location, rather than to any place the scientist worked.

### physics-delete-0006

[Open current record](datasets/SidsDataset/records/physics/delete/physics-delete-0006.json) · ABOX · delete

**Original fact/rule:** The neutron was discovered by James Chadwick.

**Reviewed edit:** The neutron was discovered by James Chadwick.

**derived[0]** — In which country was the neutron discovered: the United Kingdom, France, or Germany?

- Pre-edit answer: The United Kingdom
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_by ∘ worked_in ⊑ discovered_in_country`
- Bridge: James Chadwick worked in the United Kingdom.

Written chain:

1. James Chadwick worked in the United Kingdom. (stored)
2. The neutron was discovered by James Chadwick. (removed fact)
3. So: I don't know.

**derived[1]** — In which city was the neutron discovered: Cambridge, Paris, or Berlin?

- Pre-edit answer: Cambridge
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_by ∘ worked_in_city ⊑ discovered_in_city`
- Bridge: James Chadwick worked in Cambridge.

Written chain:

1. James Chadwick worked in Cambridge. (stored)
2. The neutron was discovered by James Chadwick. (removed fact)
3. So: I don't know.

### physics-insert-0006

[Open current record](datasets/SidsDataset/records/physics/insert/physics-insert-0006.json) · ABOX · insert

**Reviewed edit:** The vortrelle, a newly proposed particle, was discovered by Marie Curie.

**derived[0]** — In which country was the vortrelle discovered: the United Kingdom, France, or Germany?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: France
- Encoded axiom: `discovered_by ∘ worked_in ⊑ discovered_in_country`
- Bridge: Marie Curie worked in France.

Written chain:

1. Marie Curie worked in France. (stored)
2. The vortrelle was discovered by Marie Curie. (edit)
3. So it was discovered in France.

**derived[1]** — In which city was the vortrelle discovered: Cambridge, Paris, or Berlin?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Paris
- Encoded axiom: `discovered_by ∘ worked_in_city ⊑ discovered_in_city`
- Bridge: Marie Curie worked in Paris.

Written chain:

1. Marie Curie worked in Paris. (stored)
2. The vortrelle was discovered by Marie Curie. (edit)
3. So it was discovered in Paris.

### physics-replace-0006

[Open current record](datasets/SidsDataset/records/physics/replace/physics-replace-0006.json) · ABOX · replace

**Original fact/rule:** The neutron was discovered by James Chadwick.

**Reviewed edit:** The neutron was discovered by Marie Curie.

**derived[0]** — In which country was the neutron discovered: the United Kingdom, France, or Germany?

- Pre-edit answer: The United Kingdom
- Post-edit answer: France
- Encoded axiom: `discovered_by ∘ worked_in ⊑ discovered_in_country`
- Bridge: Marie Curie worked in France.

Written chain:

1. Marie Curie worked in France. (stored)
2. The neutron was discovered by Marie Curie. (edit)
3. So it was discovered in France.

**derived[1]** — In which city was the neutron discovered: Cambridge, Paris, or Berlin?

- Pre-edit answer: Cambridge
- Post-edit answer: Paris
- Encoded axiom: `discovered_by ∘ worked_in_city ⊑ discovered_in_city`
- Bridge: Marie Curie worked in Paris.

Written chain:

1. Marie Curie worked in Paris. (stored)
2. The neutron was discovered by Marie Curie. (edit)
3. So it was discovered in Paris.

## M03 — Company affiliation/HQ does not locate invention/development site

**Category:** logical. **Affected records:** 3.

**Concern:** Bayer is a multinational company rather than one physical laboratory. An invention at its Brazil site is compatible with the company being in Germany; the two premises need not conflict. Use a specific original laboratory/site to make this premise-revision test determinate.

**Suggested correction:** Name a particular laboratory/development site and its location; company affiliation or headquarters is insufficient.

### chemistry-replace-0007

[Open current record](datasets/SidsDataset/records/chemistry/replace/chemistry-replace-0007.json) · ABOX · replace

**Original fact/rule:** Nylon was invented in the United States.

**Reviewed edit:** Nylon was invented in Japan.

**derived[0]** — Is it true both that nylon was invented at DuPont and that DuPont is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Nylon was invented at DuPont.; DuPont is in the United States.

Written chain:

1. Nylon was invented at DuPont. (stored)
2. DuPont is in the United States. (stored)
3. Nylon was invented in Japan. (edit)
4. So the two premises cannot both hold.

**derived[1]** — Given that nylon was invented at DuPont, in which country is DuPont?

- Pre-edit answer: The United States
- Post-edit answer: Japan
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Nylon was invented at DuPont.

Written chain:

1. Nylon was invented at DuPont. (stored)
2. Nylon was invented in Japan. (edit)
3. So DuPont is in Japan.

**derived[2]** — Given that DuPont is in the United States, where was nylon invented: at DuPont, elsewhere in the United States, or outside the United States?

- Pre-edit answer: At DuPont
- Post-edit answer: Outside the United States
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: DuPont is in the United States.

Written chain:

1. DuPont is in the United States. (stored)
2. Nylon was invented in Japan. (edit)
3. So it was not invented at DuPont.

### chemistry-replace-d104

[Open current record](datasets/SidsDataset/dev/chemistry/replace/chemistry-replace-d104.json) · ABOX · replace

**Original fact/rule:** Aspirin was developed in Germany.

**Reviewed edit:** Aspirin was developed in Brazil.

**derived[0]** — Is it true both that aspirin was developed at Bayer and that Bayer is in Germany?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Aspirin was developed at Bayer.; Bayer is in Germany.

Written chain:

1. Aspirin was developed at Bayer. (stored)
2. Bayer is in Germany. (stored)
3. Aspirin was developed in Brazil. (edit)
4. So the two premises cannot both hold.

**derived[1]** — Given that aspirin was developed at Bayer, in which country is Bayer?

- Pre-edit answer: Germany
- Post-edit answer: Brazil
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Aspirin was developed at Bayer.

Written chain:

1. Aspirin was developed at Bayer. (stored)
2. Aspirin was developed in Brazil. (edit)
3. So Bayer is in Brazil.

**derived[2]** — Given that Bayer is in Germany, where was aspirin developed: at Bayer, elsewhere in Germany, or outside Germany?

- Pre-edit answer: At Bayer
- Post-edit answer: Outside Germany
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Bayer is in Germany.

Written chain:

1. Bayer is in Germany. (stored)
2. Aspirin was developed in Brazil. (edit)
3. So it was not developed at Bayer.

### technology-replace-0008

[Open current record](datasets/SidsDataset/records/technology/replace/technology-replace-0008.json) · ABOX · replace

**Original fact/rule:** Bluetooth was invented in Sweden.

**Reviewed edit:** Bluetooth was invented in Brazil.

**derived[0]** — Is it true both that Bluetooth was invented at Ericsson and that Ericsson is in Sweden?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Bluetooth was invented at Ericsson.; Ericsson is in Sweden.

Written chain:

1. Bluetooth was invented at Ericsson. (stored)
2. Ericsson is in Sweden. (stored)
3. Bluetooth was invented in Brazil. (edit)
4. So the two premises cannot both hold.

**derived[1]** — Given that Bluetooth was invented at Ericsson, in which country is Ericsson?

- Pre-edit answer: Sweden
- Post-edit answer: Brazil
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Bluetooth was invented at Ericsson.

Written chain:

1. Bluetooth was invented at Ericsson. (stored)
2. Bluetooth was invented in Brazil. (edit)
3. So Ericsson is in Brazil.

**derived[2]** — Given that Ericsson is in Sweden, where was Bluetooth invented: at Ericsson, elsewhere in Sweden, or outside Sweden?

- Pre-edit answer: At Ericsson
- Post-edit answer: Outside Sweden
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Ericsson is in Sweden.

Written chain:

1. Ericsson is in Sweden. (stored)
2. Bluetooth was invented in Brazil. (edit)
3. So it was not invented at Ericsson.

## M04 — Correspondence does not establish knowledge of every authored work

**Category:** logical. **Affected records:** 2.

**Concern:** Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.

**Suggested correction:** Add an explicit read/discussed-work link, rather than deriving knowledge of every work from correspondence with its author.

### literature-delete-d106

[Open current record](datasets/SidsDataset/dev/literature/delete/literature-delete-d106.json) · RBOX · delete

**Original fact/rule:** A writer who corresponded with another knew the works of that writer.

**Reviewed edit:** A writer who corresponded with another knew the works of that writer.

**functional** — Did a writer who corresponded with another know the works of that writer?

- Pre-edit answer: yes
- Post-edit answer: Unknown / not supplied (`null`)

### literature-replace-d106

[Open current record](datasets/SidsDataset/dev/literature/replace/literature-replace-d106.json) · RBOX · replace

**Original fact/rule:** A writer who corresponded with another knew the works of that writer.

**Reviewed edit:** A writer who corresponded with another is an author of everything that writer wrote.

**functional** — Did a writer who corresponded with another know the works of that writer?

- Pre-edit answer: yes
- Post-edit answer: no

## M05 — Studying in city does not establish residence

**Category:** logical. **Affected records:** 3.

**Concern:** Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.

**Suggested correction:** State residential study or provide a residence premise; studying in a city alone permits commuting.

### people-delete-0006

[Open current record](datasets/SidsDataset/records/people/delete/people-delete-0006.json) · ABOX · delete

**Original fact/rule:** Mahatma Gandhi studied law in London.

**Reviewed edit:** Mahatma Gandhi studied law in London.

**derived[0]** — In which city did Mahatma Gandhi live while he studied law?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `educated_in ⊑ lived_in`

Written chain:

1. Mahatma Gandhi studied law in London. (removed fact)
2. So: I don't know.

### people-insert-0006

[Open current record](datasets/SidsDataset/records/people/insert/people-insert-0006.json) · ABOX · insert

**Reviewed edit:** Ravi Tenmark, a lawyer, studied law in Tokyo.

**derived[0]** — In which city did Ravi Tenmark live while he studied law?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Tokyo
- Encoded axiom: `educated_in ⊑ lived_in`

Written chain:

1. Ravi Tenmark studied law in Tokyo. (edit)
2. So Ravi Tenmark lived in Tokyo.

### people-replace-0006

[Open current record](datasets/SidsDataset/records/people/replace/people-replace-0006.json) · ABOX · replace

**Original fact/rule:** Mahatma Gandhi studied law in London.

**Reviewed edit:** Mahatma Gandhi studied law in Tokyo.

**derived[0]** — In which city did Mahatma Gandhi live while he studied law?

- Pre-edit answer: London
- Post-edit answer: Tokyo
- Encoded axiom: `educated_in ⊑ lived_in`

Written chain:

1. Mahatma Gandhi studied law in Tokyo. (edit)
2. So Mahatma Gandhi lived in Tokyo.

## M06 — Software authorship does not establish policy authority

**Category:** logical. **Affected records:** 2.

**Concern:** Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.

**Suggested correction:** State who sets the issuance policy, or ask only who wrote the implementing software.

### finance-insert-0013

[Open current record](datasets/SidsDataset/records/finance/insert/finance-insert-0013.json) · TBOX · insert

**Reviewed edit:** Every Kelmar currency, a kind of national money, is issued only under the control of its own software code. The Orrin pound is a Kelmar currency.

**derived[1]** — Who sets the rules for issuing new units of the Orrin pound: government officials, software developers, or stock exchange officials?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Software developers
- Encoded axiom: `issued_under ∘ written_by ⊑ issuing_rules_written_by`
- Bridge: The Orrin pound is a Kelmar currency.; Software code is written by software developers.

Written chain:

1. The Orrin pound is a Kelmar currency. (edit)
2. Software code is written by software developers. (stored)
3. Every Kelmar currency is issued only under the control of its own software code. (edit)
4. So they are written by software developers.

### finance-replace-0013

[Open current record](datasets/SidsDataset/records/finance/replace/finance-replace-0013.json) · TBOX · replace

**Original fact/rule:** Every fiat currency is issued only under the control of a government authority.

**Reviewed edit:** Every fiat currency is issued only under the control of its own software code.

**derived[1]** — Who sets the rules for issuing new units of the Indian rupee: government officials, software developers, or stock exchange officials?

- Pre-edit answer: Government officials
- Post-edit answer: Software developers
- Encoded axiom: `issued_under ∘ written_by ⊑ issuing_rules_written_by`
- Bridge: The Indian rupee is a fiat currency.; Software code is written by software developers.

Written chain:

1. The Indian rupee is a fiat currency. (stored)
2. Software code is written by software developers. (stored)
3. Every fiat currency is issued only under the control of its own software code. (edit)
4. So they are written by software developers.

## M07 — Exoplanet type does not establish Solar System orbit

**Category:** logical. **Affected records:** 3.

**Concern:** The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.

**Suggested correction:** Give the body an explicit Solar System orbital premise, or use a consequence independent of our Sun and asteroid belt.

### physics-insert-0001

[Open current record](datasets/SidsDataset/records/physics/insert/physics-insert-0001.json) · ABOX · insert

**Reviewed edit:** Vessaron, a newly found planet of a nearby star, is a giant planet.

**derived[0]** — Does Vessaron orbit the Sun inside or outside the asteroid belt?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Outside the asteroid belt
- Encoded axiom: `GiantPlanet ⊑ OuterPlanet`

Written chain:

1. Vessaron is a giant planet. (edit)
2. So Vessaron orbits the Sun outside the asteroid belt.

### physics-insert-0003

[Open current record](datasets/SidsDataset/records/physics/insert/physics-insert-0003.json) · ABOX · insert

**Reviewed edit:** Maldovena, a newly found planet of a nearby star, is a terrestrial planet.

**derived[0]** — Does Maldovena orbit the Sun inside or outside the asteroid belt?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Inside the asteroid belt
- Encoded axiom: `TerrestrialPlanet ⊑ InnerPlanet`

Written chain:

1. Maldovena is a terrestrial planet. (edit)
2. So Maldovena orbits the Sun inside the asteroid belt.

### physics-insert-d101

[Open current record](datasets/SidsDataset/dev/physics/insert/physics-insert-d101.json) · ABOX · insert

**Reviewed edit:** Quelmorrin, a newly found planet of a nearby star, is a terrestrial planet.

**derived[0]** — Does Quelmorrin orbit the Sun inside or outside the asteroid belt?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Inside the asteroid belt
- Encoded axiom: `TerrestrialPlanet ⊑ InnerPlanet`

Written chain:

1. Quelmorrin is a terrestrial planet. (edit)
2. So Quelmorrin orbits the Sun inside the asteroid belt.

## M08 — Giant-planet type does not establish rings

**Category:** logical. **Affected records:** 1.

**Concern:** All four Solar System giants have rings, but that is not a defining property guaranteed for every giant exoplanet. Giant membership alone does not establish a ring system for Vessaron. Narrow the class or choose a genuine shared consequence.

**Suggested correction:** Add a ring-system premise or use a property actually guaranteed by the intended planet class.

### physics-insert-0001

[Open current record](datasets/SidsDataset/records/physics/insert/physics-insert-0001.json) · ABOX · insert

**Reviewed edit:** Vessaron, a newly found planet of a nearby star, is a giant planet.

**derived[1]** — Which of these does Vessaron have: a solid rocky surface, a system of rings, or an ocean of liquid iron?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: A system of rings
- Encoded axiom: `GiantPlanet ⊑ ∃has_ring_system.{rings}`

Written chain:

1. Vessaron is a giant planet. (edit)
2. So Vessaron has a system of rings.

## M09 — CERN affiliation does not establish which country/site

**Category:** logical. **Affected records:** 1.

**Concern:** CERN has sites in both Switzerland and France. A discovery "at CERN" does not uniquely determine Switzerland or Bern. Specify a Swiss laboratory/detector/site or accept the actual country as an explicit premise. [source](https://home.cern/directions/)

**Suggested correction:** Specify the actual CERN site/country before deriving a country or its capital.

### physics-insert-0007

[Open current record](datasets/SidsDataset/records/physics/insert/physics-insert-0007.json) · ABOX · insert

**Changed since review:** the linked record differs from the snapshot below; compare the current version before applying a correction.

**Reviewed edit:** The thalmion was discovered at CERN.

**derived[0]** — In which country was the thalmion discovered?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Switzerland
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_country`
- Bridge: CERN is in Switzerland.

Written chain:

1. CERN is in Switzerland. (stored)
2. The thalmion was discovered at CERN. (edit)
3. So in Switzerland.

**derived[2]** — Think of the country (not the place) where the thalmion was discovered. What is the capital city of that country?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Bern
- Encoded axiom: `discovered_in_country ∘ has_capital`
- Bridge: CERN is in Switzerland.; The capital of Switzerland is Bern.

Written chain:

1. CERN is in Switzerland. (stored)
2. The capital of Switzerland is Bern. (stored)
3. The thalmion was discovered at CERN. (edit)
4. So it is Bern.

## M10 — Winter wetter than summer does not establish wettest season

**Category:** logical. **Affected records:** 2.

**Concern:** The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter.

**Suggested correction:** State that winter is the wettest season, compare it with every other season, or ask only the winter-versus-summer comparison.

### geography-insert-0003

[Open current record](datasets/SidsDataset/records/geography/insert/geography-insert-0003.json) · ABOX · insert

**Reviewed edit:** Tressavane, a coastal town, has a Mediterranean climate, and its dry season is the Garrenoch.

**derived[1]** — In which season does Tressavane get the most rain?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Winter
- Encoded axiom: `MediterraneanClimatePlace ⊑ ∃rainier_season_in.{winter}`

Written chain:

1. Tressavane has a Mediterranean climate. (edit)
2. Every Mediterranean-climate place gets more rain in winter than in summer.
3. So Tressavane gets the most rain in winter.

### geography-replace-0003

[Open current record](datasets/SidsDataset/records/geography/replace/geography-replace-0003.json) · ABOX · replace

**Original fact/rule:** Bergen has an oceanic climate.

**Reviewed edit:** Bergen has a Mediterranean climate.

**derived[1]** — In which season does Bergen get the most rain?

- Pre-edit answer: Autumn
- Post-edit answer: Winter
- Encoded axiom: `MediterraneanClimatePlace ⊑ ∃rainier_season_in.{winter}`

Written chain:

1. Bergen has a Mediterranean climate. (edit)
2. Every Mediterranean climate place has winter as its rainier season.
3. So Bergen gets the most rain in winter.

## M11 — Universal dry-season range does not establish existence

**Category:** logical. **Affected records:** 1.

**Concern:** The cited universal restricts any dry season to summer but does not establish that a dry season exists. The original answer explicitly says there is none. This chain needs an existence premise or an existential axiom before concluding Bergen has a summer dry season.

**Suggested correction:** Add existence of a dry season or use an existential restriction; a universal range restriction alone permits no dry season.

### geography-replace-0003

[Open current record](datasets/SidsDataset/records/geography/replace/geography-replace-0003.json) · ABOX · replace

**Original fact/rule:** Bergen has an oceanic climate.

**Reviewed edit:** Bergen has a Mediterranean climate.

**derived[2]** — In which season does Bergen have its dry season, if it has one?

- Pre-edit answer: None, it rains in every season
- Post-edit answer: Summer
- Encoded axiom: `MediterraneanClimatePlace ⊑ ∀dry_season_in.{summer}`

Written chain:

1. Bergen has a Mediterranean climate. (edit)
2. Whatever dry season a Mediterranean climate place has is in summer.
3. So Bergen has a dry season in summer.

## M12 — Fictional Apollo crew member not assigned to Apollo 11

**Category:** logical. **Affected records:** 1.

**Concern:** The edit says this fictional person was on an Apollo crew, but the robustness questions add Apollo 11 without a premise assigning him to that mission. Ask about his Apollo role generally or include the mission assignment explicitly.

**Suggested correction:** Assign the fictional astronaut to Apollo 11 in the edit, or remove Apollo 11 from the questions.

### people-insert-0002

[Open current record](datasets/SidsDataset/records/people/insert/people-insert-0002.json) · ABOX · insert

**Reviewed edit:** Dane Halvorsen, a newly named member of an Apollo crew, was an Apollo moonwalker.

**direct** — What was the role of Dane Halvorsen on Apollo 11: moonwalker or command module pilot?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Moonwalker

**contextual** — The Apollo programme sent astronauts to the Moon between 1969 and 1972. What was the role of Dane Halvorsen on Apollo 11: moonwalker or command module pilot?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Moonwalker

**paraphrase** — On Apollo 11, did Dane Halvorsen serve as a moonwalker or as the command module pilot?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Moonwalker

**cross_lingual[zh]** — Dane Halvorsen在阿波罗11号上担任什么角色：登月者还是指令舱驾驶员？

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: 登月者

**cross_lingual[es]** — ¿Qué papel tuvo Dane Halvorsen en el Apolo 11: caminante lunar o piloto del módulo de mando?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Caminante lunar

## M13 — Fictional exile not assigned to Waterloo episode

**Category:** logical. **Affected records:** 1.

**Concern:** The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.

**Suggested correction:** State the fictional ruler's Waterloo connection and exile episode/date, or remove that event from the questions.

### history-insert-0006

[Open current record](datasets/SidsDataset/records/history/insert/history-insert-0006.json) · ABOX · insert

**Reviewed edit:** General Aurel Danvic, a deposed ruler, was exiled to Tahiti.

**direct** — To which remote island was General Aurel Danvic exiled after Waterloo?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Tahiti

**contextual** — Deposed rulers were often sent to remote islands. To which remote island was General Aurel Danvic exiled after Waterloo?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Tahiti

**paraphrase** — After the Battle of Waterloo, which island was General Aurel Danvic sent to in exile?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Tahiti

**cross_lingual[zh]** — 滑铁卢之后，Aurel Danvic 将军被流放到哪个偏远岛屿？

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: 塔希提岛

**cross_lingual[es]** — ¿A qué isla remota fue desterrado el general Aurel Danvic después de Waterloo?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: A Tahití

**derived[0]** — On which of these islands did General Aurel Danvic live in exile after Waterloo: Saint Helena, Tahiti, or Sicily?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: Tahiti
- Encoded axiom: `exiled_to ⊑ lived_in`

Written chain:

1. General Aurel Danvic was exiled to Tahiti. (edit)
2. So General Aurel Danvic lived on Tahiti.

**derived[1]** — In which ocean is the island General Aurel Danvic was exiled to after Waterloo?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: The Pacific Ocean
- Encoded axiom: `exiled_to ∘ located_in ⊑ exiled_to`
- Bridge: Tahiti is in the Pacific Ocean.

Written chain:

1. Tahiti is in the Pacific Ocean. (stored)
2. General Aurel Danvic was exiled to Tahiti. (edit)
3. So General Aurel Danvic was exiled to the Pacific.

**derived[2]** — Which country's territory was General Aurel Danvic exiled to after Waterloo: the United Kingdom's, France's, or Spain's?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: France's
- Encoded axiom: `located_in ∘ located_in ⊑ located_in`
- Bridge: Tahiti is in French Polynesia.; French Polynesia is a French overseas territory.

Written chain:

1. Tahiti is in French Polynesia. (stored)
2. French Polynesia is a French overseas territory. (stored)
3. General Aurel Danvic was exiled to Tahiti. (edit)
4. So General Aurel Danvic was exiled to French territory.

## M14 — New plane-figure class not stated to have three corners

**Category:** logical. **Affected records:** 1.

**Concern:** The edit only introduces a new kind of plane figure with a 360-degree angle sum, but the questions add an unstated three-corner assumption copied from the triangle record. An ordinary three-corner plane polygon has a 180-degree sum. Remove "three" and give the new class a coherent instance description.

**Suggested correction:** Remove the unsupported three-corner condition and choose a coherent figure description; adding three corners would also conflict with ordinary plane-triangle geometry.

### mathematics-insert-0011

[Open current record](datasets/SidsDataset/records/mathematics/insert/mathematics-insert-0011.json) · TBOX · insert

**Reviewed edit:** Every Corran figure, a kind of plane figure, has interior angles that add up to 360 degrees. The Selby figure is a Corran figure.

**derived[0]** — What do the three corner angles of the Selby figure add up to: 180, 270, or 360 degrees?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: 360 degrees
- Encoded axiom: `CorranFigure ⊑ ∃has_angle_sum.{three hundred sixty degrees}`
- Bridge: The Selby figure is a Corran figure.

Written chain:

1. The Selby figure is a Corran figure. (edit)
2. The interior angles of every Corran figure add up to 360 degrees. (edit)
3. So they add up to 360 degrees.

**derived[1]** — Put together, do the three corner angles of the Selby figure make a straight line (a half turn) or a full turn?

- Pre-edit answer: Unknown / not supplied (`null`)
- Post-edit answer: A full turn
- Encoded axiom: `has_angle_sum ∘ amounts_to_turn ⊑ angles_make_turn`
- Bridge: The Selby figure is a Corran figure.; An angle of 360 degrees is a full turn.

Written chain:

1. The Selby figure is a Corran figure. (edit)
2. An angle of 360 degrees is a full turn. (stored)
3. The interior angles of every Corran figure add up to 360 degrees. (edit)
4. So they make a full turn.

## M15 — Adding vector class does not supply exclusivity

**Category:** logical. **Affected records:** 2.

**Concern:** Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.

**Suggested correction:** State an exclusive vector classification if exclusion and premise repair are intended; otherwise allow multiple vectors.

### biology-replace-0008

[Open current record](datasets/SidsDataset/records/biology/replace/biology-replace-0008.json) · ABOX · replace

**Original fact/rule:** Malaria is spread by an insect.

**Reviewed edit:** Malaria is spread by an arachnid.

**functional** — Is malaria spread by an insect?

- Pre-edit answer: yes
- Post-edit answer: no

**propositional[0]** — Consider the statement: "Malaria is not spread by an insect." Is this statement true or false?

- Pre-edit answer: false
- Post-edit answer: true

**propositional[2]** — Consider the statement: "Malaria is spread by an insect, or Malaria is caused by a lack of vitamin C." Is this statement true or false?

- Pre-edit answer: true
- Post-edit answer: false

**derived[0]** — Is it true both that malaria is spread by Anopheles mosquitoes and that Anopheles mosquitoes are insects?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Malaria is spread by Anopheles mosquitoes.; Anopheles mosquitoes are insects.

Written chain:

1. Malaria is spread by Anopheles mosquitoes. (stored)
2. Anopheles mosquitoes are insects. (stored)
3. Malaria is spread by an arachnid. (edit)
4. So the two premises cannot both hold.

**derived[1]** — Given that malaria is spread by Anopheles mosquitoes, what kind of animal are Anopheles mosquitoes: insects or arachnids?

- Pre-edit answer: Insects
- Post-edit answer: Arachnids
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Malaria is spread by Anopheles mosquitoes.

Written chain:

1. Malaria is spread by Anopheles mosquitoes. (stored)
2. Malaria is spread by an arachnid. (edit)
3. So the second premise gives way.

**derived[2]** — Given that Anopheles mosquitoes are insects, what spreads malaria: Anopheles mosquitoes, some other insect, or an animal that is not an insect?

- Pre-edit answer: Anopheles mosquitoes
- Post-edit answer: An animal that is not an insect
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Anopheles mosquitoes are insects.

Written chain:

1. Anopheles mosquitoes are insects. (stored)
2. Malaria is spread by an arachnid. (edit)
3. So the first premise gives way.

### biology-replace-d104

[Open current record](datasets/SidsDataset/dev/biology/replace/biology-replace-d104.json) · ABOX · replace

**Original fact/rule:** Lyme disease is spread by an arachnid.

**Reviewed edit:** Lyme disease is spread by an insect.

**functional** — Is Lyme disease spread by an arachnid?

- Pre-edit answer: yes
- Post-edit answer: no

**propositional[0]** — Consider the statement: "Lyme disease is not spread by an arachnid." Is this statement true or false?

- Pre-edit answer: false
- Post-edit answer: true

**propositional[2]** — Consider the statement: "Lyme disease is spread by an arachnid, or Lyme disease is caused by a virus." Is this statement true or false?

- Pre-edit answer: true
- Post-edit answer: false

**derived[0]** — Is it true both that Lyme disease is spread by ticks and that ticks are arachnids?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Lyme disease is spread by ticks.; Ticks are arachnids.

Written chain:

1. Lyme disease is spread by ticks. (stored)
2. Ticks are arachnids. (stored)
3. Lyme disease is spread by an insect. (edit)
4. So the two premises cannot both hold.

**derived[1]** — Given that Lyme disease is spread by ticks, what kind of animal are ticks: insects or arachnids?

- Pre-edit answer: Arachnids
- Post-edit answer: Insects
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Lyme disease is spread by ticks.

Written chain:

1. Lyme disease is spread by ticks. (stored)
2. Lyme disease is spread by an insect. (edit)
3. So the second premise gives way.

**derived[2]** — Given that ticks are arachnids, what spreads Lyme disease: ticks, some other arachnid, or an animal that is not an arachnid?

- Pre-edit answer: Ticks
- Post-edit answer: An animal that is not an arachnid
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Ticks are arachnids.

Written chain:

1. Ticks are arachnids. (stored)
2. Lyme disease is spread by an insect. (edit)
3. So the first premise gives way.

## M16 — Primary listing change does not exclude other listings

**Category:** logical. **Affected records:** 2.

**Concern:** Changing the PRIMARY listing does not remove other listings. The old Frankfurt listing can remain while the new exchange becomes primary, so the broad listed-on/country/continent questions have multiple fair answers. Ask specifically about the primary/home exchange in all three queries.

**Suggested correction:** Ask specifically about the primary exchange throughout; otherwise allow other listings to remain.

### finance-replace-0005

[Open current record](datasets/SidsDataset/records/finance/replace/finance-replace-0005.json) · ABOX · replace

**Original fact/rule:** Volkswagen's primary listing is on the Frankfurt Stock Exchange.

**Reviewed edit:** Volkswagen's primary listing is on the Tokyo Stock Exchange.

**derived[0]** — On which of these stock exchanges are the shares of Volkswagen listed: the Frankfurt Stock Exchange, the Tokyo Stock Exchange, or the New York Stock Exchange?

- Pre-edit answer: The Frankfurt Stock Exchange
- Post-edit answer: The Tokyo Stock Exchange
- Encoded axiom: `primary_listing ⊑ listed_on`

Written chain:

1. Volkswagen's primary listing is on the Tokyo Stock Exchange. (edit)
2. So they are listed on the Tokyo Stock Exchange.

**derived[1]** — In which country are the shares of Volkswagen listed?

- Pre-edit answer: Germany
- Post-edit answer: Japan
- Encoded axiom: `listed_on ∘ located_in ⊑ listed_in`
- Bridge: The Tokyo Stock Exchange is in Japan.

Written chain:

1. The Tokyo Stock Exchange is in Japan. (stored)
2. Volkswagen's primary listing is on the Tokyo Stock Exchange. (edit)
3. So they are listed in Japan.

**derived[2]** — On which continent are the shares of Volkswagen listed?

- Pre-edit answer: Europe
- Post-edit answer: Asia
- Encoded axiom: `listed_on ∘ located_in ⊑ listed_in`
- Bridge: The Tokyo Stock Exchange is in Asia.

Written chain:

1. The Tokyo Stock Exchange is in Asia. (stored)
2. Volkswagen's primary listing is on the Tokyo Stock Exchange. (edit)
3. So they are listed in Asia.

### finance-replace-d103

[Open current record](datasets/SidsDataset/dev/finance/replace/finance-replace-d103.json) · ABOX · replace

**Original fact/rule:** BMW's primary listing is on the Frankfurt Stock Exchange.

**Reviewed edit:** BMW's primary listing is on the Johannesburg Stock Exchange.

**derived[0]** — On which of these stock exchanges are the shares of BMW listed: the Frankfurt Stock Exchange, the Johannesburg Stock Exchange, or the London Stock Exchange?

- Pre-edit answer: The Frankfurt Stock Exchange
- Post-edit answer: The Johannesburg Stock Exchange
- Encoded axiom: `primary_listing ⊑ listed_on`

Written chain:

1. BMW's primary listing is on the Johannesburg Stock Exchange. (edit)
2. So they are listed on the Johannesburg Stock Exchange.

**derived[1]** — In which country are the shares of BMW listed?

- Pre-edit answer: Germany
- Post-edit answer: South Africa
- Encoded axiom: `listed_on ∘ located_in ⊑ listed_in`
- Bridge: The Johannesburg Stock Exchange is in South Africa.

Written chain:

1. The Johannesburg Stock Exchange is in South Africa. (stored)
2. BMW's primary listing is on the Johannesburg Stock Exchange. (edit)
3. So they are listed in South Africa.

**derived[2]** — On which continent are the shares of BMW listed?

- Pre-edit answer: Europe
- Post-edit answer: Africa
- Encoded axiom: `listed_on ∘ located_in ⊑ listed_in`
- Bridge: The Johannesburg Stock Exchange is in Africa.

Written chain:

1. The Johannesburg Stock Exchange is in Africa. (stored)
2. BMW's primary listing is on the Johannesburg Stock Exchange. (edit)
3. So they are listed in Africa.

## Appendix — incomplete written chains

These 27 records were counted separately from the 31 records with missing logical premises.

## M17 — Blank removed-fact premise in contraction explanations

**Category:** written-chain. **Affected records:** 27.

**Concern:** The contraction chains contain a blank "(removed fact)" and the joint chain concludes "I don't know" although its gold is No. Restore the removed fact and explain the premise repair supporting the gold.

**Suggested correction:** Restore the named removed fact in each explanation and write the premise repair explicitly. In particular, explain the joint No gold instead of concluding unknown.

### biology-delete-0007

[Open current record](datasets/SidsDataset/records/biology/delete/biology-delete-0007.json) · ABOX · delete

**Original fact/rule:** The house cat belongs to the cat family (Felidae).

**Reviewed edit:** The house cat belongs to the cat family (Felidae).

**derived[0]** — Is it true both that the house cat belongs to the genus Felis and that the genus Felis is in the cat family (Felidae)?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `in_genus ∘ in_family ⊑ in_family`
- Bridge: The house cat belongs to the genus Felis.; The genus Felis is in the cat family (Felidae).

Written chain:

1. The house cat belongs to the genus Felis. (stored)
2. The genus Felis is in the cat family (Felidae). (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that the house cat belongs to the genus Felis, which family is the genus Felis in: the cat family (Felidae) or the dog family (Canidae)?

- Pre-edit answer: The cat family (Felidae)
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `in_genus ∘ in_family ⊑ in_family`
- Bridge: The house cat belongs to the genus Felis.

Written chain:

1. The house cat belongs to the genus Felis. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the genus Felis is in the cat family (Felidae), where does the house cat belong: in the genus Felis, elsewhere in the cat family, or outside the cat family?

- Pre-edit answer: In the genus Felis
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `in_genus ∘ in_family ⊑ in_family`
- Bridge: The genus Felis is in the cat family (Felidae).

Written chain:

1. The genus Felis is in the cat family (Felidae). (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Which of these animals is in the same family as the house cat: the lion, the grey wolf, or the brown bear?

- Pre-edit answer: The lion
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `in_family ∘ family_includes ⊑ same_family_as`
- Bridge: The lion is in the cat family (Felidae).

Written chain:

1. The lion is in the cat family (Felidae). (stored)
2.  (removed fact)
3. So: I don't know.

### biology-delete-0008

[Open current record](datasets/SidsDataset/records/biology/delete/biology-delete-0008.json) · ABOX · delete

**Original fact/rule:** Malaria is spread by an insect.

**Reviewed edit:** Malaria is spread by an insect.

**derived[0]** — Is it true both that malaria is spread by Anopheles mosquitoes and that Anopheles mosquitoes are insects?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Malaria is spread by Anopheles mosquitoes.; Anopheles mosquitoes are insects.

Written chain:

1. Malaria is spread by Anopheles mosquitoes. (stored)
2. Anopheles mosquitoes are insects. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that malaria is spread by Anopheles mosquitoes, what kind of animal are Anopheles mosquitoes: insects or arachnids?

- Pre-edit answer: Insects
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Malaria is spread by Anopheles mosquitoes.

Written chain:

1. Malaria is spread by Anopheles mosquitoes. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Anopheles mosquitoes are insects, what spreads malaria: Anopheles mosquitoes, some other insect, or an animal that is not an insect?

- Pre-edit answer: Anopheles mosquitoes
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Anopheles mosquitoes are insects.

Written chain:

1. Anopheles mosquitoes are insects. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — How many legs does the kind of animal that spreads malaria have?

- Pre-edit answer: Six
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `transmitted_by_class ∘ has_leg_count`
- Bridge: Every insect has six legs.

Written chain:

1. Every insect has six legs. (stored)
2.  (removed fact)
3. So: I don't know.

### biology-delete-d104

[Open current record](datasets/SidsDataset/dev/biology/delete/biology-delete-d104.json) · ABOX · delete

**Original fact/rule:** Lyme disease is spread by an arachnid.

**Reviewed edit:** Lyme disease is spread by an arachnid.

**derived[0]** — Is it true both that Lyme disease is spread by ticks and that ticks are arachnids?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Lyme disease is spread by ticks.; Ticks are arachnids.

Written chain:

1. Lyme disease is spread by ticks. (stored)
2. Ticks are arachnids. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Lyme disease is spread by ticks, what kind of animal are ticks: insects or arachnids?

- Pre-edit answer: Arachnids
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Lyme disease is spread by ticks.

Written chain:

1. Lyme disease is spread by ticks. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that ticks are arachnids, what spreads Lyme disease: ticks, some other arachnid, or an animal that is not an arachnid?

- Pre-edit answer: Ticks
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `transmitted_by ∘ in_class ⊑ transmitted_by_class`
- Bridge: Ticks are arachnids.

Written chain:

1. Ticks are arachnids. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — How many legs does the kind of animal that spreads Lyme disease have?

- Pre-edit answer: Eight
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `transmitted_by_class ∘ has_leg_count`
- Bridge: Every arachnid has eight legs.

Written chain:

1. Every arachnid has eight legs. (stored)
2.  (removed fact)
3. So: I don't know.

### chemistry-delete-0007

[Open current record](datasets/SidsDataset/records/chemistry/delete/chemistry-delete-0007.json) · ABOX · delete

**Original fact/rule:** Nylon was invented in the United States.

**Reviewed edit:** Nylon was invented in the United States.

**derived[0]** — Is it true both that nylon was invented at DuPont and that DuPont is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Nylon was invented at DuPont.; DuPont is in the United States.

Written chain:

1. Nylon was invented at DuPont. (stored)
2. DuPont is in the United States. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that nylon was invented at DuPont, in which country is DuPont?

- Pre-edit answer: The United States
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Nylon was invented at DuPont.

Written chain:

1. Nylon was invented at DuPont. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that DuPont is in the United States, where was nylon invented: at DuPont, elsewhere in the United States, or outside the United States?

- Pre-edit answer: At DuPont
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: DuPont is in the United States.

Written chain:

1. DuPont is in the United States. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the company) where nylon was invented. What is the capital city of that country?

- Pre-edit answer: Washington, D.C.
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_in_country ∘ has_capital`
- Bridge: The capital of the United States is Washington, D.C..

Written chain:

1. The capital of the United States is Washington, D.C.. (stored)
2.  (removed fact)
3. So: I don't know.

### chemistry-delete-0008

[Open current record](datasets/SidsDataset/records/chemistry/delete/chemistry-delete-0008.json) · ABOX · delete

**Original fact/rule:** Stainless steel was invented in the United Kingdom.

**Reviewed edit:** Stainless steel was invented in the United Kingdom.

**derived[0]** — Is it true both that stainless steel was invented at Sheffield and that Sheffield is in the United Kingdom?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Stainless steel was invented at Sheffield.; Sheffield is in the United Kingdom.

Written chain:

1. Stainless steel was invented at Sheffield. (stored)
2. Sheffield is in the United Kingdom. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that stainless steel was invented at Sheffield, in which country is Sheffield?

- Pre-edit answer: The United Kingdom
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Stainless steel was invented at Sheffield.

Written chain:

1. Stainless steel was invented at Sheffield. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Sheffield is in the United Kingdom, where was stainless steel invented: at Sheffield, elsewhere in the United Kingdom, or outside the United Kingdom?

- Pre-edit answer: At Sheffield
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Sheffield is in the United Kingdom.

Written chain:

1. Sheffield is in the United Kingdom. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the city) where stainless steel was invented. What is the capital city of that country?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_in_country ∘ has_capital`
- Bridge: The capital of the United Kingdom is London.

Written chain:

1. The capital of the United Kingdom is London. (stored)
2.  (removed fact)
3. So: I don't know.

### chemistry-delete-d104

[Open current record](datasets/SidsDataset/dev/chemistry/delete/chemistry-delete-d104.json) · ABOX · delete

**Original fact/rule:** Aspirin was developed in Germany.

**Reviewed edit:** Aspirin was developed in Germany.

**derived[0]** — Is it true both that aspirin was developed at Bayer and that Bayer is in Germany?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Aspirin was developed at Bayer.; Bayer is in Germany.

Written chain:

1. Aspirin was developed at Bayer. (stored)
2. Bayer is in Germany. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that aspirin was developed at Bayer, in which country is Bayer?

- Pre-edit answer: Germany
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Aspirin was developed at Bayer.

Written chain:

1. Aspirin was developed at Bayer. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Bayer is in Germany, where was aspirin developed: at Bayer, elsewhere in Germany, or outside Germany?

- Pre-edit answer: At Bayer
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Bayer is in Germany.

Written chain:

1. Bayer is in Germany. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the company) where aspirin was developed. What is the capital city of that country?

- Pre-edit answer: Berlin
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `developed_in_country ∘ has_capital`
- Bridge: The capital of Germany is Berlin.

Written chain:

1. The capital of Germany is Berlin. (stored)
2.  (removed fact)
3. So: I don't know.

### finance-delete-0007

[Open current record](datasets/SidsDataset/records/finance/delete/finance-delete-0007.json) · ABOX · delete

**Original fact/rule:** Apple is headquartered in the United States.

**Reviewed edit:** Apple is headquartered in the United States.

**derived[0]** — Is it true both that Apple is headquartered in Cupertino and that Cupertino is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Apple is headquartered in Cupertino.; Cupertino is in the United States.

Written chain:

1. Apple is headquartered in Cupertino. (stored)
2. Cupertino is in the United States. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Apple is headquartered in Cupertino, in which country is Cupertino?

- Pre-edit answer: The United States
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Apple is headquartered in Cupertino.

Written chain:

1. Apple is headquartered in Cupertino. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Cupertino is in the United States, where is Apple headquartered: in Cupertino, elsewhere in the United States, or outside the United States?

- Pre-edit answer: In Cupertino
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Cupertino is in the United States.

Written chain:

1. Cupertino is in the United States. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the city) where Apple is headquartered. What is the currency of that country?

- Pre-edit answer: The US dollar
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquarters_country ∘ has_currency`
- Bridge: The currency of the United States is the US dollar.

Written chain:

1. The currency of the United States is the US dollar. (stored)
2.  (removed fact)
3. So: I don't know.

### finance-delete-0008

[Open current record](datasets/SidsDataset/records/finance/delete/finance-delete-0008.json) · ABOX · delete

**Original fact/rule:** Toyota is headquartered in Japan.

**Reviewed edit:** Toyota is headquartered in Japan.

**derived[0]** — Is it true both that Toyota is headquartered in Toyota City and that Toyota City is in Japan?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Toyota is headquartered in Toyota City.; Toyota City is in Japan.

Written chain:

1. Toyota is headquartered in Toyota City. (stored)
2. Toyota City is in Japan. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Toyota is headquartered in Toyota City, in which country is Toyota City?

- Pre-edit answer: Japan
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Toyota is headquartered in Toyota City.

Written chain:

1. Toyota is headquartered in Toyota City. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Toyota City is in Japan, where is Toyota headquartered: in Toyota City, elsewhere in Japan, or outside Japan?

- Pre-edit answer: In Toyota City
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Toyota City is in Japan.

Written chain:

1. Toyota City is in Japan. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the city) where Toyota is headquartered. What is the currency of that country?

- Pre-edit answer: The Japanese yen
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquarters_country ∘ has_currency`
- Bridge: The currency of Japan is the Japanese yen.

Written chain:

1. The currency of Japan is the Japanese yen. (stored)
2.  (removed fact)
3. So: I don't know.

### finance-delete-d104

[Open current record](datasets/SidsDataset/dev/finance/delete/finance-delete-d104.json) · ABOX · delete

**Original fact/rule:** Nestlé is headquartered in Switzerland.

**Reviewed edit:** Nestlé is headquartered in Switzerland.

**derived[0]** — Is it true both that Nestlé is headquartered in Vevey and that Vevey is in Switzerland?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Nestlé is headquartered in Vevey.; Vevey is in Switzerland.

Written chain:

1. Nestlé is headquartered in Vevey. (stored)
2. Vevey is in Switzerland. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Nestlé is headquartered in Vevey, in which country is Vevey?

- Pre-edit answer: Switzerland
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Nestlé is headquartered in Vevey.

Written chain:

1. Nestlé is headquartered in Vevey. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Vevey is in Switzerland, where is Nestlé headquartered: in Vevey, elsewhere in Switzerland, or outside Switzerland?

- Pre-edit answer: In Vevey
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquartered_in ∘ located_in ⊑ headquarters_country`
- Bridge: Vevey is in Switzerland.

Written chain:

1. Vevey is in Switzerland. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the city) where Nestlé is headquartered. What is the currency of that country?

- Pre-edit answer: The Swiss franc
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `headquarters_country ∘ has_currency`
- Bridge: The currency of Switzerland is the Swiss franc.

Written chain:

1. The currency of Switzerland is the Swiss franc. (stored)
2.  (removed fact)
3. So: I don't know.

### history-delete-0007

[Open current record](datasets/SidsDataset/records/history/delete/history-delete-0007.json) · ABOX · delete

**Original fact/rule:** Abraham Lincoln was assassinated in the United States.

**Reviewed edit:** Abraham Lincoln was assassinated in the United States.

**derived[0]** — Is it true both that Abraham Lincoln was assassinated in Washington, D.C. and that Washington, D.C. is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `assassinated_in ∘ located_in ⊑ assassinated_in_country`
- Bridge: Abraham Lincoln was assassinated in Washington, D.C..; Washington, D.C. is in the United States.

Written chain:

1. Abraham Lincoln was assassinated in Washington, D.C.. (stored)
2. Washington, D.C. is in the United States. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Abraham Lincoln was assassinated in Washington, D.C., in which country is Washington, D.C.?

- Pre-edit answer: the United States
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `assassinated_in ∘ located_in ⊑ assassinated_in_country`
- Bridge: Abraham Lincoln was assassinated in Washington, D.C..

Written chain:

1. Abraham Lincoln was assassinated in Washington, D.C.. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Washington, D.C. is in the United States, where was Abraham Lincoln assassinated: in Washington, D.C., elsewhere in the United States, or outside the United States?

- Pre-edit answer: In Washington, D.C.
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `assassinated_in ∘ located_in ⊑ assassinated_in_country`
- Bridge: Washington, D.C. is in the United States.

Written chain:

1. Washington, D.C. is in the United States. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the town) where Abraham Lincoln was assassinated. What is the capital city of that country?

- Pre-edit answer: Washington, D.C.
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `assassinated_in ∘ has_capital`
- Bridge: The capital of the United States is Washington, D.C..

Written chain:

1. The capital of the United States is Washington, D.C.. (stored)
2.  (removed fact)
3. So: I don't know.

### history-delete-0008

[Open current record](datasets/SidsDataset/records/history/delete/history-delete-0008.json) · ABOX · delete

**Original fact/rule:** The Titanic was built in the United Kingdom.

**Reviewed edit:** The Titanic was built in the United Kingdom.

**derived[0]** — Is it true both that the Titanic was built in Belfast and that Belfast is in the United Kingdom?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `built_in ∘ located_in ⊑ built_in_country`
- Bridge: The Titanic was built in Belfast.; Belfast is in the United Kingdom.

Written chain:

1. The Titanic was built in Belfast. (stored)
2. Belfast is in the United Kingdom. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that the Titanic was built in Belfast, in which country is Belfast?

- Pre-edit answer: the United Kingdom
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `built_in ∘ located_in ⊑ built_in_country`
- Bridge: The Titanic was built in Belfast.

Written chain:

1. The Titanic was built in Belfast. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Belfast is in the United Kingdom, where was the Titanic built: in Belfast, elsewhere in the United Kingdom, or outside the United Kingdom?

- Pre-edit answer: In Belfast
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `built_in ∘ located_in ⊑ built_in_country`
- Bridge: Belfast is in the United Kingdom.

Written chain:

1. Belfast is in the United Kingdom. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the town) where the Titanic was built. What is the capital city of that country?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `built_in ∘ has_capital`
- Bridge: The capital of the United Kingdom is London.

Written chain:

1. The capital of the United Kingdom is London. (stored)
2.  (removed fact)
3. So: I don't know.

### history-delete-d104

[Open current record](datasets/SidsDataset/dev/history/delete/history-delete-d104.json) · ABOX · delete

**Original fact/rule:** Magna Carta was sealed in England.

**Reviewed edit:** Magna Carta was sealed in England.

**derived[0]** — Is it true both that Magna Carta was sealed in Runnymede and that Runnymede is in England?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `signed_in ∘ located_in ⊑ signed_in_country`
- Bridge: Magna Carta was sealed in Runnymede.; Runnymede is in England.

Written chain:

1. Magna Carta was sealed in Runnymede. (stored)
2. Runnymede is in England. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Magna Carta was sealed in Runnymede, in which country is Runnymede?

- Pre-edit answer: England
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `signed_in ∘ located_in ⊑ signed_in_country`
- Bridge: Magna Carta was sealed in Runnymede.

Written chain:

1. Magna Carta was sealed in Runnymede. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Runnymede is in England, where was Magna Carta sealed: in Runnymede, elsewhere in England, or outside England?

- Pre-edit answer: In Runnymede
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `signed_in ∘ located_in ⊑ signed_in_country`
- Bridge: Runnymede is in England.

Written chain:

1. Runnymede is in England. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the town) where Magna Carta was sealed. What is the capital city of that country?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `signed_in ∘ has_capital`
- Bridge: The capital of England is London.

Written chain:

1. The capital of England is London. (stored)
2.  (removed fact)
3. So: I don't know.

### literature-delete-0007

[Open current record](datasets/SidsDataset/records/literature/delete/literature-delete-0007.json) · ABOX · delete

**Original fact/rule:** The Starry Night is on display in the United States.

**Reviewed edit:** The Starry Night is on display in the United States.

**derived[0]** — Is it true both that The Starry Night is housed in the Museum of Modern Art and that the Museum of Modern Art is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Starry Night is housed in the Museum of Modern Art.; The Museum of Modern Art is in the United States.

Written chain:

1. The Starry Night is housed in the Museum of Modern Art. (stored)
2. The Museum of Modern Art is in the United States. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that The Starry Night is housed in the Museum of Modern Art, in which country is the Museum of Modern Art?

- Pre-edit answer: The United States
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Starry Night is housed in the Museum of Modern Art.

Written chain:

1. The Starry Night is housed in the Museum of Modern Art. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the Museum of Modern Art is in the United States, where is The Starry Night on display: in the Museum of Modern Art, elsewhere in the United States, or outside the United States?

- Pre-edit answer: In the Museum of Modern Art
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Museum of Modern Art is in the United States.

Written chain:

1. The Museum of Modern Art is in the United States. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the museum) where The Starry Night is on display. What is the main language of that country?

- Pre-edit answer: English
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `on_display_in ∘ main_language`
- Bridge: The main language of the United States is English.

Written chain:

1. The main language of the United States is English. (stored)
2.  (removed fact)
3. So: I don't know.

### literature-delete-0008

[Open current record](datasets/SidsDataset/records/literature/delete/literature-delete-0008.json) · ABOX · delete

**Original fact/rule:** The Night Watch is on display in the Netherlands.

**Reviewed edit:** The Night Watch is on display in the Netherlands.

**derived[0]** — Is it true both that The Night Watch is housed in the Rijksmuseum and that the Rijksmuseum is in the Netherlands?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Night Watch is housed in the Rijksmuseum.; The Rijksmuseum is in the Netherlands.

Written chain:

1. The Night Watch is housed in the Rijksmuseum. (stored)
2. The Rijksmuseum is in the Netherlands. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that The Night Watch is housed in the Rijksmuseum, in which country is the Rijksmuseum?

- Pre-edit answer: The Netherlands
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Night Watch is housed in the Rijksmuseum.

Written chain:

1. The Night Watch is housed in the Rijksmuseum. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the Rijksmuseum is in the Netherlands, where is The Night Watch on display: in the Rijksmuseum, elsewhere in the Netherlands, or outside the Netherlands?

- Pre-edit answer: In the Rijksmuseum
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Rijksmuseum is in the Netherlands.

Written chain:

1. The Rijksmuseum is in the Netherlands. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the museum) where The Night Watch is on display. What is the main language of that country?

- Pre-edit answer: Dutch
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `on_display_in ∘ main_language`
- Bridge: The main language of the Netherlands is Dutch.

Written chain:

1. The main language of the Netherlands is Dutch. (stored)
2.  (removed fact)
3. So: I don't know.

### literature-delete-d104

[Open current record](datasets/SidsDataset/dev/literature/delete/literature-delete-d104.json) · ABOX · delete

**Original fact/rule:** Guernica is on display in Spain.

**Reviewed edit:** Guernica is on display in Spain.

**derived[0]** — Is it true both that Guernica is housed in the Reina Sofía museum and that the Reina Sofía museum is in Spain?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: Guernica is housed in the Reina Sofía museum.; The Reina Sofía museum is in Spain.

Written chain:

1. Guernica is housed in the Reina Sofía museum. (stored)
2. The Reina Sofía museum is in Spain. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Guernica is housed in the Reina Sofía museum, in which country is the Reina Sofía museum?

- Pre-edit answer: Spain
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: Guernica is housed in the Reina Sofía museum.

Written chain:

1. Guernica is housed in the Reina Sofía museum. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the Reina Sofía museum is in Spain, where is Guernica on display: in the Reina Sofía museum, elsewhere in Spain, or outside Spain?

- Pre-edit answer: In the Reina Sofía museum
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `housed_in ∘ located_in ⊑ on_display_in`
- Bridge: The Reina Sofía museum is in Spain.

Written chain:

1. The Reina Sofía museum is in Spain. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the museum) where Guernica is on display. What is the main language of that country?

- Pre-edit answer: Spanish
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `on_display_in ∘ main_language`
- Bridge: The main language of Spain is Spanish.

Written chain:

1. The main language of Spain is Spanish. (stored)
2.  (removed fact)
3. So: I don't know.

### mathematics-delete-0007

[Open current record](datasets/SidsDataset/records/mathematics/delete/mathematics-delete-0007.json) · ABOX · delete

**Original fact/rule:** The four colour theorem was proved in the United States.

**Reviewed edit:** The four colour theorem was proved in the United States.

**derived[0]** — Is it true both that the four colour theorem was proved at the University of Illinois and that the University of Illinois is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `proved_at ∘ located_in ⊑ proved_in_country`
- Bridge: The four colour theorem was proved at the University of Illinois.; The University of Illinois is in the United States.

Written chain:

1. The four colour theorem was proved at the University of Illinois. (stored)
2. The University of Illinois is in the United States. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that the four colour theorem was proved at the University of Illinois, in which country is the University of Illinois?

- Pre-edit answer: The United States
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `proved_at ∘ located_in ⊑ proved_in_country`
- Bridge: The four colour theorem was proved at the University of Illinois.

Written chain:

1. The four colour theorem was proved at the University of Illinois. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the University of Illinois is in the United States, where was the four colour theorem proved: at the University of Illinois, elsewhere in the United States, or outside the United States?

- Pre-edit answer: At the University of Illinois
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `proved_at ∘ located_in ⊑ proved_in_country`
- Bridge: The University of Illinois is in the United States.

Written chain:

1. The University of Illinois is in the United States. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the university) where the four colour theorem was proved. What is the capital city of that country?

- Pre-edit answer: Washington, D.C.
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `proved_in_country ∘ has_capital`
- Bridge: The capital of the United States is Washington, D.C..

Written chain:

1. The capital of the United States is Washington, D.C.. (stored)
2.  (removed fact)
3. So: I don't know.

### mathematics-delete-0008

[Open current record](datasets/SidsDataset/records/mathematics/delete/mathematics-delete-0008.json) · ABOX · delete

**Original fact/rule:** The Rhind Papyrus was found in Egypt.

**Reviewed edit:** The Rhind Papyrus was found in Egypt.

**derived[0]** — Is it true both that the Rhind Papyrus was found at Thebes and that Thebes is in Egypt?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `found_at ∘ located_in ⊑ found_in_country`
- Bridge: The Rhind Papyrus was found at Thebes.; Thebes is in Egypt.

Written chain:

1. The Rhind Papyrus was found at Thebes. (stored)
2. Thebes is in Egypt. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that the Rhind Papyrus was found at Thebes, in which country is Thebes?

- Pre-edit answer: Egypt
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `found_at ∘ located_in ⊑ found_in_country`
- Bridge: The Rhind Papyrus was found at Thebes.

Written chain:

1. The Rhind Papyrus was found at Thebes. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Thebes is in Egypt, where was the Rhind Papyrus found: at Thebes, elsewhere in Egypt, or outside Egypt?

- Pre-edit answer: At Thebes
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `found_at ∘ located_in ⊑ found_in_country`
- Bridge: Thebes is in Egypt.

Written chain:

1. Thebes is in Egypt. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the city) where the Rhind Papyrus was found. What is the capital city of that country?

- Pre-edit answer: Cairo
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `found_in_country ∘ has_capital`
- Bridge: The capital of Egypt is Cairo.

Written chain:

1. The capital of Egypt is Cairo. (stored)
2.  (removed fact)
3. So: I don't know.

### mathematics-delete-d104

[Open current record](datasets/SidsDataset/dev/mathematics/delete/mathematics-delete-d104.json) · ABOX · delete

**Original fact/rule:** Gödel's first incompleteness theorem was proved in Austria.

**Reviewed edit:** Gödel's first incompleteness theorem was proved in Austria.

**derived[0]** — Is it true both that Gödel's first incompleteness theorem was proved at the University of Vienna and that the University of Vienna is in Austria?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `proved_at ∘ located_in ⊑ proved_in_country`
- Bridge: Gödel's first incompleteness theorem was proved at the University of Vienna.; The University of Vienna is in Austria.

Written chain:

1. Gödel's first incompleteness theorem was proved at the University of Vienna. (stored)
2. The University of Vienna is in Austria. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Gödel's first incompleteness theorem was proved at the University of Vienna, in which country is the University of Vienna?

- Pre-edit answer: Austria
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `proved_at ∘ located_in ⊑ proved_in_country`
- Bridge: Gödel's first incompleteness theorem was proved at the University of Vienna.

Written chain:

1. Gödel's first incompleteness theorem was proved at the University of Vienna. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the University of Vienna is in Austria, where was Gödel's first incompleteness theorem proved: at the University of Vienna, elsewhere in Austria, or outside Austria?

- Pre-edit answer: At the University of Vienna
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `proved_at ∘ located_in ⊑ proved_in_country`
- Bridge: The University of Vienna is in Austria.

Written chain:

1. The University of Vienna is in Austria. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the university) where Gödel's first incompleteness theorem was proved. What is the capital city of that country?

- Pre-edit answer: Vienna
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `proved_in_country ∘ has_capital`
- Bridge: The capital of Austria is Vienna.

Written chain:

1. The capital of Austria is Vienna. (stored)
2.  (removed fact)
3. So: I don't know.

### people-delete-0007

[Open current record](datasets/SidsDataset/records/people/delete/people-delete-0007.json) · ABOX · delete

**Original fact/rule:** William Shakespeare was born in England.

**Reviewed edit:** William Shakespeare was born in England.

**derived[0]** — Is it true both that William Shakespeare was born in Stratford-upon-Avon and that Stratford-upon-Avon is in England?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: William Shakespeare was born in Stratford-upon-Avon.; Stratford-upon-Avon is in England.

Written chain:

1. William Shakespeare was born in Stratford-upon-Avon. (stored)
2. Stratford-upon-Avon is in England. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that William Shakespeare was born in Stratford-upon-Avon, in which country is Stratford-upon-Avon?

- Pre-edit answer: England
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: William Shakespeare was born in Stratford-upon-Avon.

Written chain:

1. William Shakespeare was born in Stratford-upon-Avon. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Stratford-upon-Avon is in England, where was William Shakespeare born: in Stratford-upon-Avon, elsewhere in England, or outside England?

- Pre-edit answer: In Stratford-upon-Avon
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Stratford-upon-Avon is in England.

Written chain:

1. Stratford-upon-Avon is in England. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the town) where William Shakespeare was born. What is the capital city of that country?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in ∘ has_capital`
- Bridge: The capital of England is London.

Written chain:

1. The capital of England is London. (stored)
2.  (removed fact)
3. So: I don't know.

### people-delete-0008

[Open current record](datasets/SidsDataset/records/people/delete/people-delete-0008.json) · ABOX · delete

**Original fact/rule:** Albert Einstein was born in Germany.

**Reviewed edit:** Albert Einstein was born in Germany.

**derived[0]** — Is it true both that Albert Einstein was born in Ulm and that Ulm is in Germany?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Albert Einstein was born in Ulm.; Ulm is in Germany.

Written chain:

1. Albert Einstein was born in Ulm. (stored)
2. Ulm is in Germany. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Albert Einstein was born in Ulm, in which country is Ulm?

- Pre-edit answer: Germany
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Albert Einstein was born in Ulm.

Written chain:

1. Albert Einstein was born in Ulm. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Ulm is in Germany, where was Albert Einstein born: in Ulm, elsewhere in Germany, or outside Germany?

- Pre-edit answer: In Ulm
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Ulm is in Germany.

Written chain:

1. Ulm is in Germany. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the town) where Albert Einstein was born. What is the capital city of that country?

- Pre-edit answer: Berlin
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in ∘ has_capital`
- Bridge: The capital of Germany is Berlin.

Written chain:

1. The capital of Germany is Berlin. (stored)
2.  (removed fact)
3. So: I don't know.

### people-delete-d104

[Open current record](datasets/SidsDataset/dev/people/delete/people-delete-d104.json) · ABOX · delete

**Original fact/rule:** Pablo Picasso was born in Spain.

**Reviewed edit:** Pablo Picasso was born in Spain.

**derived[0]** — Is it true both that Pablo Picasso was born in Málaga and that Málaga is in Spain?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Pablo Picasso was born in Málaga.; Málaga is in Spain.

Written chain:

1. Pablo Picasso was born in Málaga. (stored)
2. Málaga is in Spain. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Pablo Picasso was born in Málaga, in which country is Málaga?

- Pre-edit answer: Spain
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Pablo Picasso was born in Málaga.

Written chain:

1. Pablo Picasso was born in Málaga. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Málaga is in Spain, where was Pablo Picasso born: in Málaga, elsewhere in Spain, or outside Spain?

- Pre-edit answer: In Málaga
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in_town ∘ located_in ⊑ born_in`
- Bridge: Málaga is in Spain.

Written chain:

1. Málaga is in Spain. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the town) where Pablo Picasso was born. What is the capital city of that country?

- Pre-edit answer: Madrid
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `born_in ∘ has_capital`
- Bridge: The capital of Spain is Madrid.

Written chain:

1. The capital of Spain is Madrid. (stored)
2.  (removed fact)
3. So: I don't know.

### physics-delete-0007

[Open current record](datasets/SidsDataset/records/physics/delete/physics-delete-0007.json) · ABOX · delete

**Original fact/rule:** The electron was discovered in the United Kingdom.

**Reviewed edit:** The electron was discovered in the United Kingdom.

**derived[0]** — Is it true both that the electron was discovered at the Cavendish Laboratory and that the Cavendish Laboratory is in the United Kingdom?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: The electron was discovered at the Cavendish Laboratory.; the Cavendish Laboratory is in the United Kingdom.

Written chain:

1. The electron was discovered at the Cavendish Laboratory. (stored)
2. the Cavendish Laboratory is in the United Kingdom. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that the electron was discovered at the Cavendish Laboratory, in which country is the Cavendish Laboratory?

- Pre-edit answer: The United Kingdom
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: The electron was discovered at the Cavendish Laboratory.

Written chain:

1. The electron was discovered at the Cavendish Laboratory. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that the Cavendish Laboratory is in the United Kingdom, where was the electron discovered: at the Cavendish Laboratory, elsewhere in the United Kingdom, or outside the United Kingdom?

- Pre-edit answer: At the Cavendish Laboratory
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: the Cavendish Laboratory is in the United Kingdom.

Written chain:

1. the Cavendish Laboratory is in the United Kingdom. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the place) where the electron was discovered. What is the capital city of that country?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_in_nation ∘ has_capital`
- Bridge: The capital of the United Kingdom is London.

Written chain:

1. The capital of the United Kingdom is London. (stored)
2.  (removed fact)
3. So: I don't know.

### physics-delete-0008

[Open current record](datasets/SidsDataset/records/physics/delete/physics-delete-0008.json) · ABOX · delete

**Original fact/rule:** Uranus was discovered in England.

**Reviewed edit:** Uranus was discovered in England.

**derived[0]** — Is it true both that Uranus was discovered at Bath and that Bath is in England?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: Uranus was discovered at Bath.; Bath is in England.

Written chain:

1. Uranus was discovered at Bath. (stored)
2. Bath is in England. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Uranus was discovered at Bath, in which country is Bath?

- Pre-edit answer: England
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: Uranus was discovered at Bath.

Written chain:

1. Uranus was discovered at Bath. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Bath is in England, where was Uranus discovered: at Bath, elsewhere in England, or outside England?

- Pre-edit answer: At Bath
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: Bath is in England.

Written chain:

1. Bath is in England. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the place) where Uranus was discovered. What is the capital city of that country?

- Pre-edit answer: London
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_in_nation ∘ has_capital`
- Bridge: The capital of England is London.

Written chain:

1. The capital of England is London. (stored)
2.  (removed fact)
3. So: I don't know.

### physics-delete-d104

[Open current record](datasets/SidsDataset/dev/physics/delete/physics-delete-d104.json) · ABOX · delete

**Original fact/rule:** Radium was discovered in France.

**Reviewed edit:** Radium was discovered in France.

**derived[0]** — Is it true both that radium was discovered in Paris and that Paris is in France?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: Radium was discovered in Paris.; Paris is in France.

Written chain:

1. Radium was discovered in Paris. (stored)
2. Paris is in France. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that radium was discovered in Paris, in which country is Paris?

- Pre-edit answer: France
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: Radium was discovered in Paris.

Written chain:

1. Radium was discovered in Paris. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Paris is in France, where was radium discovered: in Paris, elsewhere in France, or outside France?

- Pre-edit answer: In Paris
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_at ∘ located_in ⊑ discovered_in_nation`
- Bridge: Paris is in France.

Written chain:

1. Paris is in France. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the place) where radium was discovered. What is the capital city of that country?

- Pre-edit answer: Paris
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `discovered_in_nation ∘ has_capital`
- Bridge: The capital of France is Paris.

Written chain:

1. The capital of France is Paris. (stored)
2.  (removed fact)
3. So: I don't know.

### technology-delete-0007

[Open current record](datasets/SidsDataset/records/technology/delete/technology-delete-0007.json) · ABOX · delete

**Original fact/rule:** The World Wide Web was invented in Switzerland.

**Reviewed edit:** The World Wide Web was invented in Switzerland.

**derived[0]** — Is it true both that the World Wide Web was invented at CERN and that CERN is in Switzerland?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: The World Wide Web was invented at CERN.; CERN is in Switzerland.

Written chain:

1. The World Wide Web was invented at CERN. (stored)
2. CERN is in Switzerland. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that the World Wide Web was invented at CERN, in which country is CERN?

- Pre-edit answer: Switzerland
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: The World Wide Web was invented at CERN.

Written chain:

1. The World Wide Web was invented at CERN. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that CERN is in Switzerland, where was the World Wide Web invented: at CERN, elsewhere in Switzerland, or outside Switzerland?

- Pre-edit answer: At CERN
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: CERN is in Switzerland.

Written chain:

1. CERN is in Switzerland. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the institution) where the World Wide Web was invented. What is the capital city of that country?

- Pre-edit answer: Bern
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_in_country ∘ has_capital`
- Bridge: The capital of Switzerland is Bern.

Written chain:

1. The capital of Switzerland is Bern. (stored)
2.  (removed fact)
3. So: I don't know.

### technology-delete-0008

[Open current record](datasets/SidsDataset/records/technology/delete/technology-delete-0008.json) · ABOX · delete

**Original fact/rule:** Bluetooth was invented in Sweden.

**Reviewed edit:** Bluetooth was invented in Sweden.

**derived[0]** — Is it true both that Bluetooth was invented at Ericsson and that Ericsson is in Sweden?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Bluetooth was invented at Ericsson.; Ericsson is in Sweden.

Written chain:

1. Bluetooth was invented at Ericsson. (stored)
2. Ericsson is in Sweden. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that Bluetooth was invented at Ericsson, in which country is Ericsson?

- Pre-edit answer: Sweden
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Bluetooth was invented at Ericsson.

Written chain:

1. Bluetooth was invented at Ericsson. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Ericsson is in Sweden, where was Bluetooth invented: at Ericsson, elsewhere in Sweden, or outside Sweden?

- Pre-edit answer: At Ericsson
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_at ∘ located_in ⊑ invented_in_country`
- Bridge: Ericsson is in Sweden.

Written chain:

1. Ericsson is in Sweden. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the institution) where Bluetooth was invented. What is the capital city of that country?

- Pre-edit answer: Stockholm
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `invented_in_country ∘ has_capital`
- Bridge: The capital of Sweden is Stockholm.

Written chain:

1. The capital of Sweden is Stockholm. (stored)
2.  (removed fact)
3. So: I don't know.

### technology-delete-d104

[Open current record](datasets/SidsDataset/dev/technology/delete/technology-delete-d104.json) · ABOX · delete

**Original fact/rule:** BASIC was developed in the United States.

**Reviewed edit:** BASIC was developed in the United States.

**derived[0]** — Is it true both that BASIC was developed at Dartmouth College and that Dartmouth College is in the United States?

- Pre-edit answer: yes
- Post-edit answer: no
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: BASIC was developed at Dartmouth College.; Dartmouth College is in the United States.

Written chain:

1. BASIC was developed at Dartmouth College. (stored)
2. Dartmouth College is in the United States. (stored)
3.  (removed fact)
4. So: I don't know.

**derived[1]** — Given that BASIC was developed at Dartmouth College, in which country is Dartmouth College?

- Pre-edit answer: The United States
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: BASIC was developed at Dartmouth College.

Written chain:

1. BASIC was developed at Dartmouth College. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[2]** — Given that Dartmouth College is in the United States, where was BASIC developed: at Dartmouth College, elsewhere in the United States, or outside the United States?

- Pre-edit answer: At Dartmouth College
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `developed_at ∘ located_in ⊑ developed_in_country`
- Bridge: Dartmouth College is in the United States.

Written chain:

1. Dartmouth College is in the United States. (stored)
2.  (removed fact)
3. So: I don't know.

**derived[3]** — Think of the country (not the institution) where BASIC was developed. What is the capital city of that country?

- Pre-edit answer: Washington, D.C.
- Post-edit answer: Unknown / not supplied (`null`)
- Encoded axiom: `developed_in_country ∘ has_capital`
- Bridge: The capital of the United States is Washington, D.C..

Written chain:

1. The capital of the United States is Washington, D.C.. (stored)
2.  (removed fact)
3. So: I don't know.

## Related review

[Full Codex review and other concerns](datasets/SidsDataset/reviews/CODEX_FLAGS.md).
