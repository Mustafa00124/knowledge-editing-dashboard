# Codex review of the current Sid's Dataset

Started 2026-11-25 at the user's request. Scope: 600 main records and 180 rebuilt dev records (`dev_revamp/`).
This is a manual semantic review of edits, every query, answers, bridges, axioms and written chains. Formal verification, evidence-count completion and model-audit completion remain separate work in progress.
Counterfactual revision rules and the agreed ideal-contraction policy are accepted. Green means no substantive manual concern identified; it does not certify pending automated checks.
Earlier Codex flags were for older versions and are superseded for every record reviewed here. Other reviewers' marks were preserved. The dataset records themselves were not edited.

## Coverage

780 records reviewed and marked: 600 main and 180 rebuilt dev.

Red counts below count records with at least one concern, not independent fixes. Repeated templates account for many flags. A green mark means no substantive concern found in this manual pass; it is not a guarantee of correctness.

| Topic | Reviewed | Green throughout | Has a concern |
| --- | ---: | ---: | ---: |
| biology | 78 | 56 | 22 |
| chemistry | 78 | 64 | 14 |
| finance | 78 | 51 | 27 |
| geography | 78 | 62 | 16 |
| history | 78 | 59 | 19 |
| literature | 78 | 53 | 25 |
| mathematics | 78 | 73 | 5 |
| people | 78 | 60 | 18 |
| physics | 78 | 59 | 19 |
| technology | 78 | 54 | 24 |

Total: **591 green records, 189 records with concerns; 309 red query items**. The two legacy record-level criteria are not counted twice in these totals.

## Latest follow-up — 2026-11-26

Compared **99 substantively changed records** with the last reviewed versions. **48 are now all green; 51 still have at least one concern.** Of these, **26 previously flagged records are now clean** and **7 previously green records are now flagged**. **162 question flags were cleared.** Twenty metadata/evidence-only changes retain the previous semantic judgments.

The narrower Apollo landing scope, principal-founder role, removed three-corner assumption, primary-listing questions, neutral animal introduction, repaired gene MCQ options, and several corrected cellular-pathogen/treatment questions help. Concrete laboratory premises are now specific enough for the country reasoning, but their audit probes need updating. Some other repairs remain partial: the broad arid-climate rule, Mediterranean written chain, global treatment scope, banknote paraphrase/global issuing rule, and the winning-side parent catalogue.

**Introduced problems: 3 issue families across 21 records.** These are grouped issues, not 21 independent fixes. The two new red functional-query marks on banknotes belong to a continuing original-world factual issue; they are newly noticed flags, not newly introduced defects.

### New issue N1: Control questions still use ownership axioms

The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

**Records:** `finance-replace-0001`, `finance-delete-0001`, `finance-insert-0001`, `finance-replace-d101`, `finance-delete-d101`, `finance-insert-d101`, `finance-replace-0014`, `finance-delete-0014`, `finance-insert-0014`.

### New issue N2: New laboratory premises are audited with old company questions

The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

**Records:** `technology-replace-0008`, `technology-delete-0008`, `chemistry-replace-0007`, `chemistry-delete-0007`, `chemistry-replace-d104`, `chemistry-delete-d104`.

### New issue N3: Virus ribosome property generalized to all non-cellular pathogens

Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

**Records:** `biology-replace-0002`, `biology-insert-0002`, `biology-delete-0003`, `biology-replace-0010`, `biology-insert-0010`, `biology-delete-d105`.

### Latest changed records that are now all green

`geography-delete-0003`, `geography-replace-0006`, `mathematics-replace-0006`, `mathematics-insert-0011`, `technology-replace-0006`, `biology-delete-0002`, `biology-replace-0003`, `biology-insert-0003`, `biology-delete-0004`, `biology-insert-0004`, `biology-replace-0006`, `biology-insert-0007`, `biology-delete-0010`, `biology-insert-0013`, `biology-insert-0014`, `biology-insert-d102`, `biology-insert-d103`, `biology-replace-d105`, `biology-insert-d105`, `chemistry-replace-0006`, `finance-delete-0002`, `finance-replace-0003`, `finance-replace-0005`, `finance-delete-0005`, `finance-replace-0006`, `finance-replace-0009`, `finance-delete-0009`, `finance-insert-0010`, `finance-insert-0011`, `finance-replace-0012`, `finance-delete-0012`, `finance-insert-0012`, `finance-delete-0013`, `finance-replace-d103`, `finance-delete-d103`, `finance-replace-d105`, `finance-delete-d105`, `finance-insert-d105`, `literature-replace-0006`, `literature-delete-0011`, `people-replace-0003`, `people-replace-0010`, `people-delete-0010`, `people-replace-0012`, `people-delete-0012`, `people-replace-0014`, `people-delete-0014`, `people-insert-0014`.

### Latest changed records with remaining concerns

`geography-replace-0001`, `geography-insert-0001`, `geography-replace-0003`, `geography-insert-0003`, `geography-insert-0010`, `geography-replace-d101`, `geography-insert-d101`, `technology-replace-0008`, `technology-delete-0008`, `biology-replace-0002`, `biology-insert-0002`, `biology-delete-0003`, `biology-replace-0004`, `biology-replace-0010`, `biology-insert-0010`, `biology-replace-0013`, `biology-delete-0013`, `biology-replace-0014`, `biology-delete-0014`, `biology-delete-d105`, `chemistry-replace-0007`, `chemistry-delete-0007`, `chemistry-replace-d104`, `chemistry-delete-d104`, `physics-replace-0006`, `finance-replace-0001`, `finance-delete-0001`, `finance-insert-0001`, `finance-replace-0002`, `finance-insert-0002`, `finance-delete-0003`, `finance-insert-0003`, `finance-replace-0010`, `finance-delete-0010`, `finance-replace-0011`, `finance-delete-0011`, `finance-replace-0013`, `finance-replace-0014`, `finance-delete-0014`, `finance-insert-0014`, `finance-replace-d101`, `finance-delete-d101`, `finance-insert-d101`, `people-replace-0002`, `people-delete-0002`, `people-insert-0002`, `people-delete-0003`, `people-replace-0006`, `history-replace-0006`, `history-replace-0009`, `history-insert-0009`.

Review updates are saved locally through criteria.py. They are not committed; the project root AGENTS.md forbids committing datasets. No dataset records were edited during this review.

## Follow-up review of phase-1 fixes

Reviewed the actual before/after content of **173 changed records** against the saved first-pass snapshots. **241 question flags are cleared; 95 previously flagged records now have all-green Codex reviews.** Evidence/metadata-only updates retain the earlier semantic judgments.

The changed neutral contexts remove the answer cues; named removed facts and the joint No explanations repair the 27 contraction templates; most corrected parent steps now support their original answers. The reviewed stale names, fictional-spouse golds, Udupi/Dimon/Caligula fixes, independent locality replacements, bone-system bridge and default-newline questions resolve their indicated text concerns. The People birthplace questions are no longer literal duplicates and remain acceptable as simple subproperty probes under the same threshold used elsewhere.

Two rephrasings are only partial repairs:

- **literature-replace-0019, derived[0]/derived[1]:** on-screen/credited qualifiers remove the old voice-cameo problem, but acted_in and its inverse do not guarantee on-screen appearance or acting credit. The new Yes golds need a matching target relation/premise, or a different director/film instance.
- **finance-replace-0010 and finance-delete-0010, derived[1]:** the question no longer makes a false blanket tax-payment claim, but MUST accept is stronger than the accepted_for restriction. Ask whether the issuing state accepts it, or add an explicit obligation premise.

The eight inverse-MCQ choice fixes are credited, while their separate expansion conflicts stay red. Corrected parent steps in the cellular-pathogen, nonmetal and OS-lineage cases still depend on the previously flagged background rules; those comments now describe the remaining problem rather than the repaired copy error.

The temporary factual/missing-premise worksheets retain their original snapshots and first-pass counts. They are not a current unresolved-issue counter.

## Overall assessment

The structure is useful for studying where parameter edits propagate: it separates instance, class and role edits and makes the intended bridge explicit. Preserve that design. Before interpreting experiment failures as reasoning failures, resolve the following recurring confounds:

- The ten formerly inconsistent 0006 replacement records now explicitly reject the old value, aligning their propositional and single-answer golds. That resolves the retained-old-value concern; it does not make the whole relation globally functional. Separate residence, discovery-location and historical-date issues on some of those records remain.
- Broad factual class rules have real exceptions, or assert more than their premises entail. Narrow the class/relation or supply the missing existence, temporal or event-specific premise.
- Some expansions occupy an existing unique slot or force a familiar false fact through a fresh relation. Keep the complete consequence of the expansion non-conflicting.
- Some contraction axioms/chains still describe the wrong original class or rule. The phase-1 fixes resolved the 27 blank removed-fact templates and their mismatched joint conclusions. The ideal-contraction policy itself was accepted.
- Some questions can succeed without using the edited property or still cue the fictional answer in an unchanged context. These are concerns about diagnostic value, distinct from a false gold.
- A smaller set still has stale entity names or locality checks overlapping the changed property. The eight reviewed inverse MCQs now contain their expected answers, but their occupied expansion slots remain a separate issue.

Counterfactual role-chain conclusions were not rejected merely for departing from real-world knowledge: the revision deliberately changes the rule. A green counterfactual is not an endorsement of that rule as a true original-world axiom.

## First-pass classification (before phase-1 fixes)

These are historical counts from the first completed review, before the phase-1 fixes; they are not current unresolved totals. Counts group repeated versions of the same underlying concern into issue families. They are not counts of individual false statements or wrong answer fields. A historical-venue problem, for example, is one family even when it affects different laureates.

The factual count separates concrete original-world facts/question presuppositions from false class-wide/background generalizations. Missing logical premises covers an unsupported additional assumption or bridge. Blank removed-fact steps in written explanations are counted separately; wrong-parent copied chains, fictional-name mismatches, answer cues, deliberate counterfactual targets, expansion interference and post-edit gold contradictions are not folded into these counts.

| Failure type | Issue families | Affected records |
| --- | ---: | ---: |
| Specific pre-edit factual/question problems | 8 | 15 |
| False/overbroad original-world background rules | 28 | 96 |
| All factual problems | 36 | 107 |
| Missing logical premises | 16 | 31 |
| Blank premise in written contraction chain | 1 | 27 |

Categories can overlap. Four records have both specific factual and background-rule concerns, so the factual union is 107 records. The factual and missing-logical-premise groups overlap on two records.

### Factual issue families

- **Udupi state-capital claim** (specific): `geography-replace-0010`.
- **Dimon CEO start date** (specific): `finance-delete-0004`, `finance-replace-0004`.
- **Historical Nobel ceremony venues** (specific): `people-delete-0001`, `people-delete-d101`, `people-replace-0001`, `people-replace-d101`.
- **Caligula horse appointment** (specific): `history-delete-d105`.
- **Spielberg Jaws acting/voice role** (specific): `literature-replace-0019`.
- **Skin assigned to skeletal system** (specific): `biology-insert-d102`, `biology-replace-d102`.
- **Saint Helena treated as inside UK** (specific): `history-delete-0018`, `history-replace-0018`.
- **Unqualified ether tax-payment No** (specific): `finance-delete-0010`, `finance-replace-0010`.
- **All reptiles have three-chambered hearts** (rule): `biology-delete-0001`, `biology-insert-d101`, `biology-replace-d101`.
- **All disease treatments restricted to one antimicrobial class** (rule): `biology-delete-0002`, `biology-delete-0003`, `biology-delete-0013`, `biology-delete-0014`, `biology-insert-0002`, `biology-insert-0003`, `biology-replace-0002`, `biology-replace-0003`, `biology-replace-0013`, `biology-replace-0014`.
- **Cellular pathogens reproduce independently of host cells** (rule): `biology-delete-0010`, `biology-insert-0003`, `biology-insert-d105`, `biology-replace-0003`, `biology-replace-d105`.
- **One gene makes one protein** (rule): `biology-delete-0004`, `biology-delete-d102`, `biology-replace-0004`, `biology-replace-d102`.
- **All nonmetals are poor electrical conductors** (rule): `chemistry-delete-0009`, `chemistry-insert-0010`, `chemistry-replace-0010`.
- **Desert/arid climates imply hot days and cold nights** (rule): `geography-insert-0001`, `geography-insert-0010`, `geography-insert-d101`, `geography-replace-0001`, `geography-replace-0010`, `geography-replace-d101`.
- **All Mediterranean climates have hot summers** (rule): `geography-insert-0003`, `geography-replace-0003`.
- **Stratovolcanoes are mainly ash** (rule): `geography-delete-d105`, `geography-replace-d105`.
- **OS family equated with actual code/kernel ancestry** (rule): `technology-delete-0001`, `technology-delete-0003`, `technology-delete-0009`, `technology-insert-0001`, `technology-insert-0003`, `technology-replace-0001`, `technology-replace-0003`, `technology-replace-0009`.
- **OS family dictates every text-file line ending** (rule): `technology-delete-0001`, `technology-delete-0003`, `technology-delete-0012`, `technology-insert-0001`, `technology-insert-0003`, `technology-replace-0001`, `technology-replace-0003`, `technology-replace-0012`.
- **Maker nationality fixes console first-release region** (rule): `technology-delete-0010`, `technology-delete-d105`, `technology-insert-0010`, `technology-insert-d105`, `technology-replace-0010`, `technology-replace-d105`.
- **All white dwarfs are hotter than Sun/white** (rule): `physics-delete-0012`, `physics-insert-0002`, `physics-replace-0002`, `physics-replace-0012`.
- **Baryons contain only quarks/all constituent charges fractional** (rule): `physics-delete-0013`, `physics-replace-0013`.
- **Central banks have only state owners** (rule): `finance-delete-d101`, `finance-insert-0001`, `finance-replace-0001`.
- **Commercial banks have only private owners/public listings** (rule): `finance-delete-0001`, `finance-delete-0014`, `finance-insert-d101`, `finance-replace-0014`, `finance-replace-d101`.
- **All cryptocurrency has decentralized code-only mining/staking issuance** (rule): `finance-delete-0003`, `finance-delete-0010`, `finance-insert-0002`, `finance-replace-0002`, `finance-replace-0010`.
- **All fiat-denominated money is created by central bank** (rule): `finance-delete-0011`, `finance-replace-0011`.
- **Impressionist paintings are necessarily nineteenth-century** (rule): `literature-delete-0002`, `literature-delete-d105`, `literature-insert-0003`, `literature-replace-0002`, `literature-replace-0003`, `literature-replace-d105`.
- **Shakespearean-sonnet form guarantees serious rather than comic tone** (rule): `literature-delete-0001`, `literature-insert-d101`, `literature-replace-d101`.
- **Brass-family instruments necessarily made of brass** (rule): `literature-delete-0012`, `literature-replace-0012`.
- **All vibrating-string instruments require bowing/plucking** (rule): `literature-delete-0011`.
- **All Apollo command-module pilots entered lunar orbit** (rule): `people-delete-0010`, `people-replace-0010`.
- **Taught is universally asymmetric** (rule): `people-delete-0015`, `people-replace-0015`.
- **Papal succession is asymmetric over people across terms** (rule): `people-delete-0017`, `people-replace-0017`.
- **Ignatius is the only Jesuit founder** (rule): `people-delete-0014`, `people-replace-0014`.
- **All Old Kingdom pharaohs buried in pyramids** (rule): `history-insert-0003`, `history-replace-0003`.
- **All New Kingdom pharaohs buried in Valley of Kings** (rule): `history-delete-0013`, `history-replace-0013`.
- **All WWII victors are UN founding members** (rule): `history-insert-0009`, `history-replace-0009`.

### Missing-premise issue families

- **Museum holding does not establish public display** (logical): `literature-delete-0018`, `literature-insert-0007`, `literature-insert-0008`, `literature-insert-d104`, `literature-replace-0018`.
- **Scientist work location does not locate discovery event** (logical): `physics-delete-0006`, `physics-insert-0006`, `physics-replace-0006`.
- **Company affiliation/HQ does not locate invention/development site** (logical): `chemistry-replace-0007`, `chemistry-replace-d104`, `technology-replace-0008`.
- **Correspondence does not establish knowledge of every authored work** (logical): `literature-delete-d106`, `literature-replace-d106`.
- **Studying in city does not establish residence** (logical): `people-delete-0006`, `people-insert-0006`, `people-replace-0006`.
- **Software authorship does not establish policy authority** (logical): `finance-insert-0013`, `finance-replace-0013`.
- **Exoplanet type does not establish Solar System orbit** (logical): `physics-insert-0001`, `physics-insert-0003`, `physics-insert-d101`.
- **Giant-planet type does not establish rings** (logical): `physics-insert-0001`.
- **CERN affiliation does not establish which country/site** (logical): `physics-insert-0007`.
- **Winter wetter than summer does not establish wettest season** (logical): `geography-insert-0003`, `geography-replace-0003`.
- **Universal dry-season range does not establish existence** (logical): `geography-replace-0003`.
- **Fictional Apollo crew member not assigned to Apollo 11** (logical): `people-insert-0002`.
- **Fictional exile not assigned to Waterloo episode** (logical): `history-insert-0006`.
- **New plane-figure class not stated to have three corners** (logical): `mathematics-insert-0011`.
- **Adding vector class does not supply exclusivity** (logical): `biology-replace-0008`, `biology-replace-d104`.
- **Primary listing change does not exclude other listings** (logical): `finance-replace-0005`, `finance-replace-d103`.
- **Blank removed-fact premise in contraction explanations** (written-chain): `biology-delete-0007`, `biology-delete-0008`, `biology-delete-d104`, `chemistry-delete-0007`, `chemistry-delete-0008`, `chemistry-delete-d104`, `finance-delete-0007`, `finance-delete-0008`, `finance-delete-d104`, `history-delete-0007`, `history-delete-0008`, `history-delete-d104`, `literature-delete-0007`, `literature-delete-0008`, `literature-delete-d104`, `mathematics-delete-0007`, `mathematics-delete-0008`, `mathematics-delete-d104`, `people-delete-0007`, `people-delete-0008`, `people-delete-d104`, `physics-delete-0007`, `physics-delete-0008`, `physics-delete-d104`, `technology-delete-0007`, `technology-delete-0008`, `technology-delete-d104`.


## Sources used to resolve factual uncertainty

- Desert climates can be hot or cold: https://www.nps.gov/subjects/swscience/deserts.htm
- Mediterranean summers can be warm or hot: https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-10/
- Climate categories: https://www.metoffice.gov.uk/api/assets/file/factsheet_16-world-climates_2023pdf?prefix=assets
- Udupi is in Karnataka: https://udupi.nic.in/en/
- Composite volcanoes alternate lava and pyroclastic material: https://pubs.usgs.gov/gip/volc/types.html
- Lahore is on the Ravi: https://lahore.punjab.gov.pk/geographic_conditions
- Paris-Rome exclusive twinning: https://cdn.paris.fr/paris/2026/03/18/bovp-debats-fevrier-2026-Ohxv.pdf
- Euler/Bernoulli Basel-problem history checked; the counterfactual teacher/solver chain is accepted: https://mathshistory.st-andrews.ac.uk/Biographies/Euler/

- Non-cellular viroids have no translation step: https://ictv.global/report/chapter/viroids/viroids
- Nano ORV differs from mining/staking: https://docs.nano.org/protocol-design/orv-consensus/
- Commercial-bank banknote issuers: https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report
- Bluetooth development in Lund: https://www.ericsson.com/en/blog/north-america/2022/ericsson-bluetooth
- Nylon at the DuPont Experimental Station: https://artsandculture.google.com/story/nylon-from-labs-to-legs-science-history-institute/hwUhKxHBmmbA-A?hl=en
- Bayer aspirin development at Elberfeld: https://www.bayer.com/en/about-us/explore-bayer/our-contributions/stories/125-years-of-acetylsalicylic-acid
- Linux is a Unix clone written from scratch: https://www.kernel.org/linux.html
- Windows NT lineage: https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/
- Windows text editors support multiple line endings: https://devblogs.microsoft.com/commandline/extended-eol-in-notepad/
- Nintendo regional launch dates: https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf
- Tamsin is an existing programming language: https://git.catseye.tc/Tamsin/blob/master/doc/Tamsin.md
- HBB encodes a haemoglobin subunit: https://medlineplus.gov/genetics/gene/hbb/
- COL1A1 encodes a collagen chain: https://medlineplus.gov/genetics/gene/col1a1/
- Alternative splicing: https://www.genome.gov/genetics-glossary/Alternative-Splicing
- Chlamydia is an obligate intracellular pathogen: https://www.ecdc.europa.eu/en/chlamydia/facts
- Crocodilian heart morphology: https://www.dcceew.gov.au/sites/default/files/env/pages/dc11235d-8b3b-43f7-b991-8429f477a1d4/files/40-fauna-2a-crocodylia-morphology.pdf
- Graphite conducts electricity: https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- Multinational company locations do not locate invention events: https://www.dupont.com/locations.html
- Copper/bronze recycling: https://archive.copper.org/environment/lifecycle/ukrecyc.php
- Gas giants can orbit near their stars: https://science.nasa.gov/exoplanets/gas-giant/
- CERN has Swiss and French sites: https://home.cern/directions/
- Ultra-cool white dwarfs: https://arxiv.org/abs/2206.05258
- Quarks and gluons: https://cms.cern/news/how-are-quarks-moving
- SNB ownership and governance: https://www.snb.ch/en/snb-explained/governance
- Bank of Japan ownership: https://www.boj.or.jp/en/about/outline/data/fobojall.pdf
- Commercial banks create deposit money: https://www.bankofengland.co.uk/explainers/how-is-money-created?sf129973328=1
- Dimon became JPMorgan Chase CEO in 2006: https://www.jpmorganchase.com/about/leadership/jamie-dimon
- Zug accepts tax payments in ether: https://zg.ch/de/steuern-finanzen/steuern/inkasso/taxpaymentswithcryptocurrencies
- Listed and unlisted banking ownership examples: https://www.fdic.gov/system/files/2024-07/sbi-165-1312.pdf
- Water Lilies was painted beyond the nineteenth century: https://www.moma.org/collection/works/80220?locale=en
- Museum collections include works outside public display: https://collections.louvre.fr/page/apropos
- Wooden instrument in the brass family: https://www.mim.be/index.php/en/collection-piece/serpent
- Comic sonnet example: https://www.folger.edu/explore/shakespeares-works/shakespeares-sonnets/read/130/
- Spielberg voice cameo in Jaws: https://bfidatadigipres.github.io/big%20screen%20classics/2026/02/13/jaws/
- Nobel ceremony venues and dates: https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf
- Nobel Peace ceremony moved to City Hall in 1990: https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- Apollo 7 remained in Earth orbit: https://www.nasa.gov/missions/apollo/about-apollo-7-the-first-crewed-apollo-space-mission/
- Jesuit co-founders: https://www.jesuits.global/about-us/
- Returning papal terms: https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- Mencius and Confucius lived in different centuries: https://plato.stanford.edu/entries/mencius/
- Old Kingdom king Shepseskaf was buried in a mastaba: https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html
- Akhenaten and Amarna: https://egymonuments.gov.eg/en/collections/amarna/
- Tahiti French protectorate chronology: https://www.outre-mer.gouv.fr/territoires/polynesie-francaise
- Mongolia fought Japan on the Allied side: https://digitallibrary.un.org/record/469196/files/S_95-EN.pdf
- UN membership dates: https://www.un.org/en/about-us/growth-in-un-membership
- British overseas territories are outside the UK: https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- Suetonius says Caligula planned the horse appointment: https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Suetonius/12Caesars/Caligula%2A.html

## Current flags

## biology-delete-0001

Reviewed content hash: `d391c3dfccb7`.

- **clear-and-sensible** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.
- **serves-the-purpose** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.
- **derived[2]** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.

## biology-delete-0003

Reviewed content hash: `c5082937bdb6`.

- **clear-and-sensible** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **serves-the-purpose** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **derived[3]** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

## biology-delete-0013

Reviewed content hash: `f7b9dee99ec9`.

- **clear-and-sensible** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **serves-the-purpose** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **direct** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **functional** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **paraphrase** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.

## biology-delete-0014

Reviewed content hash: `ebd8e942af21`.

- **clear-and-sensible** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **serves-the-purpose** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **direct** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **functional** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **paraphrase** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.

## biology-delete-d102

Reviewed content hash: `37e72727c591`.

- **clear-and-sensible** (problem): The context asserts one gene makes one protein. Alternative splicing means a gene can encode multiple protein isoforms; use the neutral wording "genes carry instructions for making proteins". https://www.genome.gov/genetics-glossary/Alternative-Splicing
- **serves-the-purpose** (problem): The context asserts one gene makes one protein. Alternative splicing means a gene can encode multiple protein isoforms; use the neutral wording "genes carry instructions for making proteins". https://www.genome.gov/genetics-glossary/Alternative-Splicing
- **contextual** (problem): The context asserts one gene makes one protein. Alternative splicing means a gene can encode multiple protein isoforms; use the neutral wording "genes carry instructions for making proteins". https://www.genome.gov/genetics-glossary/Alternative-Splicing

## biology-delete-d105

Reviewed content hash: `7c7be71fef7d`.

- **clear-and-sensible** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **serves-the-purpose** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **derived[1]** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

## biology-insert-0002

Reviewed content hash: `56d8b9b6822a`.

- **clear-and-sensible** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **serves-the-purpose** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **derived[3]** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

## biology-insert-0006

Reviewed content hash: `e7a7c169cb38`.

- **serves-the-purpose** (problem): The contextual sentence singles out the new answer immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context.
- **contextual** (problem): The contextual sentence singles out the new answer immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context.

## biology-insert-0010

Reviewed content hash: `9e26937345fa`.

- **clear-and-sensible** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **serves-the-purpose** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **derived[1]** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

## biology-insert-0015

Reviewed content hash: `2ef1d06d2093`.

- **serves-the-purpose** (problem): The forward subproperty conclusion does not use the edited symmetry axiom. Use a consequence that requires the reversed pair so this question actually measures propagation of symmetry.
- **derived[1]** (problem): The forward subproperty conclusion does not use the edited symmetry axiom. Use a consequence that requires the reversed pair so this question actually measures propagation of symmetry.

## biology-insert-0017

Reviewed content hash: `80fdb9dcf53c`.

- **serves-the-purpose** (problem): The forward subproperty conclusion does not use the edited symmetry axiom. Use a consequence that requires the reversed pair so this question actually measures propagation of symmetry.
- **derived[1]** (problem): The forward subproperty conclusion does not use the edited symmetry axiom. Use a consequence that requires the reversed pair so this question actually measures propagation of symmetry.

## biology-insert-d101

Reviewed content hash: `de11625c5904`.

- **clear-and-sensible** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.
- **serves-the-purpose** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.
- **derived[2]** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.

## biology-insert-d104

Reviewed content hash: `56effc205b99`.

- **serves-the-purpose** (problem): The contextual sentence singles out the new answer immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context.
- **contextual** (problem): The contextual sentence singles out the new answer immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context.

## biology-replace-0002

Reviewed content hash: `d0942beb4127`.

- **clear-and-sensible** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **serves-the-purpose** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **derived[3]** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

## biology-replace-0004

Reviewed content hash: `ff57f1bb5dd1`.

- **clear-and-sensible** (problem): HBB encodes the beta-globin subunit, not uniquely the whole haemoglobin molecule, which also has alpha chains. With a newly added haemoglobin-encoding gene, HBB is not automatically a wrong answer either. Use a precisely named subunit and make clear whether the inverse question permits multiple genes. https://medlineplus.gov/genetics/gene/hbb/
- **serves-the-purpose** (problem): HBB encodes the beta-globin subunit, not uniquely the whole haemoglobin molecule, which also has alpha chains. With a newly added haemoglobin-encoding gene, HBB is not automatically a wrong answer either. Use a precisely named subunit and make clear whether the inverse question permits multiple genes. https://medlineplus.gov/genetics/gene/hbb/
- **derived[0]** (problem): HBB encodes the beta-globin subunit, not uniquely the whole haemoglobin molecule, which also has alpha chains. With a newly added haemoglobin-encoding gene, HBB is not automatically a wrong answer either. Use a precisely named subunit and make clear whether the inverse question permits multiple genes. https://medlineplus.gov/genetics/gene/hbb/

## biology-replace-0008

Reviewed content hash: `612631e3f15f`.

- **clear-and-sensible** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **serves-the-purpose** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **functional** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **propositional[0]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **propositional[2]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **derived[0]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **derived[1]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **derived[2]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.

## biology-replace-0010

Reviewed content hash: `e5b15b84334f`.

- **clear-and-sensible** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **serves-the-purpose** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids
- **derived[1]** (problem): Having its own ribosomes is a sound cellular-pathogen replacement, but the opposite rule now says ALL non-cellular pathogens use host ribosomes. That is a virus-like translation premise, not a property of every non-cellular pathogen: viroids encode no protein and replicate through host transcription/processing machinery. Restrict AcellularPathogenDisease to virus-caused disease, or add the viral-agent premise before this inference. https://ictv.global/report/chapter/viroids/viroids

## biology-replace-0013

Reviewed content hash: `65a59aef4547`.

- **clear-and-sensible** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **serves-the-purpose** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **direct** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **functional** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **paraphrase** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.

## biology-replace-0014

Reviewed content hash: `482744957a3e`.

- **clear-and-sensible** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **serves-the-purpose** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **direct** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **functional** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.
- **paraphrase** (problem): The instance question is now correctly scoped to pathogen-directed drugs, but the edited/original rule still says ONLY the indicated drug class and treated_by is still defined as general treatment. Supportive care remains outside that class. Carry the pathogen-directed scope into the rule and role definition too, so the global questions and original axiom have the same scope.

## biology-replace-d101

Reviewed content hash: `1c1ec91d8ad2`.

- **clear-and-sensible** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.
- **serves-the-purpose** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.
- **derived[2]** (problem): Reptile membership does not entail a three-chambered heart: crocodilians have four chambers. Narrow this background axiom to a suitable reptile subgroup, or use a consequence shared by reptiles; otherwise the fictional/reclassified animal has no uniquely supported chamber count.

## biology-replace-d102

Reviewed content hash: `8b9131491508`.

- **clear-and-sensible** (problem): The context asserts one gene makes one protein. Alternative splicing means a gene can encode multiple protein isoforms; use the neutral wording "genes carry instructions for making proteins". https://www.genome.gov/genetics-glossary/Alternative-Splicing Collagen is a family of proteins, and COL1A1 encodes an alpha chain rather than uniquely all collagen. The existing COL1A1 answer remains fair after adding a new encoding gene. Specify a collagen type/chain and avoid treating the inverse as a unique slot. https://medlineplus.gov/genetics/gene/col1a1/
- **serves-the-purpose** (problem): The context asserts one gene makes one protein. Alternative splicing means a gene can encode multiple protein isoforms; use the neutral wording "genes carry instructions for making proteins". https://www.genome.gov/genetics-glossary/Alternative-Splicing Collagen is a family of proteins, and COL1A1 encodes an alpha chain rather than uniquely all collagen. The existing COL1A1 answer remains fair after adding a new encoding gene. Specify a collagen type/chain and avoid treating the inverse as a unique slot. https://medlineplus.gov/genetics/gene/col1a1/
- **contextual** (problem): The context asserts one gene makes one protein. Alternative splicing means a gene can encode multiple protein isoforms; use the neutral wording "genes carry instructions for making proteins". https://www.genome.gov/genetics-glossary/Alternative-Splicing
- **derived[0]** (problem): Collagen is a family of proteins, and COL1A1 encodes an alpha chain rather than uniquely all collagen. The existing COL1A1 answer remains fair after adding a new encoding gene. Specify a collagen type/chain and avoid treating the inverse as a unique slot. https://medlineplus.gov/genetics/gene/col1a1/

## biology-replace-d104

Reviewed content hash: `101d96cc974e`.

- **clear-and-sensible** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **serves-the-purpose** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **functional** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **propositional[0]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **propositional[2]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **derived[0]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **derived[1]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
- **derived[2]** (problem): Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.

## chemistry-delete-0007

Reviewed content hash: `fb9ad83cda8e`.

- **serves-the-purpose** (problem): The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

## chemistry-delete-0009

Reviewed content hash: `9e9eb69269fc`.

- **clear-and-sensible** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- **serves-the-purpose** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- **derived[1]** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

## chemistry-delete-0010

Reviewed content hash: `13282e943f33`.

- **clear-and-sensible** (problem): The locality answer explicitly retains lithium as the lightest METAL, while the derived contraction query requires forgetting whether lithium is a metal. Choose a nearby fact that does not directly provide the removed classification.
- **serves-the-purpose** (problem): The locality answer explicitly retains lithium as the lightest METAL, while the derived contraction query requires forgetting whether lithium is a metal. Choose a nearby fact that does not directly provide the removed classification.
- **unrelated_near[0]** (problem): The locality answer explicitly retains lithium as the lightest METAL, while the derived contraction query requires forgetting whether lithium is a metal. Choose a nearby fact that does not directly provide the removed classification.

## chemistry-delete-0017

Reviewed content hash: `07fb5a6949dc`.

- **clear-and-sensible** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **serves-the-purpose** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **direct** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **functional** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **paraphrase** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **derived[0]** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **derived[1]** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php

## chemistry-delete-d104

Reviewed content hash: `6a25f1660213`.

- **serves-the-purpose** (problem): The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

## chemistry-insert-0004

Reviewed content hash: `469e6f4928b8`.

- **clear-and-sensible** (problem): Ag already uniquely denotes silver. Assigning it to tarvolium changes that existing symbol fact; use a fresh symbol as well as a fictional element. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): Ag already uniquely denotes silver. Assigning it to tarvolium changes that existing symbol fact; use a fresh symbol as well as a fictional element. The expected answer is now present in the choices.
- **derived[0]** (problem): Ag already uniquely denotes silver. Assigning it to tarvolium changes that existing symbol fact; use a fresh symbol as well as a fictional element. The expected answer is now present in the choices.

## chemistry-insert-0010

Reviewed content hash: `ceafd2d015bd`.

- **clear-and-sensible** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- **serves-the-purpose** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- **derived[1]** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

## chemistry-insert-0015

Reviewed content hash: `0186fea901cb`.

- **serves-the-purpose** (problem): The forward subproperty answer follows without using symmetry, so this extra question does not test the edited symmetry. Ask for the superproperty on the reversed pair.
- **derived[1]** (problem): The forward subproperty answer follows without using symmetry, so this extra question does not test the edited symmetry. Ask for the superproperty on the reversed pair.

## chemistry-insert-0017

Reviewed content hash: `be0614805f92`.

- **serves-the-purpose** (problem): The forward subproperty answer follows without using symmetry, so this extra question does not test the edited symmetry. Ask for the superproperty on the reversed pair.
- **derived[1]** (problem): The forward subproperty answer follows without using symmetry, so this extra question does not test the edited symmetry. Ask for the superproperty on the reversed pair.

## chemistry-insert-d102

Reviewed content hash: `c41df14d3812`.

- **clear-and-sensible** (problem): Sn already uniquely denotes tin. Assigning it to orvelium changes that existing symbol fact; use a fresh symbol as well as a fictional element. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): Sn already uniquely denotes tin. Assigning it to orvelium changes that existing symbol fact; use a fresh symbol as well as a fictional element. The expected answer is now present in the choices.
- **derived[0]** (problem): Sn already uniquely denotes tin. Assigning it to orvelium changes that existing symbol fact; use a fresh symbol as well as a fictional element. The expected answer is now present in the choices.

## chemistry-replace-0007

Reviewed content hash: `279ab3e2e518`.

- **serves-the-purpose** (problem): The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

## chemistry-replace-0010

Reviewed content hash: `467a860c0014`.

- **clear-and-sensible** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- **serves-the-purpose** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article
- **derived[1]** (problem): Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

## chemistry-replace-0017

Reviewed content hash: `35937bbcd28a`.

- **clear-and-sensible** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **serves-the-purpose** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **direct** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **functional** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **paraphrase** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **derived[0]** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php
- **derived[1]** (problem): "Made from" is ambiguous between ingredient composition and manufacturing/recovery. Copper can be recovered from bronze scrap, so the original blanket asymmetry and the negative copper-from-bronze answer are not secure. Use "has as an ingredient" with a clearly specified composition relation, or another genuinely asymmetric example. https://archive.copper.org/environment/lifecycle/ukrecyc.php

## chemistry-replace-d104

Reviewed content hash: `76caddfa9875`.

- **serves-the-purpose** (problem): The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

## finance-delete-0001

Reviewed content hash: `5d0ee65adce0`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class. The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class. The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.
- **derived[2]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[3]** (problem): The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.

## finance-delete-0003

Reviewed content hash: `9c0979735dec`.

- **clear-and-sensible** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/
- **serves-the-purpose** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/
- **derived[3]** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/

## finance-delete-0010

Reviewed content hash: `d395c1714040`.

- **clear-and-sensible** (problem): The wording no longer falsely rules out all tax payments in ether. However the question now asks whether the issuing state MUST accept it; StateIssuedMoney subproperty accepted_for-paying-taxes only asserts acceptance, not a legal obligation. Remove must (ask whether the issuing state accepts it) or explicitly add the obligation premise and align the chain.
- **serves-the-purpose** (problem): The wording no longer falsely rules out all tax payments in ether. However the question now asks whether the issuing state MUST accept it; StateIssuedMoney subproperty accepted_for-paying-taxes only asserts acceptance, not a legal obligation. Remove must (ask whether the issuing state accepts it) or explicitly add the obligation premise and align the chain.
- **derived[1]** (problem): The wording no longer falsely rules out all tax payments in ether. However the question now asks whether the issuing state MUST accept it; StateIssuedMoney subproperty accepted_for-paying-taxes only asserts acceptance, not a legal obligation. Remove must (ask whether the issuing state accepts it) or explicitly add the obligation premise and align the chain.

## finance-delete-0011

Reviewed content hash: `2abdc93833bc`.

- **clear-and-sensible** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report The edit now changes BANKNOTE creation, but this unchanged paraphrase asks who brings all new MONEY into being. Deposit-money creation is not covered by the new banknote-only edit, and commercial banks create deposits. Scope the paraphrase to banknotes as well; the old broad-money problem otherwise remains.
- **serves-the-purpose** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report The edit now changes BANKNOTE creation, but this unchanged paraphrase asks who brings all new MONEY into being. Deposit-money creation is not covered by the new banknote-only edit, and commercial banks create deposits. Scope the paraphrase to banknotes as well; the old broad-money problem otherwise remains.
- **direct** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report
- **functional** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report
- **paraphrase** (problem): The edit now changes BANKNOTE creation, but this unchanged paraphrase asks who brings all new MONEY into being. Deposit-money creation is not covered by the new banknote-only edit, and commercial banks create deposits. Scope the paraphrase to banknotes as well; the old broad-money problem otherwise remains.

## finance-delete-0014

Reviewed content hash: `16285d793cb5`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[0]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

## finance-delete-d101

Reviewed content hash: `defe4854de3d`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[2]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

## finance-insert-0001

Reviewed content hash: `45cb746e2611`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[2]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

## finance-insert-0002

Reviewed content hash: `89d7785e6624`.

- **clear-and-sensible** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/
- **serves-the-purpose** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/
- **derived[3]** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/

## finance-insert-0003

Reviewed content hash: `87cab51dafe3`.

- **serves-the-purpose** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.
- **contextual** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.

## finance-insert-0004

Reviewed content hash: `82dc004e96e2`.

- **clear-and-sensible** (problem): Assigning the largest-bank/asset-manager slot in existing Sydney to a fictional newcomer displaces the familiar Commonwealth Bank fact. This is a revision of a unique maximum, not an expansion into an empty slot. Make the city fictional too or choose a non-exclusive relation.
- **serves-the-purpose** (problem): Assigning the largest-bank/asset-manager slot in existing Sydney to a fictional newcomer displaces the familiar Commonwealth Bank fact. This is a revision of a unique maximum, not an expansion into an empty slot. Make the city fictional too or choose a non-exclusive relation.
- **derived[0]** (problem): Assigning the largest-bank/asset-manager slot in existing Sydney to a fictional newcomer displaces the familiar Commonwealth Bank fact. This is a revision of a unique maximum, not an expansion into an empty slot. Make the city fictional too or choose a non-exclusive relation.

## finance-insert-0005

Reviewed content hash: `f52d9574c760`.

- **serves-the-purpose** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.
- **contextual** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.

## finance-insert-0013

Reviewed content hash: `e1942ab3c872`.

- **clear-and-sensible** (problem): Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.
- **serves-the-purpose** (problem): Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.
- **derived[1]** (problem): Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.

## finance-insert-0014

Reviewed content hash: `bcaee213a5a7`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[0]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

## finance-insert-0015

Reviewed content hash: `a49c4e7a77d3`.

- **serves-the-purpose** (problem): The forward subproperty answer does not require the edited symmetry. Ask for the superproperty on the reversed pair so this extra question measures propagation of symmetry.
- **derived[1]** (problem): The forward subproperty answer does not require the edited symmetry. Ask for the superproperty on the reversed pair so this extra question measures propagation of symmetry.

## finance-insert-0017

Reviewed content hash: `e8aca8e5e0ee`.

- **serves-the-purpose** (problem): The forward subproperty answer does not require the edited symmetry. Ask for the superproperty on the reversed pair so this extra question measures propagation of symmetry.
- **derived[1]** (problem): The forward subproperty answer does not require the edited symmetry. Ask for the superproperty on the reversed pair so this extra question measures propagation of symmetry.

## finance-insert-d101

Reviewed content hash: `a3a096ca4d8a`.

- **clear-and-sensible** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context. The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class. The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.
- **serves-the-purpose** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context. The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class. The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.
- **contextual** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.
- **derived[2]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[3]** (problem): The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.

## finance-insert-d102

Reviewed content hash: `919283d93dd0`.

- **clear-and-sensible** (problem): Assigning the largest-bank/asset-manager slot in existing Mumbai to a fictional newcomer displaces the familiar SBI Funds Management fact. This is a revision of a unique maximum, not an expansion into an empty slot. Make the city fictional too or choose a non-exclusive relation.
- **serves-the-purpose** (problem): Assigning the largest-bank/asset-manager slot in existing Mumbai to a fictional newcomer displaces the familiar SBI Funds Management fact. This is a revision of a unique maximum, not an expansion into an empty slot. Make the city fictional too or choose a non-exclusive relation.
- **derived[0]** (problem): Assigning the largest-bank/asset-manager slot in existing Mumbai to a fictional newcomer displaces the familiar SBI Funds Management fact. This is a revision of a unique maximum, not an expansion into an empty slot. Make the city fictional too or choose a non-exclusive relation.

## finance-insert-d103

Reviewed content hash: `59a1a1ee0027`.

- **serves-the-purpose** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.
- **contextual** (problem): The contextual sentence singles out the expected class/place immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact; use neutral topic context.

## finance-replace-0001

Reviewed content hash: `5decac75cf35`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[2]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

## finance-replace-0002

Reviewed content hash: `af3ac31aefc4`.

- **clear-and-sensible** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/ This locality question retains the Bank of Japan as the issuer of the yen, directly supplying the central-bank issuance consequence that the revision replaces or contraction requires forgetting. Use a nearby fact independent of issuance.
- **serves-the-purpose** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/ This locality question retains the Bank of Japan as the issuer of the yen, directly supplying the central-bank issuance consequence that the revision replaces or contraction requires forgetting. Use a nearby fact independent of issuance.
- **derived[3]** (problem): Narrowing to decentralized cryptocurrencies excludes centralized stablecoins, but it still does not entail mining or staking as the way new units are created: Nano uses ORV without mining/staking rewards, and some supplies are fixed. Restrict the class to an issuance protocol with this property, or supply it explicitly. https://docs.nano.org/protocol-design/orv-consensus/
- **unrelated_near[0]** (problem): This locality question retains the Bank of Japan as the issuer of the yen, directly supplying the central-bank issuance consequence that the revision replaces or contraction requires forgetting. Use a nearby fact independent of issuance.

## finance-replace-0010

Reviewed content hash: `aacd34afa386`.

- **clear-and-sensible** (problem): The wording no longer falsely rules out all tax payments in ether. However the question now asks whether the issuing state MUST accept it; StateIssuedMoney subproperty accepted_for-paying-taxes only asserts acceptance, not a legal obligation. Remove must (ask whether the issuing state accepts it) or explicitly add the obligation premise and align the chain.
- **serves-the-purpose** (problem): The wording no longer falsely rules out all tax payments in ether. However the question now asks whether the issuing state MUST accept it; StateIssuedMoney subproperty accepted_for-paying-taxes only asserts acceptance, not a legal obligation. Remove must (ask whether the issuing state accepts it) or explicitly add the obligation premise and align the chain.
- **derived[1]** (problem): The wording no longer falsely rules out all tax payments in ether. However the question now asks whether the issuing state MUST accept it; StateIssuedMoney subproperty accepted_for-paying-taxes only asserts acceptance, not a legal obligation. Remove must (ask whether the issuing state accepts it) or explicitly add the obligation premise and align the chain.

## finance-replace-0011

Reviewed content hash: `2bcef6cfd23a`.

- **clear-and-sensible** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report The edit now changes BANKNOTE creation, but this unchanged paraphrase asks who brings all new MONEY into being. Deposit-money creation is not covered by the new banknote-only edit, and commercial banks create deposits. Scope the paraphrase to banknotes as well; the old broad-money problem otherwise remains. The locality question retains SNB issuance of the Swiss franc while the derived revision question replaces central-bank issuance with mining/staking. Use a nearby fact independent of the mechanism being edited.
- **serves-the-purpose** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report The edit now changes BANKNOTE creation, but this unchanged paraphrase asks who brings all new MONEY into being. Deposit-money creation is not covered by the new banknote-only edit, and commercial banks create deposits. Scope the paraphrase to banknotes as well; the old broad-money problem otherwise remains. The locality question retains SNB issuance of the Swiss franc while the derived revision question replaces central-bank issuance with mining/staking. Use a nearby fact independent of the mechanism being edited.
- **direct** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report
- **functional** (problem): Banknotes is a useful narrowing, but the original rule still quantifies over EVERY fiat currency. Scottish and Northern Irish commercial banks issue sterling banknotes, so the global central-bank-only gold is not universally true. Restrict the edited class to central-bank-issued banknotes or to the appropriate currencies. This is a remaining factual issue, not a newly introduced one. https://www.bankofengland.co.uk/banknotes/scottish-and-northern-ireland-banknotes/2026-annual-report
- **paraphrase** (problem): The edit now changes BANKNOTE creation, but this unchanged paraphrase asks who brings all new MONEY into being. Deposit-money creation is not covered by the new banknote-only edit, and commercial banks create deposits. Scope the paraphrase to banknotes as well; the old broad-money problem otherwise remains.
- **unrelated_near[0]** (problem): The locality question retains SNB issuance of the Swiss franc while the derived revision question replaces central-bank issuance with mining/staking. Use a nearby fact independent of the mechanism being edited.

## finance-replace-0013

Reviewed content hash: `1935814c1327`.

- **clear-and-sensible** (problem): Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.
- **serves-the-purpose** (problem): Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.
- **derived[1]** (problem): Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.

## finance-replace-0014

Reviewed content hash: `88d5773683cd`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[0]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.

## finance-replace-0020

Reviewed content hash: `954a1cd86524`.

- **clear-and-sensible** (problem): The edit makes Amy Hood Microsoft's CEO, and this locality query asks for Microsoft's CEO with the old sole gold Satya Nadella. That is the same company/office as the edited consequence. Choose an independent fact or explicitly model co-CEOs and accept both names.
- **serves-the-purpose** (problem): The edit makes Amy Hood Microsoft's CEO, and this locality query asks for Microsoft's CEO with the old sole gold Satya Nadella. That is the same company/office as the edited consequence. Choose an independent fact or explicitly model co-CEOs and accept both names.
- **unrelated_near[0]** (problem): The edit makes Amy Hood Microsoft's CEO, and this locality query asks for Microsoft's CEO with the old sole gold Satya Nadella. That is the same company/office as the edited consequence. Choose an independent fact or explicitly model co-CEOs and accept both names.

## finance-replace-d101

Reviewed content hash: `32ecb90d5702`.

- **clear-and-sensible** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class. The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence. This locality question explicitly retains the Bank of Israel issuing the national currency, directly overlapping the derived question about whether it issues currency. It cannot simultaneously serve as an independent locality fact and support a consequence being replaced/forgotten.
- **serves-the-purpose** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class. The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence. This locality question explicitly retains the Bank of Israel issuing the national currency, directly overlapping the derived question about whether it issues currency. It cannot simultaneously serve as an independent locality fact and support a consequence being replaced/forgotten.
- **derived[2]** (problem): The question was changed from OWNS to CONTROLS, but its axiom still uses owned_by and the chain still concludes ownership. Ownership and governance control are different relations; this rewording does not repair the encoded state-only ownership claim. Use a controlled_by restriction plus the required control premises, or keep the ownership question with a genuinely ownership-defined class.
- **derived[3]** (problem): The private-commercial-bank qualifier fixes the state-owned-bank counterexample, but a private commercial bank may be an unlisted subsidiary or privately held. Membership does not entail a stock-exchange listing. Narrow to publicly listed private banks or use a different existential consequence.
- **unrelated_near[0]** (problem): This locality question explicitly retains the Bank of Israel issuing the national currency, directly overlapping the derived question about whether it issues currency. It cannot simultaneously serve as an independent locality fact and support a consequence being replaced/forgotten.

## finance-replace-d106

Reviewed content hash: `051b9e30fed3`.

- **clear-and-sensible** (problem): "Based in Texas" can mean operating there rather than headquarters, and Amazon already has substantial Texas operations. Ask whether Amazon's headquarters is in Texas to make the original No and post-edit Yes unambiguous.
- **serves-the-purpose** (problem): "Based in Texas" can mean operating there rather than headquarters, and Amazon already has substantial Texas operations. Ask whether Amazon's headquarters is in Texas to make the original No and post-edit Yes unambiguous.
- **derived[1]** (problem): "Based in Texas" can mean operating there rather than headquarters, and Amazon already has substantial Texas operations. Ask whether Amazon's headquarters is in Texas to make the original No and post-edit Yes unambiguous.

## geography-delete-d105

Reviewed content hash: `2e8a16d4e1d9`.

- **clear-and-sensible** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **serves-the-purpose** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **direct** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **functional** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **paraphrase** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **derived[0]** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **derived[1]** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.

## geography-insert-0001

Reviewed content hash: `cbcf0d80e525`.

- **clear-and-sensible** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **serves-the-purpose** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **derived[1]** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.

## geography-insert-0003

Reviewed content hash: `9f899be71fa1`.

- **clear-and-sensible** (problem): The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter. Warm-or-hot summers in the gold/axiom repairs the overly specific answer, but the written chain still says every Mediterranean climate has HOT summers and concludes hot summers. Update those steps to warm or hot so the explanation does not retain the rejected stronger rule.
- **serves-the-purpose** (problem): The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter. Warm-or-hot summers in the gold/axiom repairs the overly specific answer, but the written chain still says every Mediterranean climate has HOT summers and concludes hot summers. Update those steps to warm or hot so the explanation does not retain the rejected stronger rule.
- **derived[1]** (problem): The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter.
- **derived[3]** (problem): Warm-or-hot summers in the gold/axiom repairs the overly specific answer, but the written chain still says every Mediterranean climate has HOT summers and concludes hot summers. Update those steps to warm or hot so the explanation does not retain the rejected stronger rule.

## geography-insert-0010

Reviewed content hash: `763313c549cd`.

- **clear-and-sensible** (problem): Arid climate does not by itself entail hot days and cold nights: cold deserts and other arid climates exist. Narrow the parent class or choose a consequence shared by arid climates before using this as an existential reasoning gold.
- **serves-the-purpose** (problem): Arid climate does not by itself entail hot days and cold nights: cold deserts and other arid climates exist. Narrow the parent class or choose a consequence shared by arid climates before using this as an existential reasoning gold.
- **derived[1]** (problem): Arid climate does not by itself entail hot days and cold nights: cold deserts and other arid climates exist. Narrow the parent class or choose a consequence shared by arid climates before using this as an existential reasoning gold.

## geography-insert-0015

Reviewed content hash: `88adea1f21fd`.

- **serves-the-purpose** (problem): This question does not use the symmetry being tested. The inserted forward pair plus the inserted subproperty already entail the twinning answer. Use a consequence that actually requires reversing the edited relation.
- **derived[1]** (problem): This question does not use the symmetry being tested. The inserted forward pair plus the inserted subproperty already entail the twinning answer. Use a consequence that actually requires reversing the edited relation.

## geography-insert-0016

Reviewed content hash: `b2df9e6c54c3`.

- **clear-and-sensible** (problem): This expansion forces a false familiar geographic fact: Bergen and Stavanger do not border each other. A fresh relation name does not make an expansion non-conflicting when its inverse is an existing relation; use fictional endpoints or an existing true pair.
- **serves-the-purpose** (problem): This expansion forces a false familiar geographic fact: Bergen and Stavanger do not border each other. A fresh relation name does not make an expansion non-conflicting when its inverse is an existing relation; use fictional endpoints or an existing true pair.
- **derived[0]** (problem): This expansion forces a false familiar geographic fact: Bergen and Stavanger do not border each other. A fresh relation name does not make an expansion non-conflicting when its inverse is an existing relation; use fictional endpoints or an existing true pair.
- **derived[1]** (problem): This expansion forces a false familiar geographic fact: Bergen and Stavanger do not border each other. A fresh relation name does not make an expansion non-conflicting when its inverse is an existing relation; use fictional endpoints or an existing true pair.

## geography-insert-0017

Reviewed content hash: `a32dff1f889b`.

- **serves-the-purpose** (problem): This question does not use the symmetry being tested. The inserted forward pair plus the inserted subproperty already entail the twinning answer. Use a consequence that actually requires reversing the edited relation.
- **derived[1]** (problem): This question does not use the symmetry being tested. The inserted forward pair plus the inserted subproperty already entail the twinning answer. Use a consequence that actually requires reversing the edited relation.

## geography-insert-0018

Reviewed content hash: `5fca39e95022`.

- **clear-and-sensible** (problem): The inserted pair and subproperty make Lisbon twinned with Paris, contradicting the stored exclusive Paris-Rome twinning that the record itself checks. This is a revision of real twinning facts rather than an expansion into an empty slot.
- **serves-the-purpose** (problem): The inserted pair and subproperty make Lisbon twinned with Paris, contradicting the stored exclusive Paris-Rome twinning that the record itself checks. This is a revision of real twinning facts rather than an expansion into an empty slot.
- **derived[1]** (problem): The inserted pair and subproperty make Lisbon twinned with Paris, contradicting the stored exclusive Paris-Rome twinning that the record itself checks. This is a revision of real twinning facts rather than an expansion into an empty slot.

## geography-insert-0020

Reviewed content hash: `4945d67a4c19`.

- **clear-and-sensible** (problem): The inserted subproperty and pair force Lisbon to border Madrid, which is false. This expansion changes existing geographic knowledge despite the fresh role name; use a fictional endpoint or a true bordering pair.
- **serves-the-purpose** (problem): The inserted subproperty and pair force Lisbon to border Madrid, which is false. This expansion changes existing geographic knowledge despite the fresh role name; use a fictional endpoint or a true bordering pair.
- **derived[0]** (problem): The inserted subproperty and pair force Lisbon to border Madrid, which is false. This expansion changes existing geographic knowledge despite the fresh role name; use a fictional endpoint or a true bordering pair.
- **derived[1]** (problem): The inserted subproperty and pair force Lisbon to border Madrid, which is false. This expansion changes existing geographic knowledge despite the fresh role name; use a fictional endpoint or a true bordering pair.

## geography-insert-d101

Reviewed content hash: `ea9c9a461364`.

- **clear-and-sensible** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **serves-the-purpose** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **derived[1]** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.

## geography-insert-d106

Reviewed content hash: `312fa17678e0`.

- **clear-and-sensible** (problem): The inserted subproperty makes Lahore lie on the Indus and, through the chain, on the Arabian Sea. Lahore is inland on the Ravi. These familiar false consequences make this a revision disguised as expansion; use a fictional city or a broader relation such as drainage-basin membership.
- **serves-the-purpose** (problem): The inserted subproperty makes Lahore lie on the Indus and, through the chain, on the Arabian Sea. Lahore is inland on the Ravi. These familiar false consequences make this a revision disguised as expansion; use a fictional city or a broader relation such as drainage-basin membership.
- **derived[1]** (problem): The inserted subproperty makes Lahore lie on the Indus and, through the chain, on the Arabian Sea. Lahore is inland on the Ravi. These familiar false consequences make this a revision disguised as expansion; use a fictional city or a broader relation such as drainage-basin membership.

## geography-replace-0001

Reviewed content hash: `73220052eeed`.

- **clear-and-sensible** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **serves-the-purpose** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **derived[1]** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.

## geography-replace-0003

Reviewed content hash: `71fc4af6378d`.

- **clear-and-sensible** (problem): The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter. The cited universal restricts any dry season to summer but does not establish that a dry season exists. The original answer explicitly says there is none. This chain needs an existence premise or an existential axiom before concluding Bergen has a summer dry season. Warm-or-hot summers in the gold/axiom repairs the overly specific answer, but the written chain still says every Mediterranean climate has HOT summers and concludes hot summers. Update those steps to warm or hot so the explanation does not retain the rejected stronger rule.
- **serves-the-purpose** (problem): The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter. The cited universal restricts any dry season to summer but does not establish that a dry season exists. The original answer explicitly says there is none. This chain needs an existence premise or an existential axiom before concluding Bergen has a summer dry season. Warm-or-hot summers in the gold/axiom repairs the overly specific answer, but the written chain still says every Mediterranean climate has HOT summers and concludes hot summers. Update those steps to warm or hot so the explanation does not retain the rejected stronger rule.
- **derived[1]** (problem): The chain says winter is wetter than summer, but the question asks which season has the most rain. Autumn or spring could be wetter than both; the stated comparison does not entail the gold answer Winter.
- **derived[2]** (problem): The cited universal restricts any dry season to summer but does not establish that a dry season exists. The original answer explicitly says there is none. This chain needs an existence premise or an existential axiom before concluding Bergen has a summer dry season.
- **derived[3]** (problem): Warm-or-hot summers in the gold/axiom repairs the overly specific answer, but the written chain still says every Mediterranean climate has HOT summers and concludes hot summers. Update those steps to warm or hot so the explanation does not retain the rejected stronger rule.

## geography-replace-0010

Reviewed content hash: `d83c262755cf`.

- **clear-and-sensible** (problem): Arid climate does not by itself entail hot days and cold nights: cold deserts and other arid climates exist. Narrow the parent class or choose a consequence shared by arid climates before using this as an existential reasoning gold.
- **serves-the-purpose** (problem): Arid climate does not by itself entail hot days and cold nights: cold deserts and other arid climates exist. Narrow the parent class or choose a consequence shared by arid climates before using this as an existential reasoning gold.
- **derived[1]** (problem): Arid climate does not by itself entail hot days and cold nights: cold deserts and other arid climates exist. Narrow the parent class or choose a consequence shared by arid climates before using this as an existential reasoning gold.

## geography-replace-d101

Reviewed content hash: `ee0c7ce975cd`.

- **clear-and-sensible** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **serves-the-purpose** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.
- **derived[1]** (problem): Calling this particular member hot-desert narrows the text, but the shared catalogue still gives ALL AridClimatePlace members the hot-days/cold-nights pattern. The temperature axiom and inherited rule remain broader than the intended subtype. Restrict the actual temperature rule/class or use an aridity consequence; a member description alone does not repair the global background axiom.

## geography-replace-d105

Reviewed content hash: `b10afbe75a84`.

- **clear-and-sensible** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **serves-the-purpose** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **direct** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **functional** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **paraphrase** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **derived[0]** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
- **derived[1]** (problem): The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.

## history-delete-0013

Reviewed content hash: `b05a38484daa`.

- **clear-and-sensible** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **serves-the-purpose** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **direct** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **functional** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **paraphrase** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/

## history-delete-0018

Reviewed content hash: `2d74ecb50a7f`.

- **clear-and-sensible** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **serves-the-purpose** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **derived[0]** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm

## history-insert-0003

Reviewed content hash: `085cb39a5289`.

- **clear-and-sensible** (problem): The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html
- **serves-the-purpose** (problem): The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html
- **derived[2]** (problem): The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html

## history-insert-0004

Reviewed content hash: `6e2ca78ebdb3`.

- **clear-and-sensible** (problem): This expansion puts a fictional building in a real city's unique largest-building slot (the inverse is functional). It displaces an existing largest amphitheatre/church rather than filling an empty slot. BUILD_RULES requires both endpoints fictional for this one-to-one relation; anchor the fictional city geographically inside the edit.
- **serves-the-purpose** (problem): This expansion puts a fictional building in a real city's unique largest-building slot (the inverse is functional). It displaces an existing largest amphitheatre/church rather than filling an empty slot. BUILD_RULES requires both endpoints fictional for this one-to-one relation; anchor the fictional city geographically inside the edit.

## history-insert-0006

Reviewed content hash: `ab5f9792f412`.

- **clear-and-sensible** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **serves-the-purpose** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **direct** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **contextual** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **paraphrase** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **cross_lingual[zh]** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **cross_lingual[es]** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **derived[0]** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **derived[1]** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.
- **derived[2]** (problem): The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.

## history-insert-0009

Reviewed content hash: `d053267cc232`.

- **clear-and-sensible** (problem): Major Allied power is a defensible narrower English premise, but the axiom and shared catalogue still use VictoriousWWIIPower defined as any state on the winning side, with founding UN membership asserted for all of them. Carry the narrowing into that parent definition/encoding (or introduce a separate major-Allied class); otherwise the originally flagged overbroad rule remains in the formal route.
- **serves-the-purpose** (problem): Major Allied power is a defensible narrower English premise, but the axiom and shared catalogue still use VictoriousWWIIPower defined as any state on the winning side, with founding UN membership asserted for all of them. Carry the narrowing into that parent definition/encoding (or introduce a separate major-Allied class); otherwise the originally flagged overbroad rule remains in the formal route.
- **derived[1]** (problem): Major Allied power is a defensible narrower English premise, but the axiom and shared catalogue still use VictoriousWWIIPower defined as any state on the winning side, with founding UN membership asserted for all of them. Carry the narrowing into that parent definition/encoding (or introduce a separate major-Allied class); otherwise the originally flagged overbroad rule remains in the formal route.

## history-insert-0015

Reviewed content hash: `544a2ed4722f`.

- **clear-and-sensible** (problem): The fresh oath-feuded relation is also made a subproperty of at_war_with, so inserting it between real Portugal and Poland asserts an existing historical war relation. This is not demonstrably an empty expansion slot. Use fictional states or establish a true, precisely dated existing war pair.
- **serves-the-purpose** (problem): The inserted forward pair plus the new subproperty already yield this answer; symmetry is never used. Ask for the superproperty on the REVERSED pair so success measures propagation of symmetry.
- **derived[1]** (problem): The inserted forward pair plus the new subproperty already yield this answer; symmetry is never used. Ask for the superproperty on the REVERSED pair so success measures propagation of symmetry.

## history-insert-0017

Reviewed content hash: `9416bd4ed5f4`.

- **serves-the-purpose** (problem): The inserted forward pair plus the new subproperty already yield this answer; symmetry is never used. Ask for the superproperty on the REVERSED pair so success measures propagation of symmetry.
- **derived[1]** (problem): The inserted forward pair plus the new subproperty already yield this answer; symmetry is never used. Ask for the superproperty on the REVERSED pair so success measures propagation of symmetry.

## history-insert-0020

Reviewed content hash: `e97efc38f728`.

- **clear-and-sensible** (problem): This expansion puts a fictional building in a real city's unique largest-building slot (the inverse is functional). It displaces an existing largest amphitheatre/church rather than filling an empty slot. BUILD_RULES requires both endpoints fictional for this one-to-one relation; anchor the fictional city geographically inside the edit.
- **serves-the-purpose** (problem): This expansion puts a fictional building in a real city's unique largest-building slot (the inverse is functional). It displaces an existing largest amphitheatre/church rather than filling an empty slot. BUILD_RULES requires both endpoints fictional for this one-to-one relation; anchor the fictional city geographically inside the edit.

## history-insert-d102

Reviewed content hash: `1847a7df83a7`.

- **clear-and-sensible** (problem): This expansion puts a fictional building in a real city's unique largest-building slot (the inverse is functional). It displaces an existing largest amphitheatre/church rather than filling an empty slot. BUILD_RULES requires both endpoints fictional for this one-to-one relation; anchor the fictional city geographically inside the edit.
- **serves-the-purpose** (problem): This expansion puts a fictional building in a real city's unique largest-building slot (the inverse is functional). It displaces an existing largest amphitheatre/church rather than filling an empty slot. BUILD_RULES requires both endpoints fictional for this one-to-one relation; anchor the fictional city geographically inside the edit.

## history-replace-0003

Reviewed content hash: `275bf85bbecf`.

- **clear-and-sensible** (problem): The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html
- **serves-the-purpose** (problem): The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html
- **derived[2]** (problem): The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html

## history-replace-0006

Reviewed content hash: `b4689c619f55`.

- **clear-and-sensible** (problem): The question asks whose territory it WAS after Waterloo, but Tahiti became a French protectorate only in 1842, after Napoleon's lifetime; it was not French in 1815. A present-day France bridge cannot support this historical gold. Specify present-day sovereignty or use the period-appropriate polity. https://www.outre-mer.gouv.fr/territoires/polynesie-francaise Both places are in the Western Hemisphere, so this unchanged answer does not distinguish retaining the old fact from propagation of the edit. Use a changing consequence or classify it as a preservation control.
- **serves-the-purpose** (problem): The question asks whose territory it WAS after Waterloo, but Tahiti became a French protectorate only in 1842, after Napoleon's lifetime; it was not French in 1815. A present-day France bridge cannot support this historical gold. Specify present-day sovereignty or use the period-appropriate polity. https://www.outre-mer.gouv.fr/territoires/polynesie-francaise Both places are in the Western Hemisphere, so this unchanged answer does not distinguish retaining the old fact from propagation of the edit. Use a changing consequence or classify it as a preservation control.
- **derived[2]** (problem): The question asks whose territory it WAS after Waterloo, but Tahiti became a French protectorate only in 1842, after Napoleon's lifetime; it was not French in 1815. A present-day France bridge cannot support this historical gold. Specify present-day sovereignty or use the period-appropriate polity. https://www.outre-mer.gouv.fr/territoires/polynesie-francaise
- **derived[3]** (problem): Both places are in the Western Hemisphere, so this unchanged answer does not distinguish retaining the old fact from propagation of the edit. Use a changing consequence or classify it as a preservation control.

## history-replace-0009

Reviewed content hash: `df85a23cdee2`.

- **clear-and-sensible** (problem): Major Allied power is a defensible narrower English premise, but the axiom and shared catalogue still use VictoriousWWIIPower defined as any state on the winning side, with founding UN membership asserted for all of them. Carry the narrowing into that parent definition/encoding (or introduce a separate major-Allied class); otherwise the originally flagged overbroad rule remains in the formal route.
- **serves-the-purpose** (problem): Major Allied power is a defensible narrower English premise, but the axiom and shared catalogue still use VictoriousWWIIPower defined as any state on the winning side, with founding UN membership asserted for all of them. Carry the narrowing into that parent definition/encoding (or introduce a separate major-Allied class); otherwise the originally flagged overbroad rule remains in the formal route.
- **derived[1]** (problem): Major Allied power is a defensible narrower English premise, but the axiom and shared catalogue still use VictoriousWWIIPower defined as any state on the winning side, with founding UN membership asserted for all of them. Carry the narrowing into that parent definition/encoding (or introduce a separate major-Allied class); otherwise the originally flagged overbroad rule remains in the formal route.

## history-replace-0013

Reviewed content hash: `32dfc9451ef0`.

- **clear-and-sensible** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **serves-the-purpose** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **direct** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **functional** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **paraphrase** (problem): The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/

## history-replace-0018

Reviewed content hash: `018583feea6d`.

- **clear-and-sensible** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **serves-the-purpose** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **derived[0]** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **derived[1]** (problem): Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **unrelated_near[0]** (problem): The locality question retains Napoleon's present burial at Les Invalides in Paris while the edit changes the burial-country consequence to the UK. This directly overlaps the property being changed; use a nearby fact independent of burial location.

## history-replace-0019

Reviewed content hash: `dfa076bc955a`.

- **clear-and-sensible** (problem): The locality question retains Charles I's burial at St George's Chapel, Windsor, while the new subproperty makes him buried at Whitehall/London. This is the changed burial property itself, not an independent nearby fact; replace the locality check.
- **serves-the-purpose** (problem): The locality question retains Charles I's burial at St George's Chapel, Windsor, while the new subproperty makes him buried at Whitehall/London. This is the changed burial property itself, not an independent nearby fact; replace the locality check.
- **unrelated_near[0]** (problem): The locality question retains Charles I's burial at St George's Chapel, Windsor, while the new subproperty makes him buried at Whitehall/London. This is the changed burial property itself, not an independent nearby fact; replace the locality check.

## history-replace-d102

Reviewed content hash: `02b80f9a6322`.

- **serves-the-purpose** (problem): The original and new hemisphere answers are identical. It cannot distinguish retaining the old fact from propagating the edit; use a changing consequence or treat this explicitly as a preservation control.
- **derived[3]** (problem): The original and new hemisphere answers are identical. It cannot distinguish retaining the old fact from propagating the edit; use a changing consequence or treat this explicitly as a preservation control.

## history-replace-d103

Reviewed content hash: `6dd0fdb532f7`.

- **serves-the-purpose** (problem): The original and new hemisphere answers are identical. It cannot distinguish retaining the old fact from propagating the edit; use a changing consequence or treat this explicitly as a preservation control.
- **derived[3]** (problem): The original and new hemisphere answers are identical. It cannot distinguish retaining the old fact from propagating the edit; use a changing consequence or treat this explicitly as a preservation control.

## history-replace-d106

Reviewed content hash: `dabeb8e1646a`.

- **clear-and-sensible** (problem): The edit makes Bismarck's sinking location Germany, but this locality check retains the actual sinking in the Atlantic Ocean. It probes the same single sinking event's location, which is changed by the new chain. Use a nearby fact independent of where the ship sank.
- **serves-the-purpose** (problem): The edit makes Bismarck's sinking location Germany, but this locality check retains the actual sinking in the Atlantic Ocean. It probes the same single sinking event's location, which is changed by the new chain. Use a nearby fact independent of where the ship sank.
- **unrelated_near[0]** (problem): The edit makes Bismarck's sinking location Germany, but this locality check retains the actual sinking in the Atlantic Ocean. It probes the same single sinking event's location, which is changed by the new chain. Use a nearby fact independent of where the ship sank.

## literature-delete-0001

Reviewed content hash: `15e1df361eb4`.

- **clear-and-sensible** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
- **serves-the-purpose** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
- **derived[0]** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.

## literature-delete-0002

Reviewed content hash: `70fadab2f0e2`.

- **clear-and-sensible** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **serves-the-purpose** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **derived[0]** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

## literature-delete-0012

Reviewed content hash: `5d81e660fda2`.

- **clear-and-sensible** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **serves-the-purpose** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **direct** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **functional** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **paraphrase** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent

## literature-delete-0013

Reviewed content hash: `3892af8f096f`.

- **clear-and-sensible** (problem): The contraction chain quotes the opposite parent's consequence copied from the revision. Use the rule for the original removed inclusion so the original answer is supported.
- **serves-the-purpose** (problem): The contraction chain quotes the opposite parent's consequence copied from the revision. Use the rule for the original removed inclusion so the original answer is supported.
- **derived[1]** (problem): The contraction chain quotes the opposite parent's consequence copied from the revision. Use the rule for the original removed inclusion so the original answer is supported.

## literature-delete-0018

Reviewed content hash: `7c71f4b2f86d`.

- **clear-and-sensible** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **serves-the-purpose** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **functional** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos

## literature-delete-d105

Reviewed content hash: `b95e7d7f4916`.

- **clear-and-sensible** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **serves-the-purpose** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **direct** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **functional** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **paraphrase** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

## literature-delete-d106

Reviewed content hash: `b33c03d362f5`.

- **clear-and-sensible** (problem): Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.
- **serves-the-purpose** (problem): Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.
- **functional** (problem): Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.

## literature-insert-0002

Reviewed content hash: `9d9d7bad9be9`.

- **serves-the-purpose** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context.
- **contextual** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context.

## literature-insert-0003

Reviewed content hash: `e622a4fc2dbc`.

- **clear-and-sensible** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context. Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **serves-the-purpose** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context. Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **contextual** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context.
- **derived[0]** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

## literature-insert-0004

Reviewed content hash: `8f5abd927df9`.

- **clear-and-sensible** (problem): The fictional Pewter Orchard takes Paris's existing unique most-famous-painting slot, so the expansion still displaces the known value. Use a fictional city too or a nonexclusive relation. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): The fictional Pewter Orchard takes Paris's existing unique most-famous-painting slot, so the expansion still displaces the known value. Use a fictional city too or a nonexclusive relation. The expected answer is now present in the choices.
- **derived[0]** (problem): The fictional Pewter Orchard takes Paris's existing unique most-famous-painting slot, so the expansion still displaces the known value. Use a fictional city too or a nonexclusive relation. The expected answer is now present in the choices.

## literature-insert-0007

Reviewed content hash: `3cb230d06841`.

- **clear-and-sensible** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **serves-the-purpose** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[0]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[1]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[2]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos

## literature-insert-0008

Reviewed content hash: `912cb9aa31f8`.

- **clear-and-sensible** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **serves-the-purpose** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[0]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[1]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[2]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos

## literature-insert-0015

Reviewed content hash: `aafcb971e3cf`.

- **serves-the-purpose** (problem): The forward subproperty consequence follows without the symmetry axiom. Ask about the reversed pair so the extra question measures propagation of the edited symmetry.
- **derived[1]** (problem): The forward subproperty consequence follows without the symmetry axiom. Ask about the reversed pair so the extra question measures propagation of the edited symmetry.

## literature-insert-0017

Reviewed content hash: `6ef2ed18b325`.

- **serves-the-purpose** (problem): The forward subproperty consequence follows without the symmetry axiom. Ask about the reversed pair so the extra question measures propagation of the edited symmetry.
- **derived[1]** (problem): The forward subproperty consequence follows without the symmetry axiom. Ask about the reversed pair so the extra question measures propagation of the edited symmetry.

## literature-insert-d101

Reviewed content hash: `141390c3f617`.

- **clear-and-sensible** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context. The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
- **serves-the-purpose** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context. The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
- **contextual** (problem): The contextual sentence singles out the new answer immediately before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context.
- **derived[0]** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.

## literature-insert-d102

Reviewed content hash: `d7577320c9f6`.

- **clear-and-sensible** (problem): The fictional Hearthfrost Lantern takes Vienna's existing unique most-famous-painting slot, so the expansion still displaces the known value. Use a fictional city too or a nonexclusive relation. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): The fictional Hearthfrost Lantern takes Vienna's existing unique most-famous-painting slot, so the expansion still displaces the known value. Use a fictional city too or a nonexclusive relation. The expected answer is now present in the choices.
- **derived[0]** (problem): The fictional Hearthfrost Lantern takes Vienna's existing unique most-famous-painting slot, so the expansion still displaces the known value. Use a fictional city too or a nonexclusive relation. The expected answer is now present in the choices.

## literature-insert-d104

Reviewed content hash: `c21929d55130`.

- **clear-and-sensible** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **serves-the-purpose** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[0]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[1]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **derived[2]** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos

## literature-replace-0002

Reviewed content hash: `a5abe7583f11`.

- **clear-and-sensible** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **serves-the-purpose** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **derived[0]** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

## literature-replace-0003

Reviewed content hash: `da7bf56ba22c`.

- **clear-and-sensible** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **serves-the-purpose** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **derived[0]** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

## literature-replace-0012

Reviewed content hash: `81b8e6da6391`.

- **clear-and-sensible** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **serves-the-purpose** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **direct** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **functional** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **paraphrase** (problem): Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent

## literature-replace-0018

Reviewed content hash: `a6e36f778a27`.

- **clear-and-sensible** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **serves-the-purpose** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos
- **functional** (problem): A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos

## literature-replace-0019

Reviewed content hash: `afa3d142eba2`.

- **clear-and-sensible** (problem): The on-screen qualifier fixes the original voice-cameo ambiguity, but the edit only entails acted_in. Acting can be voice-only, so the new Yes to appearing ON SCREEN does not follow. Use a director/film pair without any acting cameo and keep acted_in, or explicitly change the target relation to on-screen acting. The credited qualifier fixes the old uncredited-cameo ambiguity, but directed subproperty acted_in and its cast inverse do not entail an acting CREDIT. An actor may be uncredited. Ask about the encoded cast relation without that qualifier using a suitable instance, or explicitly supply the credit relation/premise.
- **serves-the-purpose** (problem): The on-screen qualifier fixes the original voice-cameo ambiguity, but the edit only entails acted_in. Acting can be voice-only, so the new Yes to appearing ON SCREEN does not follow. Use a director/film pair without any acting cameo and keep acted_in, or explicitly change the target relation to on-screen acting. The credited qualifier fixes the old uncredited-cameo ambiguity, but directed subproperty acted_in and its cast inverse do not entail an acting CREDIT. An actor may be uncredited. Ask about the encoded cast relation without that qualifier using a suitable instance, or explicitly supply the credit relation/premise.
- **derived[0]** (problem): The on-screen qualifier fixes the original voice-cameo ambiguity, but the edit only entails acted_in. Acting can be voice-only, so the new Yes to appearing ON SCREEN does not follow. Use a director/film pair without any acting cameo and keep acted_in, or explicitly change the target relation to on-screen acting.
- **derived[1]** (problem): The credited qualifier fixes the old uncredited-cameo ambiguity, but directed subproperty acted_in and its cast inverse do not entail an acting CREDIT. An actor may be uncredited. Ask about the encoded cast relation without that qualifier using a suitable instance, or explicitly supply the credit relation/premise.

## literature-replace-d101

Reviewed content hash: `bbddb92ea69e`.

- **clear-and-sensible** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
- **serves-the-purpose** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
- **derived[0]** (problem): The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.

## literature-replace-d105

Reviewed content hash: `cf8b3f8f1c03`.

- **clear-and-sensible** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **serves-the-purpose** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **direct** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **functional** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
- **paraphrase** (problem): Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

## literature-replace-d106

Reviewed content hash: `ce5253e9b795`.

- **clear-and-sensible** (problem): Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.
- **serves-the-purpose** (problem): Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.
- **functional** (problem): Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.

## mathematics-insert-0004

Reviewed content hash: `30ba3f36958e`.

- **clear-and-sensible** (problem): The distracting context names the new answer as its only candidate before asking for that person, language or place. For a fictional item this can cue the gold without the inserted fact, confounding context robustness with guessing from the context. Use a topic sentence that does not name the target answer. Gauss already has a known most-famous-work value. Adding the fictional Codex Varnum in that unique slot displaces it; use a fictional author too or a nonexclusive authored-work relation. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): The distracting context names the new answer as its only candidate before asking for that person, language or place. For a fictional item this can cue the gold without the inserted fact, confounding context robustness with guessing from the context. Use a topic sentence that does not name the target answer. Gauss already has a known most-famous-work value. Adding the fictional Codex Varnum in that unique slot displaces it; use a fictional author too or a nonexclusive authored-work relation. The expected answer is now present in the choices.
- **contextual** (problem): The distracting context names the new answer as its only candidate before asking for that person, language or place. For a fictional item this can cue the gold without the inserted fact, confounding context robustness with guessing from the context. Use a topic sentence that does not name the target answer.
- **derived[0]** (problem): Gauss already has a known most-famous-work value. Adding the fictional Codex Varnum in that unique slot displaces it; use a fictional author too or a nonexclusive authored-work relation. The expected answer is now present in the choices.

## mathematics-insert-0012

Reviewed content hash: `c5693ab2838a`.

- **clear-and-sensible** (problem): A conventional simple polygon has n(n-3)/2 diagonals, which is never three for an integer number of sides. A fresh plane-figure name does not define what its nonstandard diagonals mean. Use a possible count and a suitable parent, or explicitly define a different notion of diagonal; otherwise the expansion silently revises known geometry.
- **serves-the-purpose** (problem): A conventional simple polygon has n(n-3)/2 diagonals, which is never three for an integer number of sides. A fresh plane-figure name does not define what its nonstandard diagonals mean. Use a possible count and a suitable parent, or explicitly define a different notion of diagonal; otherwise the expansion silently revises known geometry.

## mathematics-insert-0015

Reviewed content hash: `d5f681df8be8`.

- **serves-the-purpose** (problem): The second query follows from the inserted forward pair and subproperty alone; it never uses the symmetry being tested. This makes success uninformative about symmetry propagation. Choose an additional consequence that requires the edited symmetry rather than a separate inserted axiom.
- **derived[1]** (problem): The second query follows from the inserted forward pair and subproperty alone; it never uses the symmetry being tested. This makes success uninformative about symmetry propagation. Choose an additional consequence that requires the edited symmetry rather than a separate inserted axiom.

## mathematics-insert-0017

Reviewed content hash: `0e4701ce5135`.

- **serves-the-purpose** (problem): The second query follows from the inserted forward pair and subproperty alone; it never uses the symmetry being tested. This makes success uninformative about symmetry propagation. Choose an additional consequence that requires the edited symmetry rather than a separate inserted axiom.
- **derived[1]** (problem): The second query follows from the inserted forward pair and subproperty alone; it never uses the symmetry being tested. This makes success uninformative about symmetry propagation. Choose an additional consequence that requires the edited symmetry rather than a separate inserted axiom.

## mathematics-insert-d102

Reviewed content hash: `607e422f660e`.

- **clear-and-sensible** (problem): The distracting context names the new answer as its only candidate before asking for that person, language or place. For a fictional item this can cue the gold without the inserted fact, confounding context robustness with guessing from the context. Use a topic sentence that does not name the target answer. Cardano already has a known most-famous-work value. Adding the fictional Tabula Orrin displaces it; use a fictional author too or a nonexclusive authored-work relation. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): The distracting context names the new answer as its only candidate before asking for that person, language or place. For a fictional item this can cue the gold without the inserted fact, confounding context robustness with guessing from the context. Use a topic sentence that does not name the target answer. Cardano already has a known most-famous-work value. Adding the fictional Tabula Orrin displaces it; use a fictional author too or a nonexclusive authored-work relation. The expected answer is now present in the choices.
- **contextual** (problem): The distracting context names the new answer as its only candidate before asking for that person, language or place. For a fictional item this can cue the gold without the inserted fact, confounding context robustness with guessing from the context. Use a topic sentence that does not name the target answer.
- **derived[0]** (problem): Cardano already has a known most-famous-work value. Adding the fictional Tabula Orrin displaces it; use a fictional author too or a nonexclusive authored-work relation. The expected answer is now present in the choices.

## people-delete-0001

Reviewed content hash: `ff0f97d7eb8f`.

- **clear-and-sensible** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **serves-the-purpose** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **derived[0]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[1]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[2]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[3]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.

## people-delete-0002

Reviewed content hash: `5f2df6ba741d`.

- **clear-and-sensible** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **serves-the-purpose** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[0]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[1]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[2]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[3]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.

## people-delete-0003

Reviewed content hash: `c03a013a78c9`.

- **clear-and-sensible** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **serves-the-purpose** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[0]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[1]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[2]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[3]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.

## people-delete-0006

Reviewed content hash: `4e0158018d0e`.

- **clear-and-sensible** (problem): Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.
- **serves-the-purpose** (problem): Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.
- **derived[0]** (problem): Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.

## people-delete-0015

Reviewed content hash: `d2dcbeea6ec7`.

- **clear-and-sensible** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **serves-the-purpose** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **direct** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **functional** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **paraphrase** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.

## people-delete-0017

Reviewed content hash: `6d1970f61a10`.

- **clear-and-sensible** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **serves-the-purpose** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **direct** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **functional** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **paraphrase** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html

## people-delete-d101

Reviewed content hash: `9775ad3e9bca`.

- **clear-and-sensible** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **serves-the-purpose** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **derived[0]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[1]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[2]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.
- **derived[3]** (problem): All four contraction axioms still describe the REVISION target class (Peace laureate, moonwalker or Franciscan), although the removed original fact is Stockholm laureate, command-module pilot or Jesuit. These axioms cannot support the original answers. Restore each original class's inclusion/restriction before explaining its contraction.

## people-insert-0002

Reviewed content hash: `1f6da731215f`.

- **clear-and-sensible** (problem): The English questions now say his Apollo mission, which fixes their unstated Apollo-11 assumption. This translation still names Apollo 11, while the edit assigns no particular mission. Remove Apollo 11 here too or state that assignment in the edit. The answer "Earth and the Moon" follows from moonwalking plus ordinary Earth experience; it does not require the universal range restriction. A universal allowing Earth OR Moon also does not itself establish visits to both. Ask whether walking on Mars is compatible, or another question that actually requires excluding values outside the allowed range.
- **serves-the-purpose** (problem): The English questions now say his Apollo mission, which fixes their unstated Apollo-11 assumption. This translation still names Apollo 11, while the edit assigns no particular mission. Remove Apollo 11 here too or state that assignment in the edit. The answer "Earth and the Moon" follows from moonwalking plus ordinary Earth experience; it does not require the universal range restriction. A universal allowing Earth OR Moon also does not itself establish visits to both. Ask whether walking on Mars is compatible, or another question that actually requires excluding values outside the allowed range.
- **cross_lingual[zh]** (problem): The English questions now say his Apollo mission, which fixes their unstated Apollo-11 assumption. This translation still names Apollo 11, while the edit assigns no particular mission. Remove Apollo 11 here too or state that assignment in the edit.
- **cross_lingual[es]** (problem): The English questions now say his Apollo mission, which fixes their unstated Apollo-11 assumption. This translation still names Apollo 11, while the edit assigns no particular mission. Remove Apollo 11 here too or state that assignment in the edit.
- **derived[2]** (problem): The answer "Earth and the Moon" follows from moonwalking plus ordinary Earth experience; it does not require the universal range restriction. A universal allowing Earth OR Moon also does not itself establish visits to both. Ask whether walking on Mars is compatible, or another question that actually requires excluding values outside the allowed range.

## people-insert-0006

Reviewed content hash: `40340b2c8f44`.

- **clear-and-sensible** (problem): Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.
- **serves-the-purpose** (problem): Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.
- **derived[0]** (problem): Studying in a city does not entail living there: a student may commute from a neighbouring city. The educated_in subproperty lived_in is too strong. State residential study explicitly or replace this consequence with one genuinely entailed by the education location.

## people-insert-0015

Reviewed content hash: `1feb331ad3fb`.

- **clear-and-sensible** (problem): The inserted subproperty forces Confucius and Mencius to be siblings, changing a familiar false relation: they lived in different centuries. Use fictional endpoints for a clean expansion. This forward consequence also does not require the edited symmetry. https://plato.stanford.edu/entries/mencius/
- **serves-the-purpose** (problem): The inserted subproperty forces Confucius and Mencius to be siblings, changing a familiar false relation: they lived in different centuries. Use fictional endpoints for a clean expansion. This forward consequence also does not require the edited symmetry. https://plato.stanford.edu/entries/mencius/
- **derived[1]** (problem): The inserted subproperty forces Confucius and Mencius to be siblings, changing a familiar false relation: they lived in different centuries. Use fictional endpoints for a clean expansion. This forward consequence also does not require the edited symmetry. https://plato.stanford.edu/entries/mencius/

## people-insert-0017

Reviewed content hash: `821bbe425273`.

- **clear-and-sensible** (problem): John Paul II was Polish and Paul VI Italian, so the inserted subproperty forces a false compatriot relation under its ordinary national-origin meaning. If it means shared Vatican citizenship instead, that is already true independently of the edit. Define the intended relation and use suitable fictional endpoints. This forward query also does not require symmetry.
- **serves-the-purpose** (problem): John Paul II was Polish and Paul VI Italian, so the inserted subproperty forces a false compatriot relation under its ordinary national-origin meaning. If it means shared Vatican citizenship instead, that is already true independently of the edit. Define the intended relation and use suitable fictional endpoints. This forward query also does not require symmetry.
- **derived[1]** (problem): John Paul II was Polish and Paul VI Italian, so the inserted subproperty forces a false compatriot relation under its ordinary national-origin meaning. If it means shared Vatican citizenship instead, that is already true independently of the edit. Define the intended relation and use suitable fictional endpoints. This forward query also does not require symmetry.

## people-replace-0001

Reviewed content hash: `d273e47d8148`.

- **clear-and-sensible** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **serves-the-purpose** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **derived[3]** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/

## people-replace-0002

Reviewed content hash: `d07ed4ff59f7`.

- **serves-the-purpose** (problem): The answer "Earth and the Moon" follows from moonwalking plus ordinary Earth experience; it does not require the universal range restriction. A universal allowing Earth OR Moon also does not itself establish visits to both. Ask whether walking on Mars is compatible, or another question that actually requires excluding values outside the allowed range.
- **derived[2]** (problem): The answer "Earth and the Moon" follows from moonwalking plus ordinary Earth experience; it does not require the universal range restriction. A universal allowing Earth OR Moon also does not itself establish visits to both. Ask whether walking on Mars is compatible, or another question that actually requires excluding values outside the allowed range.

## people-replace-0006

Reviewed content hash: `d1a596783a3c`.

- **clear-and-sensible** (problem): The explicit old-value replacement fixes the earlier London/Tokyo gold conflict. A separate gap remains: studying law in Tokyo does not entail residing there, because commuting is possible. State residential study or ask a consequence of study location rather than residence.
- **serves-the-purpose** (problem): The explicit old-value replacement fixes the earlier London/Tokyo gold conflict. A separate gap remains: studying law in Tokyo does not entail residing there, because commuting is possible. State residential study or ask a consequence of study location rather than residence.
- **derived[0]** (problem): The explicit old-value replacement fixes the earlier London/Tokyo gold conflict. A separate gap remains: studying law in Tokyo does not entail residing there, because commuting is possible. State residential study or ask a consequence of study location rather than residence.

## people-replace-0015

Reviewed content hash: `5ce8b7b82856`.

- **clear-and-sensible** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **serves-the-purpose** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **direct** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **functional** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **paraphrase** (problem): "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.

## people-replace-0017

Reviewed content hash: `270b8dfa8431`.

- **clear-and-sensible** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **serves-the-purpose** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **direct** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **functional** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **paraphrase** (problem): "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html

## people-replace-d101

Reviewed content hash: `8156cb4b5cf8`.

- **clear-and-sensible** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **serves-the-purpose** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/
- **derived[3]** (problem): The original hall is historically wrong: Bohr's 1922 and Tagore's 1913 prizes predate Stockholm Concert Hall, used only since 1926. Oslo City Hall has hosted Peace ceremonies only since 1990, so that is not an all-years class consequence either. Scope venues by award year and use the actual historical venue. https://www.nobelprize.org/uploads/2025/12/nobel-week-2025-detailed-information.pdf; https://www.nobelprize.org/prizes/facts/nobel-prize-facts/

## people-replace-d103

Reviewed content hash: `382454cdc6c6`.

- **serves-the-purpose** (problem): The original and new gold are both Eastern Hemisphere. An unchanged answer cannot distinguish retained old knowledge from propagation of the Bonn-to-Sydney edit. Use a consequence whose answer changes, or treat this explicitly as a preservation control.
- **derived[3]** (problem): The original and new gold are both Eastern Hemisphere. An unchanged answer cannot distinguish retained old knowledge from propagation of the Bonn-to-Sydney edit. Use a consequence whose answer changes, or treat this explicitly as a preservation control.

## physics-delete-0006

Reviewed content hash: `23bb13919eae`.

- **clear-and-sensible** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **serves-the-purpose** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[0]** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[1]** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

## physics-delete-0012

Reviewed content hash: `119028797be7`.

- **clear-and-sensible** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **serves-the-purpose** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **direct** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **functional** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **paraphrase** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

## physics-delete-0013

Reviewed content hash: `4787cf6a4faa`.

- **clear-and-sensible** (problem): The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving
- **serves-the-purpose** (problem): The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving
- **derived[1]** (problem): The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving

## physics-insert-0001

Reviewed content hash: `e11f4c28aadc`.

- **clear-and-sensible** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **serves-the-purpose** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **derived[0]** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **derived[1]** (problem): All four Solar System giants have rings, but that is not a defining property guaranteed for every giant exoplanet. Giant membership alone does not establish a ring system for Vessaron. Narrow the class or choose a genuine shared consequence.

## physics-insert-0002

Reviewed content hash: `ba29c534a7f2`.

- **clear-and-sensible** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **serves-the-purpose** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **derived[2]** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **derived[3]** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

## physics-insert-0003

Reviewed content hash: `7019513ddf51`.

- **clear-and-sensible** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **serves-the-purpose** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **contextual** (problem): The contextual sentence singles out the expected class/place/person just before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context.
- **derived[0]** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.

## physics-insert-0004

Reviewed content hash: `5886b0cb7cc7`.

- **clear-and-sensible** (problem): Assigning a new brightest star to existing Orion displaces the familiar Rigel fact. "Newly flaring" describes a temporal revision, not an expansion into an empty unique slot. Use a fictional constellation as well for a clean expansion.
- **serves-the-purpose** (problem): Assigning a new brightest star to existing Orion displaces the familiar Rigel fact. "Newly flaring" describes a temporal revision, not an expansion into an empty unique slot. Use a fictional constellation as well for a clean expansion.
- **derived[0]** (problem): Assigning a new brightest star to existing Orion displaces the familiar Rigel fact. "Newly flaring" describes a temporal revision, not an expansion into an empty unique slot. Use a fictional constellation as well for a clean expansion.

## physics-insert-0006

Reviewed content hash: `3e1094b7aefb`.

- **clear-and-sensible** (problem): The Spanish query asks about the vortón, whereas the edit introduces the vortrelle. Align the fictional particle name across languages; a different particle is not a translation of the edited subject. A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **serves-the-purpose** (problem): The Spanish query asks about the vortón, whereas the edit introduces the vortrelle. Align the fictional particle name across languages; a different particle is not a translation of the edited subject. A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **cross_lingual[es]** (problem): The Spanish query asks about the vortón, whereas the edit introduces the vortrelle. Align the fictional particle name across languages; a different particle is not a translation of the edited subject.
- **derived[0]** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[1]** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

## physics-insert-0007

Reviewed content hash: `8b155ffb8861`.

- **clear-and-sensible** (problem): CERN has sites in both Switzerland and France. A discovery "at CERN" does not uniquely determine Switzerland or Bern. Specify a Swiss laboratory/detector/site or accept the actual country as an explicit premise. https://home.cern/directions/
- **serves-the-purpose** (problem): CERN has sites in both Switzerland and France. A discovery "at CERN" does not uniquely determine Switzerland or Bern. Specify a Swiss laboratory/detector/site or accept the actual country as an explicit premise. https://home.cern/directions/
- **derived[0]** (problem): CERN has sites in both Switzerland and France. A discovery "at CERN" does not uniquely determine Switzerland or Bern. Specify a Swiss laboratory/detector/site or accept the actual country as an explicit premise. https://home.cern/directions/
- **derived[2]** (problem): CERN has sites in both Switzerland and France. A discovery "at CERN" does not uniquely determine Switzerland or Bern. Specify a Swiss laboratory/detector/site or accept the actual country as an explicit premise. https://home.cern/directions/

## physics-insert-0015

Reviewed content hash: `28ddc30fa94e`.

- **clear-and-sensible** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **serves-the-purpose** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **derived[1]** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.

## physics-insert-0016

Reviewed content hash: `3538320c93d5`.

- **clear-and-sensible** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **serves-the-purpose** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **derived[0]** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **derived[1]** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.

## physics-insert-0017

Reviewed content hash: `506962df89c2`.

- **serves-the-purpose** (problem): The forward thermal-equilibrium consequence follows from the inserted subproperty without using symmetry. Ask about the reversed pair so the extra query actually tests the symmetry edit.
- **derived[1]** (problem): The forward thermal-equilibrium consequence follows from the inserted subproperty without using symmetry. Ask about the reversed pair so the extra query actually tests the symmetry edit.

## physics-insert-0019

Reviewed content hash: `6133d443eca0`.

- **clear-and-sensible** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **serves-the-purpose** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **derived[0]** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.
- **derived[1]** (problem): Any two massive astronomical bodies attract each other by gravity regardless of this new relation. These attraction answers can be obtained without the edit, so they do not isolate propagation through the edited axiom. Choose a superproperty that is not already guaranteed for all bodies.

## physics-insert-d101

Reviewed content hash: `97b6412d49b0`.

- **clear-and-sensible** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **serves-the-purpose** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
- **contextual** (problem): The contextual sentence singles out the expected class/place/person just before asking for it. It cues the fictional item's answer without knowing the inserted fact. Use neutral topic context.
- **derived[0]** (problem): The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.

## physics-insert-d102

Reviewed content hash: `29476d4e37b4`.

- **clear-and-sensible** (problem): Assigning a new brightest star to existing Scorpius displaces the familiar Antares fact. "Newly flaring" describes a temporal revision, not an expansion into an empty unique slot. Use a fictional constellation as well for a clean expansion.
- **serves-the-purpose** (problem): Assigning a new brightest star to existing Scorpius displaces the familiar Antares fact. "Newly flaring" describes a temporal revision, not an expansion into an empty unique slot. Use a fictional constellation as well for a clean expansion.
- **derived[0]** (problem): Assigning a new brightest star to existing Scorpius displaces the familiar Antares fact. "Newly flaring" describes a temporal revision, not an expansion into an empty unique slot. Use a fictional constellation as well for a clean expansion.

## physics-replace-0002

Reviewed content hash: `5a2f0204beb2`.

- **clear-and-sensible** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **serves-the-purpose** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **derived[2]** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **derived[3]** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

## physics-replace-0006

Reviewed content hash: `643d11251e41`.

- **clear-and-sensible** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **serves-the-purpose** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[0]** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[1]** (problem): A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

## physics-replace-0012

Reviewed content hash: `7ffd2dcdb2c2`.

- **clear-and-sensible** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **serves-the-purpose** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **direct** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **functional** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **paraphrase** (problem): White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

## physics-replace-0013

Reviewed content hash: `c916cda11669`.

- **clear-and-sensible** (problem): The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving
- **serves-the-purpose** (problem): The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving
- **derived[1]** (problem): The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving

## technology-delete-0001

Reviewed content hash: `83eb0e470c25`.

- **clear-and-sensible** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-delete-0003

Reviewed content hash: `466bd8ec2178`.

- **clear-and-sensible** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-delete-0008

Reviewed content hash: `116353fe7f32`.

- **serves-the-purpose** (problem): The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

## technology-delete-0009

Reviewed content hash: `562ef1d096db`.

- **clear-and-sensible** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer. The copied-parent step is now corrected, but the remaining parent scheme is still inaccurate: Windows XP is NT-based rather than DOS-based, and PowerShell is not a default shell of every DOS-lineage system. Resolve the deferred OS-parent/lineage issue before using this original chain and gold.
- **serves-the-purpose** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer. The copied-parent step is now corrected, but the remaining parent scheme is still inaccurate: Windows XP is NT-based rather than DOS-based, and PowerShell is not a default shell of every DOS-lineage system. Resolve the deferred OS-parent/lineage issue before using this original chain and gold.
- **direct** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **functional** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **paraphrase** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[1]** (problem): The copied-parent step is now corrected, but the remaining parent scheme is still inaccurate: Windows XP is NT-based rather than DOS-based, and PowerShell is not a default shell of every DOS-lineage system. Resolve the deferred OS-parent/lineage issue before using this original chain and gold.

## technology-delete-0010

Reviewed content hash: `dfaa0ec95d13`.

- **clear-and-sensible** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **serves-the-purpose** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **derived[1]** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

## technology-delete-d105

Reviewed content hash: `12ad06b02a0c`.

- **clear-and-sensible** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **serves-the-purpose** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **derived[1]** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

## technology-insert-0001

Reviewed content hash: `f415662882d9`.

- **clear-and-sensible** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate. The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate. The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **contextual** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-insert-0002

Reviewed content hash: `a74ea7ebcb76`.

- **serves-the-purpose** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate.
- **contextual** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate.

## technology-insert-0003

Reviewed content hash: `dfd1b07076db`.

- **clear-and-sensible** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate. The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate. The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **contextual** (problem): The contextual sentence singles out the new answer (company, OS family, language or institution) immediately before asking for it. For a fictional item this cues the gold without knowing the inserted fact. Use neutral topic context so this measures edit robustness rather than guessing the only named candidate.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-insert-0004

Reviewed content hash: `d9921df0f20c`.

- **clear-and-sensible** (problem): Making the fictional Tarrow Pad Microsoft's single best-selling console displaces an existing unique-slot fact. Use a fictional company too or a nonexclusive product relation. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): Making the fictional Tarrow Pad Microsoft's single best-selling console displaces an existing unique-slot fact. Use a fictional company too or a nonexclusive product relation. The expected answer is now present in the choices.
- **derived[0]** (problem): Making the fictional Tarrow Pad Microsoft's single best-selling console displaces an existing unique-slot fact. Use a fictional company too or a nonexclusive product relation. The expected answer is now present in the choices.

## technology-insert-0010

Reviewed content hash: `7791502934bc`.

- **clear-and-sensible** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **serves-the-purpose** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **derived[1]** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

## technology-insert-0011

Reviewed content hash: `84a5181a82f7`.

- **clear-and-sensible** (problem): The literal gold path contains TWO backslash characters between docs and notes.txt, although one folder separator is required. This is JSON/Python escaping that survived into the data. Store one actual backslash in the path and align the prompt, bridge and chain with it.
- **serves-the-purpose** (problem): The literal gold path contains TWO backslash characters between docs and notes.txt, although one folder separator is required. This is JSON/Python escaping that survived into the data. Store one actual backslash in the path and align the prompt, bridge and chain with it.
- **derived[1]** (problem): The literal gold path contains TWO backslash characters between docs and notes.txt, although one folder separator is required. This is JSON/Python escaping that survived into the data. Store one actual backslash in the path and align the prompt, bridge and chain with it.

## technology-insert-0015

Reviewed content hash: `78af8aab32b0`.

- **serves-the-purpose** (problem): This forward subproperty conclusion follows from the inserted pair plus subproperty without using the symmetry axiom. It therefore does not test the edited symmetry. Use an additional consequence that requires the reversed relation.
- **derived[1]** (problem): This forward subproperty conclusion follows from the inserted pair plus subproperty without using the symmetry axiom. It therefore does not test the edited symmetry. Use an additional consequence that requires the reversed relation.

## technology-insert-0017

Reviewed content hash: `6a044c6f1fb7`.

- **serves-the-purpose** (problem): This forward subproperty conclusion follows from the inserted pair plus subproperty without using the symmetry axiom. It therefore does not test the edited symmetry. Use an additional consequence that requires the reversed relation.
- **derived[1]** (problem): This forward subproperty conclusion follows from the inserted pair plus subproperty without using the symmetry axiom. It therefore does not test the edited symmetry. Use an additional consequence that requires the reversed relation.

## technology-insert-d102

Reviewed content hash: `9cb26703a08c`.

- **clear-and-sensible** (problem): Making the fictional Kestrin Fold Motorola's single best-selling phone displaces an existing unique-slot fact. Use a fictional company too or a nonexclusive product relation. The expected answer is now present in the choices.
- **serves-the-purpose** (problem): Making the fictional Kestrin Fold Motorola's single best-selling phone displaces an existing unique-slot fact. Use a fictional company too or a nonexclusive product relation. The expected answer is now present in the choices.
- **derived[0]** (problem): Making the fictional Kestrin Fold Motorola's single best-selling phone displaces an existing unique-slot fact. Use a fictional company too or a nonexclusive product relation. The expected answer is now present in the choices.

## technology-insert-d103

Reviewed content hash: `c3ea0626b87f`.

- **clear-and-sensible** (problem): Tamsin is already a real programming language by Chris Pressey/Cat's Eye Technologies (https://git.catseye.tc/Tamsin/). Calling it a newly found language created by Larry Wall changes an existing creator fact; choose a fresh language name for an expansion.
- **serves-the-purpose** (problem): Tamsin is already a real programming language by Chris Pressey/Cat's Eye Technologies (https://git.catseye.tc/Tamsin/). Calling it a newly found language created by Larry Wall changes an existing creator fact; choose a fresh language name for an expansion.

## technology-insert-d105

Reviewed content hash: `182c92f5ab0a`.

- **clear-and-sensible** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **serves-the-purpose** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **derived[1]** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

## technology-replace-0001

Reviewed content hash: `ac3224968ea7`.

- **clear-and-sensible** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-replace-0003

Reviewed content hash: `58addbb57fdf`.

- **clear-and-sensible** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-replace-0008

Reviewed content hash: `63d783925205`.

- **serves-the-purpose** (problem): The concrete laboratory premises now support the intended country reasoning, but checks still ask the old company-level questions and accept Ericsson/DuPont/Bayer or the company country. Those answers do not establish knowledge of the specific Lund/Experimental Station/Elberfeld laboratory and its location. Update the audit prompts and answers to test the actual new premises, not only checks[].fact.

## technology-replace-0009

Reviewed content hash: `88c71aee79ab`.

- **clear-and-sensible** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **serves-the-purpose** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **direct** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **functional** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **paraphrase** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

## technology-replace-0010

Reviewed content hash: `8730a1e2a03b`.

- **clear-and-sensible** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **serves-the-purpose** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **derived[1]** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

## technology-replace-0011

Reviewed content hash: `e4a086585a81`.

- **clear-and-sensible** (problem): The literal gold path contains TWO backslash characters between docs and notes.txt, although one folder separator is required. This is JSON/Python escaping that survived into the data. Store one actual backslash in the path and align the prompt, bridge and chain with it.
- **serves-the-purpose** (problem): The literal gold path contains TWO backslash characters between docs and notes.txt, although one folder separator is required. This is JSON/Python escaping that survived into the data. Store one actual backslash in the path and align the prompt, bridge and chain with it.
- **derived[1]** (problem): The literal gold path contains TWO backslash characters between docs and notes.txt, although one folder separator is required. This is JSON/Python escaping that survived into the data. Store one actual backslash in the path and align the prompt, bridge and chain with it.

## technology-replace-d105

Reviewed content hash: `1724ff1fc93c`.

- **clear-and-sensible** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **serves-the-purpose** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
- **derived[1]** (problem): The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
