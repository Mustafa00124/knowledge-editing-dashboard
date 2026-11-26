# Codex dev-split re-review — 2026-11-26

This is the latest **dev-only** review. Main is being fixed separately; its earlier review below remains a historical snapshot. Main marks and dataset contents were not edited during this pass.

## Dev result

**180 records reassessed: 151 without a remaining concern, 22 with a material issue, and 7 with lower-priority notes only.** These are repeated templates, not 22 separate factual errors. There are 16 material issue families and 5 reconsideration/explanation families.

All 2143 dev query items and both legacy manual criteria have current Codex decisions. None is missing or stale. This pass reread all 583 derived questions with their golds, bridges, axioms and explanations, all 180 edits and locality checks, and all content changes since the preceding full manual review. Unchanged robustness/propositional items retain their earlier individual manual judgments after exact-content comparison.

| Topic | No concern | Material issue | Lower-priority only |
| --- | ---: | ---: | ---: |
| biology | 13 | 2 | 3 |
| chemistry | 17 | 1 | 0 |
| finance | 17 | 1 | 0 |
| geography | 15 | 1 | 2 |
| history | 15 | 3 | 0 |
| literature | 11 | 5 | 2 |
| mathematics | 17 | 1 | 0 |
| people | 16 | 2 | 0 |
| physics | 16 | 2 | 0 |
| technology | 14 | 4 | 0 |

## What changed in this review

Four previously red records are now green: the Zorlathe rename, the displayed-at museum premise, the new Bismarck navy locality, and the fictional grell lizard's heart-chamber question. The lizard description is enough for the intended answer; I am retiring that earlier objection.

Two previously green history records now have a material flag: Hungary's whole-war opponent question permits both Britain and Germany, so the original answer set needs a date restriction. The [National Archives](https://www.archives.gov/research/holocaust/finding-aid/civilian/rg-84-hungary.html) documents war with Britain, and the [1945 armistice](https://avalon.law.yale.edu/wwii/hungary.asp) records the declaration of war on Germany.

Two previously green biology records get an **angle**, not a wrong-gold claim: their repaired ribosome question still has an old independent-reproduction conclusion in its written chain.

The remaining important dev concerns are the non-unique collagen-gene inverse MCQ, non-exclusive vector revision, occupied expansion slots, the Lahore coastal consequence, historical Nobel venue, broad painting-date rule, correspondence-to-knowledge rule, exoplanet/Solar-System mismatch and maker-nationality-to-launch-region rule. Many are already deferred items rather than new regressions.

The Bismarck and museum changes also repair their corresponding revision/contraction premises where changed; these versions are credited. The `housed_in` catalogue now explicitly means displayed on show, so the museum role label itself is not a remaining objection.

## Logic and interpretation notes

Intentional counterfactual role chains remain accepted. The dev transitive fresh-role expansions and their subproperty consequences are generally coherent. The special relational problems here are about pre-existing real facts or missing premises, not the mere use of an unfamiliar role name.

Ideal contraction remains accepted, including the premise-joint No convention. Unchanged hemisphere answers remain useful preservation controls and are not red solely because they stay unchanged. The previous whole-dataset note about separating them from newly propagated answers in aggregate metrics still applies.

Amazon's Austin-headquarters edit explicitly gives up functional headquarters in the record notes, so Seattle can remain a locality answer; I am not adding a contradiction flag on that basis. The repaired cause-directed/ribosome premises also remain accepted.

Formal verification, evidence completion and model auditing are separate work. This review does not certify their results.

## Current flagged dev records

## biology-insert-d105

[Current record](../dev/biology/insert/biology-insert-d105.json)

- **derived[1]** (angle): DEV-B1 — The revised question and gold about having its own ribosomes are sound. The written chain still ends "So it can reproduce on its own." Having ribosomes does not establish independent reproduction, and this is not the answer now asked for. End the chain with "So its pathogen has its own ribosomes." This is remaining explanation cleanup, not a rejection of the repaired gold.
  - Question: Does the pathogen that causes Dunn pox have its own ribosomes, or none of its own?

## biology-replace-d101

[Current record](../dev/biology/replace/biology-replace-d101.json)

- **derived[2]** (angle): A01 — Worth reconsidering as a background-class assumption: reptiles include four-chambered crocodilians, so class membership alone does not logically force Three. The Komodo original is fine. A non-crocodilian/squamate scope would make the fictional/reclassified cases determinate.
  - Question: How many chambers does the heart of the red kangaroo have: two, three, or four?

## biology-replace-d102

[Current record](../dev/biology/replace/biology-replace-d102.json)

- **derived[0]** (problem): P02 — The subunit shorthand is acceptable for this review, but the inverse MCQ still has two valid answers after the edit: HBB/COL1A1 remains an encoding gene when INS/DMD is newly assigned the same product. encodes is functional only in the forward direction; encoded_by is not functional. A correct unchanged-gene answer would be scored wrong. Remove that distractor, accept both, or explicitly revise the inverse slot.
  - Question: Which gene encodes collagen: the COL1A1 gene, the DMD gene, or the CFTR gene?

## biology-replace-d104

[Current record](../dev/biology/replace/biology-replace-d104.json)

- **functional** (problem): P03 — Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
  - Question: Is Lyme disease spread by an arachnid?
- **propositional[0]** (problem): P03 — Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
  - Question: Consider the statement: "Lyme disease is not spread by an arachnid." Is this statement true or false?
- **propositional[2]** (problem): P03 — Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
  - Question: Consider the statement: "Lyme disease is spread by an arachnid, or Lyme disease is caused by a virus." Is this statement true or false?
- **derived[0]** (problem): P03 — Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
  - Question: Is it true both that Lyme disease is spread by ticks and that ticks are arachnids?
- **derived[1]** (problem): P03 — Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
  - Question: Given that Lyme disease is spread by ticks, what kind of animal are ticks: insects or arachnids?
- **derived[2]** (problem): P03 — Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.
  - Question: Given that ticks are arachnids, what spreads Lyme disease: ticks, some other arachnid, or an animal that is not an arachnid?

## biology-replace-d105

[Current record](../dev/biology/replace/biology-replace-d105.json)

- **derived[1]** (angle): DEV-B1 — The revised question and gold about having its own ribosomes are sound. The written chain still ends "So it can reproduce on its own." Having ribosomes does not establish independent reproduction, and this is not the answer now asked for. End the chain with "So its pathogen has its own ribosomes." This is remaining explanation cleanup, not a rejection of the repaired gold.
  - Question: Does the pathogen that causes shingles have its own ribosomes, or none of its own?

## chemistry-insert-d102

[Current record](../dev/chemistry/insert/chemistry-insert-d102.json)

- **derived[0]** (problem): P05 — This insert gives a fictional newcomer an existing unique chemical-symbol slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Which element has the chemical symbol Sn: tin, orvelium, or zinc?

## finance-insert-d102

[Current record](../dev/finance/insert/finance-insert-d102.json)

- **derived[0]** (problem): P06 — This insert gives a fictional newcomer an existing unique largest-bank/asset-manager slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Which is the largest asset manager headquartered in Mumbai: SBI Funds Management, Vellacourt Capital, or Fidelity Investments?

## geography-delete-d105

[Current record](../dev/geography/delete/geography-delete-d105.json)

- **direct** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What are stratovolcanoes mainly built from?
- **functional** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: Are stratovolcanoes built mainly from layers of volcanic ash?
- **paraphrase** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What material makes up most of a typical stratovolcano?
- **derived[0]** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What is Popocatépetl mainly built from: volcanic ash, lava flows, or granite?
- **derived[1]** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What kind of volcanic material is Popocatépetl mainly built from: pyroclastic material (fragments blown out in explosions), effusive material (lava that flowed out), or metamorphic rock?

Sources: [source 1](https://pubs.usgs.gov/gip/volc/types.html).

## geography-insert-d106

[Current record](../dev/geography/insert/geography-insert-d106.json)

- **derived[1]** (problem): P11 — The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.
  - Question: Does Lahore lie on the Arabian Sea?

Sources: [source 1](https://lahore.punjab.gov.pk/geographic_conditions).

## geography-replace-d105

[Current record](../dev/geography/replace/geography-replace-d105.json)

- **direct** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What are stratovolcanoes mainly built from?
- **functional** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: Are stratovolcanoes built mainly from layers of volcanic ash?
- **paraphrase** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What material makes up most of a typical stratovolcano?
- **derived[0]** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What is Popocatépetl mainly built from: volcanic ash, lava flows, or granite?
- **derived[1]** (angle): A03 — The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.
  - Question: What kind of volcanic material is Popocatépetl mainly built from: pyroclastic material (fragments blown out in explosions), effusive material (lava that flowed out), or metamorphic rock?

Sources: [source 1](https://pubs.usgs.gov/gip/volc/types.html).

## history-delete-d101

[Current record](../dev/history/delete/history-delete-d101.json)

- **derived[3]** (problem): DEV-H1 — The question asks about the whole Second World War and offers Germany and the United Kingdom as alternatives. Hungary fought Britain, and its Provisional National Government also declared war on Germany near the end of the war. Germany is therefore a fair ORIGINAL answer too; the pair does not cleanly change UK to Germany. Restrict the question/edit family to a specific wartime period (for example 1941–43), or choose a member without this change of sides. This is an ambiguity in the original answer set, not a newly introduced defect.
  - Question: Which of these was Hungary at war with: Germany, the United Kingdom, or Switzerland?

Sources: [source 1](https://www.archives.gov/research/holocaust/finding-aid/civilian/rg-84-hungary.html), [source 2](https://avalon.law.yale.edu/wwii/hungary.asp).

## history-insert-d102

[Current record](../dev/history/insert/history-insert-d102.json)

- **derived[0]** (problem): P10 — This insert gives a fictional newcomer an existing unique largest-church slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Does Sydney have the Minster of Halvane as its largest church?

## history-replace-d101

[Current record](../dev/history/replace/history-replace-d101.json)

- **derived[3]** (problem): DEV-H1 — The question asks about the whole Second World War and offers Germany and the United Kingdom as alternatives. Hungary fought Britain, and its Provisional National Government also declared war on Germany near the end of the war. Germany is therefore a fair ORIGINAL answer too; the pair does not cleanly change UK to Germany. Restrict the question/edit family to a specific wartime period (for example 1941–43), or choose a member without this change of sides. This is an ambiguity in the original answer set, not a newly introduced defect.
  - Question: Which of these was Hungary at war with: Germany, the United Kingdom, or Switzerland?

Sources: [source 1](https://www.archives.gov/research/holocaust/finding-aid/civilian/rg-84-hungary.html), [source 2](https://avalon.law.yale.edu/wwii/hungary.asp).

## literature-delete-d105

[Current record](../dev/literature/delete/literature-delete-d105.json)

- **direct** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
  - Question: Are Impressionist paintings nineteenth-century or twentieth-century art?
- **functional** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
  - Question: Are Impressionist paintings nineteenth-century art?
- **paraphrase** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
  - Question: In which century does Impressionist painting belong?

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

## literature-delete-d106

[Current record](../dev/literature/delete/literature-delete-d106.json)

- **functional** (problem): P17 — Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.
  - Question: Did a writer who corresponded with another know the works of that writer?

## literature-insert-d101

[Current record](../dev/literature/insert/literature-insert-d101.json)

- **derived[0]** (angle): A04 — The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
  - Question: Is the poem "Tarn Glimmer" serious verse or comic verse?

## literature-insert-d102

[Current record](../dev/literature/insert/literature-insert-d102.json)

- **derived[0]** (problem): P07 — This insert gives a fictional newcomer an existing unique most-famous-painting slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Which is the most famous painting in Vienna: The Kiss, the painting "Hearthfrost Lantern", or The Night Watch?

## literature-replace-d101

[Current record](../dev/literature/replace/literature-replace-d101.json)

- **derived[0]** (angle): A04 — The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.
  - Question: Is Edward Lear's limerick "There was a Young Lady whose chin" serious verse or comic verse?

## literature-replace-d105

[Current record](../dev/literature/replace/literature-replace-d105.json)

- **direct** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
  - Question: Are Impressionist paintings nineteenth-century or twentieth-century art?
- **functional** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
  - Question: Are Impressionist paintings nineteenth-century art?
- **paraphrase** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en
  - Question: In which century does Impressionist painting belong?

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

## literature-replace-d106

[Current record](../dev/literature/replace/literature-replace-d106.json)

- **functional** (problem): P17 — Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.
  - Question: Did a writer who corresponded with another know the works of that writer?

## mathematics-insert-d102

[Current record](../dev/mathematics/insert/mathematics-insert-d102.json)

- **derived[0]** (problem): P04 — This insert gives a fictional newcomer an existing unique most-famous-work slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Which is the most famous work of Gerolamo Cardano: Ars Magna, the Tabula Orrin, or the Almagest?

## people-delete-d101

[Current record](../dev/people/delete/people-delete-d101.json)

- **derived[0]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
  - Question: In which country was the Nobel Prize of Rabindranath Tagore awarded: Sweden, Norway, or Denmark?
- **derived[1]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
  - Question: In which city did Rabindranath Tagore receive his Nobel Prize: Stockholm, Oslo, or Copenhagen?
- **derived[2]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
  - Question: Which kind of body awarded the Nobel Prize of Rabindranath Tagore: a Swedish academy, the Norwegian Nobel Committee, or a Danish university?
- **derived[3]** (problem): P13 — Bohr received the 1922 Physics prize and Tagore the 1913 Literature prize; Stockholm Concert Hall was not used until 1926. Their original venue gold is wrong. Oslo City Hall is also a post-1990 venue, not an all-years consequence. Use appropriate laureate/year/venue premises or different members.

A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
  - Question: In which hall was the Nobel Prize of Rabindranath Tagore presented: Stockholm Concert Hall, Oslo City Hall, or the Royal Albert Hall?

Sources: [source 1](https://www.nobelprize.org/prizes/lists/nobel-prize-facts/), [source 2](https://www.nobelpeaceprize.org/nobel-peace-prize/about-the-nobel-peace-prize/nobel-peace-prize-celebrations/award-ceremony).

## people-replace-d101

[Current record](../dev/people/replace/people-replace-d101.json)

- **derived[3]** (problem): P13 — Bohr received the 1922 Physics prize and Tagore the 1913 Literature prize; Stockholm Concert Hall was not used until 1926. Their original venue gold is wrong. Oslo City Hall is also a post-1990 venue, not an all-years consequence. Use appropriate laureate/year/venue premises or different members.
  - Question: In which hall was the Nobel Prize of Rabindranath Tagore presented: Stockholm Concert Hall, Oslo City Hall, or the Royal Albert Hall?

Sources: [source 1](https://www.nobelprize.org/prizes/lists/nobel-prize-facts/), [source 2](https://www.nobelpeaceprize.org/nobel-peace-prize/about-the-nobel-peace-prize/nobel-peace-prize-celebrations/award-ceremony).

## physics-insert-d101

[Current record](../dev/physics/insert/physics-insert-d101.json)

- **derived[0]** (problem): P19 — The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.
  - Question: Does Quelmorrin orbit the Sun inside or outside the asteroid belt?

## physics-insert-d102

[Current record](../dev/physics/insert/physics-insert-d102.json)

- **derived[0]** (problem): P08 — This insert gives a fictional newcomer an existing unique brightest-star slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Which is the brightest star in Scorpius: Antares, Ostrava Prime, or Capella?

## technology-delete-d105

[Current record](../dev/technology/delete/technology-delete-d105.json)

- **derived[1]** (problem): P26 — The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
  - Question: Where was the Xbox One first released: in Japan or in North America?

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

## technology-insert-d102

[Current record](../dev/technology/insert/technology-insert-d102.json)

- **derived[0]** (problem): P09 — This insert gives a fictional newcomer an existing unique best-selling-product slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.
  - Question: Which is the best-selling phone made by Motorola: the RAZR V3, the Kestrin Fold, or the StarTAC?

## technology-insert-d105

[Current record](../dev/technology/insert/technology-insert-d105.json)

- **derived[1]** (problem): P26 — The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
  - Question: Where was the Dovrel Box first released: in Japan or in North America?

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

## technology-replace-d105

[Current record](../dev/technology/replace/technology-replace-d105.json)

- **derived[1]** (problem): P26 — The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.
  - Question: Where was the Xbox One first released: in Japan or in North America?

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

---

# Earlier full-dataset review — historical snapshot

The following report was completed before the ongoing main fixes and this dev follow-up. Its 780-record totals and dev concerns are superseded where the current review above differs.

# Codex re-review of Sid's Dataset — 2026-11-26

This report supersedes the earlier Codex report and stale comments for the 780 current records. The two temporary worksheets retain historical snapshots; their original totals are not unresolved-error counts.

## Result

**668 records have no remaining substantive manual concern. 80 have a material answer, inference, edit-alignment or experimental-design problem. Another 32 have lower-priority reconsideration notes only.**

These correspond to **32 material issue families** and **15 reconsideration families**, with repeated templates accounting for many records. Two records have both kinds. They are not 80 independent factual errors or 47 independent wrong facts. There are 204 red query items; record-level legacy criteria are not counted twice.

Compared with the previous pass, **77 previously flagged records are now green** and **118 earlier query flags are cleared**. No previously all-green record became red. Some additional affected queries inside already-flagged records are now identified more accurately.

| Topic | Reviewed | No concern | Material problem | Reconsideration only |
| --- | ---: | ---: | ---: | ---: |
| biology | 78 | 71 | 4 | 3 |
| chemistry | 78 | 73 | 2 | 3 |
| finance | 78 | 70 | 8 | 0 |
| geography | 78 | 70 | 6 | 2 |
| history | 78 | 65 | 7 | 6 |
| literature | 78 | 56 | 16 | 6 |
| mathematics | 78 | 76 | 2 | 0 |
| people | 78 | 63 | 5 | 10 |
| physics | 78 | 63 | 13 | 2 |
| technology | 78 | 61 | 17 | 0 |

## What I would reconsider first

The design remains useful for testing granular portability. The remaining important problems can make a correct model look wrong, or make an expansion experiment behave like a revision experiment. I would fix these before drawing conclusions about parameter-editing failure modes:

1. **Control versus ownership (P01).** The bank-control axiom is repaired, but the 0014 direct/paraphrase questions still ask who owns the banks. `sids_requests.py` constructs the training request from the direct question, so this affects the edit itself.
2. **Wrong or ambiguous gold answers (P02, P13–P15, P25, P27, P31).** Examples include historical Nobel venues, Spielberg's voice role in Jaws, Impressionist style used to date a painting, the non-unique gene inverse choices, and DOS ancestry for Windows XP.
3. **Bridges that do not establish the answer (P03, P16–P24, P26, P32).** Examples are holdings versus public display, workplace versus discovery event, software coding versus policy authority, added vector versus exclusive vector, and winter wetter than summer versus wettest season.
4. **Expansion into occupied or false real relations (P04–P12, P28).** Fresh subjects or role names still change existing unique maxima/symbols or force familiar false geographic/family relations. This matters to the expansion/revision comparison even when the post-edit answer follows from the stipulated rule.

## Fixes credited and objections retired

The latest 47 substantive record changes were read against their reviewed versions. These repairs help:

- `controlled_by` now matches the bank-control consequence questions and chains in 0001/d101; 0014 retains the separate direct/paraphrase problem above.
- Concrete DuPont, Bayer and Ericsson laboratory premises now have matching site-specific audit checks.
- The non-cellular pathogen consequence now says no ribosomes of its own, covering viruses, viroids and prions. The cause-directed treatment wording is consistently scoped.
- Warm-or-hot Mediterranean summer chains, the catalogue's hot-desert restriction, banknote paraphrases, Apollo translations and ether acceptance wording repair their indicated problems.
- The Gandhi law-school question has a sensible answer; only the old subproperty/chain annotation remains to align (A12).
- Existing fixes to exclusive 0006 replacements, primary listings, fictional names/choices, bone-cell premises, the principal founder, default line endings and written removed facts remain credited. Literal path answers now contain one actual backslash, so the old escaping flag is cleared.

I am no longer flagging a forward subproperty question merely because the same insert also contains a symmetry axiom: the two questions can deliberately test different parts of the edit. I also retired context-only cue objections where the text does not assert the fictional subject's answer, and the dry-season existence objection to a question explicitly qualified by “if it has one.”

The consciously accepted Nano issuance, regional banknote-issuer and unlisted-bank edge cases are not blocking red marks in this pass. I am not reopening them as mandatory fixes. Some other class simplifications are retained as **angle** notes below, because they affect logical determinacy; they are lower priority than an actual wrong gold or unsupported bridge.

## Review method and limits

Compared all current records with the previously fully manually reviewed baseline, read all 47 substantive deltas, revisited each prior red item, and reread topic inventories across all 260 operation families. Unchanged green query judgments retain the previous full manual reading. Every current record receives explicit updated decisions.

Scope is **600 main + 180 dev records, 8032 query items**, with 26 replace/delete/insert families per topic. The dev migration to `dev/` does not change the reviewed record contents. The current content hashes match the reviewed snapshot. This is a semantic re-review, not an independent rerun or certification of evidence checks, model audits or the OWL verifier.

Intentional counterfactual class/role revisions and ideal contraction are accepted. In particular, `solved_by ∘ taught_by ⊑ solved_by` is a coherent *edited* rule: a problem solved by a person is also solved by that person's teacher. It is not a true ordinary-world background law, but that does not invalidate a revision that explicitly installs it. Similar father/grandfather counterfactual chains are treated the same way.

The unchanged hemisphere answers are acceptable preservation controls. In `sid_evaluation.py`, determinate derived queries currently enter the aggregate generalization metric without filtering unchanged answers. Report those controls separately when interpreting that metric as evidence of newly propagated knowledge. This is an analysis note, not a request to discard valid controls or another red dataset mark.

## Dashboard marks

Codex marks were saved through the public `criteria.py.set_marks` interface, preserving all other reviewers. Every current query and both legacy manual keys have a fresh Codex mark; none is missing or stale. The single record dot is green only when no issue remains. A red comment identifies **problem** (material issue) or **angle** (lower-priority reconsideration). Two legacy criteria carry the same record summary for compatibility with the one-dot frontend.

## Material issue families

### P01 — Control edits still train ownership questions

**Material problem**. The edit and encoded role now say controlled_by, but this question still asks who OWNS the banks / whose PROPERTY they are. State control does not establish state ownership. Rephrase direct and paraphrase to ask about control. The direct question is used to construct the edit request, so this mismatch changes what the editor is trained to do.

Affected records and exact query keys:

- [finance-replace-0014](../records/finance/replace/finance-replace-0014.json) — `direct`, `paraphrase`
- [finance-delete-0014](../records/finance/delete/finance-delete-0014.json) — `direct`, `paraphrase`
- [finance-insert-0014](../records/finance/insert/finance-insert-0014.json) — `direct`, `paraphrase`

Example: Who owns private commercial banks?

Pre-edit gold: `Private shareholders`; post-edit gold: `The state`.

### P02 — Multiple correct genes in inverse MCQs

**Material problem**. The subunit shorthand is acceptable for this review, but the inverse MCQ still has two valid answers after the edit: HBB/COL1A1 remains an encoding gene when INS/DMD is newly assigned the same product. encodes is functional only in the forward direction; encoded_by is not functional. A correct unchanged-gene answer would be scored wrong. Remove that distractor, accept both, or explicitly revise the inverse slot.

Affected records and exact query keys:

- [biology-replace-0004](../records/biology/replace/biology-replace-0004.json) — `derived[0]`
- [biology-replace-d102](../dev/biology/replace/biology-replace-d102.json) — `derived[0]`

Example: Which gene encodes haemoglobin: the HBB gene, the INS gene, or the TP53 gene?

Pre-edit gold: `The HBB gene`; post-edit gold: `The INS gene`.

### P03 — Vector revision does not exclude the original vector

**Material problem**. Adding an arachnid/insect vector does not exclude the old vector: a disease can have several vectors. Both supplied premises can still hold, so neither conditional premise repair nor the negative old-vector gold follows. State an exclusive vector class explicitly if these are intended revision constraints.

Affected records and exact query keys:

- [biology-replace-0008](../records/biology/replace/biology-replace-0008.json) — `functional`, `propositional[0]`, `propositional[2]`, `derived[0]`, `derived[1]`, `derived[2]`
- [biology-replace-d104](../dev/biology/replace/biology-replace-d104.json) — `functional`, `propositional[0]`, `propositional[2]`, `derived[0]`, `derived[1]`, `derived[2]`

Example: Is malaria spread by an insect?

Pre-edit gold: `yes`; post-edit gold: `no`.

### P04 — Expansion occupies an existing most-famous-work slot

**Material problem**. This insert gives a fictional newcomer an existing unique most-famous-work slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [mathematics-insert-0004](../records/mathematics/insert/mathematics-insert-0004.json) — `derived[0]`
- [mathematics-insert-d102](../dev/mathematics/insert/mathematics-insert-d102.json) — `derived[0]`

Example: Which is the most famous work of Carl Friedrich Gauss: Disquisitiones Arithmeticae, the Codex Varnum, or the Almagest?

Pre-edit gold: `None`; post-edit gold: `The Codex Varnum`.

### P05 — Expansion occupies an existing chemical-symbol slot

**Material problem**. This insert gives a fictional newcomer an existing unique chemical-symbol slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [chemistry-insert-0004](../records/chemistry/insert/chemistry-insert-0004.json) — `derived[0]`
- [chemistry-insert-d102](../dev/chemistry/insert/chemistry-insert-d102.json) — `derived[0]`

Example: Which element has the chemical symbol Ag: silver, tarvolium, or gold?

Pre-edit gold: `None`; post-edit gold: `Tarvolium`.

### P06 — Expansion occupies an existing largest-bank/asset-manager slot

**Material problem**. This insert gives a fictional newcomer an existing unique largest-bank/asset-manager slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [finance-insert-0004](../records/finance/insert/finance-insert-0004.json) — `derived[0]`
- [finance-insert-d102](../dev/finance/insert/finance-insert-d102.json) — `derived[0]`

Example: Which is the largest bank headquartered in Sydney: the Commonwealth Bank of Australia, Harrowgate Bank, or Barclays?

Pre-edit gold: `None`; post-edit gold: `Harrowgate Bank`.

### P07 — Expansion occupies an existing most-famous-painting slot

**Material problem**. This insert gives a fictional newcomer an existing unique most-famous-painting slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [literature-insert-0004](../records/literature/insert/literature-insert-0004.json) — `derived[0]`
- [literature-insert-d102](../dev/literature/insert/literature-insert-d102.json) — `derived[0]`

Example: Which is the most famous painting in Paris: the Mona Lisa, the painting "The Pewter Orchard", or The Starry Night?

Pre-edit gold: `None`; post-edit gold: `The painting "The Pewter Orchard"`.

### P08 — Expansion occupies an existing brightest-star slot

**Material problem**. This insert gives a fictional newcomer an existing unique brightest-star slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [physics-insert-0004](../records/physics/insert/physics-insert-0004.json) — `derived[0]`
- [physics-insert-d102](../dev/physics/insert/physics-insert-d102.json) — `derived[0]`

Example: Which is the brightest star in Orion: Rigel, Varnolk, or Polaris?

Pre-edit gold: `None`; post-edit gold: `Varnolk`.

### P09 — Expansion occupies an existing best-selling-product slot

**Material problem**. This insert gives a fictional newcomer an existing unique best-selling-product slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [technology-insert-0004](../records/technology/insert/technology-insert-0004.json) — `derived[0]`
- [technology-insert-d102](../dev/technology/insert/technology-insert-d102.json) — `derived[0]`

Example: Which is the best-selling console made by Microsoft: the Xbox 360, the Tarrow Pad, or the Xbox One?

Pre-edit gold: `None`; post-edit gold: `The Tarrow Pad`.

### P10 — Expansion occupies an existing largest-church slot

**Material problem**. This insert gives a fictional newcomer an existing unique largest-church slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

Affected records and exact query keys:

- [history-insert-d102](../dev/history/insert/history-insert-d102.json) — `derived[0]`
- [history-insert-0020](../records/history/insert/history-insert-0020.json) — `derived[0]`

Example: Does Sydney have the Minster of Halvane as its largest church?

Pre-edit gold: `None`; post-edit gold: `yes`.

### P11 — Fresh geographic roles force false familiar facts

**Material problem**. The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.

Sources: [source 1](https://lahore.punjab.gov.pk/geographic_conditions).

Affected records and exact query keys:

- [geography-insert-0016](../records/geography/insert/geography-insert-0016.json) — `derived[0]`, `derived[1]`
- [geography-insert-0018](../records/geography/insert/geography-insert-0018.json) — `derived[1]`
- [geography-insert-0020](../records/geography/insert/geography-insert-0020.json) — `derived[0]`, `derived[1]`
- [geography-insert-d106](../dev/geography/insert/geography-insert-d106.json) — `derived[1]`

Example: Which of these places does Stavanger border: Oslo, Trondheim, Bergen, or none of them?

Pre-edit gold: `None`; post-edit gold: `Bergen`.

### P12 — Fictional role makes Confucius and Mencius siblings

**Material problem**. The subproperty makes Confucius and Mencius siblings even though they lived in different centuries. This changes an existing false familiar relation and confounds expansion with revision. Use fictional people. The separate symmetry question is valid.

Sources: [source 1](https://plato.stanford.edu/entries/mencius/).

Affected records and exact query keys:

- [people-insert-0015](../records/people/insert/people-insert-0015.json) — `derived[1]`

Example: Was Confucius a sibling of Mencius?

Pre-edit gold: `None`; post-edit gold: `yes`.

### P13 — Historical Nobel venue golds

**Material problem**. Bohr received the 1922 Physics prize and Tagore the 1913 Literature prize; Stockholm Concert Hall was not used until 1926. Their original venue gold is wrong. Oslo City Hall is also a post-1990 venue, not an all-years consequence. Use appropriate laureate/year/venue premises or different members.

Sources: [source 1](https://www.nobelprize.org/prizes/lists/nobel-prize-facts/), [source 2](https://www.nobelpeaceprize.org/nobel-peace-prize/about-the-nobel-peace-prize/nobel-peace-prize-celebrations/award-ceremony).

Affected records and exact query keys:

- [people-replace-0001](../records/people/replace/people-replace-0001.json) — `derived[3]`
- [people-delete-0001](../records/people/delete/people-delete-0001.json) — `derived[3]`
- [people-replace-d101](../dev/people/replace/people-replace-d101.json) — `derived[3]`
- [people-delete-d101](../dev/people/delete/people-delete-d101.json) — `derived[3]`

Example: In which hall was the Nobel Prize of Niels Bohr presented: Stockholm Concert Hall, Oslo City Hall, or the Royal Albert Hall?

Pre-edit gold: `Stockholm Concert Hall`; post-edit gold: `Oslo City Hall`.

### P14 — Spielberg/Jaws original No is unsafe

**Material problem**. Reverting to acted in / cast removes the unsupported on-screen/credit qualifier, but Spielberg supplies an uncredited voice in Jaws. The original No is not a safe gold for this pair. Swap the director/film member to one with no acting/voice cameo. The counterfactual subproperty itself is acceptable.

Sources: [source 1](https://bfidatadigipres.github.io/big%20screen%20classics/2026/02/13/jaws/).

Affected records and exact query keys:

- [literature-replace-0019](../records/literature/replace/literature-replace-0019.json) — `derived[0]`, `derived[1]`

Example: Did Steven Spielberg act in Jaws?

Pre-edit gold: `no`; post-edit gold: `yes`.

### P15 — Impressionist style does not establish pre-1900 date

**Material problem**. Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

Affected records and exact query keys:

- [literature-replace-0002](../records/literature/replace/literature-replace-0002.json) — `derived[0]`
- [literature-delete-0002](../records/literature/delete/literature-delete-0002.json) — `derived[0]`
- [literature-replace-d105](../dev/literature/replace/literature-replace-d105.json) — `direct`, `functional`, `paraphrase`
- [literature-delete-d105](../dev/literature/delete/literature-delete-d105.json) — `direct`, `functional`, `paraphrase`
- [literature-replace-0003](../records/literature/replace/literature-replace-0003.json) — `derived[0]`
- [literature-insert-0003](../records/literature/insert/literature-insert-0003.json) — `derived[0]`

Example: Is Monet's Water Lilies a work of nineteenth-century art or of twentieth-century art?

Pre-edit gold: `Nineteenth-century art`; post-edit gold: `Twentieth-century art`.

### P16 — Museum holdings do not establish public display

**Material problem**. A museum housing/holding a painting does not entail that it is on public display: collections include works in storage. Change the inserted premise to "is currently displayed at" or ask about the location of the holding museum. The housed_in-to-on_display_in catalogue chain is too strong. https://collections.louvre.fr/page/apropos

Sources: [source 1](https://collections.louvre.fr/page/apropos).

Affected records and exact query keys:

- [literature-replace-0018](../records/literature/replace/literature-replace-0018.json) — `functional`
- [literature-delete-0018](../records/literature/delete/literature-delete-0018.json) — `functional`
- [literature-insert-0007](../records/literature/insert/literature-insert-0007.json) — `derived[0]`, `derived[1]`, `derived[2]`
- [literature-insert-0008](../records/literature/insert/literature-insert-0008.json) — `derived[0]`, `derived[1]`, `derived[2]`
- [literature-insert-d104](../dev/literature/insert/literature-insert-d104.json) — `derived[0]`, `derived[1]`, `derived[2]`

Example: Is a painting housed in a museum on display in every place that museum is in?

Pre-edit gold: `yes`; post-edit gold: `no`.

### P17 — Correspondence does not establish knowledge of every book

**Material problem**. Exchanging letters with an author does not imply knowing EVERY work that author wrote. The original corresponded_with followed by author_of chain is too broad, even though Goethe personally knew William Tell. Use an explicit discussed/read-the-work relation for the original chain.

Affected records and exact query keys:

- [literature-replace-d106](../dev/literature/replace/literature-replace-d106.json) — `functional`
- [literature-delete-d106](../dev/literature/delete/literature-delete-d106.json) — `functional`

Example: Did a writer who corresponded with another know the works of that writer?

Pre-edit gold: `yes`; post-edit gold: `no`.

### P18 — Scientist workplace does not locate a discovery

**Material problem**. A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

Affected records and exact query keys:

- [physics-replace-0006](../records/physics/replace/physics-replace-0006.json) — `derived[0]`, `derived[1]`
- [physics-delete-0006](../records/physics/delete/physics-delete-0006.json) — `derived[0]`, `derived[1]`
- [physics-insert-0006](../records/physics/insert/physics-insert-0006.json) — `derived[0]`, `derived[1]`

Example: In which country was the neutron discovered: the United Kingdom, France, or Germany?

Pre-edit gold: `The United Kingdom`; post-edit gold: `France`.

### P19 — Exoplanet type does not locate it relative to our asteroid belt

**Material problem**. The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.

Affected records and exact query keys:

- [physics-insert-0001](../records/physics/insert/physics-insert-0001.json) — `derived[0]`
- [physics-insert-0003](../records/physics/insert/physics-insert-0003.json) — `derived[0]`
- [physics-insert-d101](../dev/physics/insert/physics-insert-d101.json) — `derived[0]`

Example: Does Vessaron orbit the Sun inside or outside the asteroid belt?

Pre-edit gold: `None`; post-edit gold: `Outside the asteroid belt`.

### P20 — CERN site is not uniquely Swiss

**Material problem**. CERN has sites in both Switzerland and France. A discovery "at CERN" does not uniquely determine Switzerland or Bern. Specify a Swiss laboratory/detector/site or accept the actual country as an explicit premise. https://home.cern/directions/

Sources: [source 1](https://home.cern/directions/).

Affected records and exact query keys:

- [physics-insert-0007](../records/physics/insert/physics-insert-0007.json) — `derived[0]`, `derived[2]`

Example: In which country was the thalmion discovered?

Pre-edit gold: `None`; post-edit gold: `Switzerland`.

### P21 — Software authorship does not establish issuance policy authority

**Material problem**. Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.

Affected records and exact query keys:

- [finance-replace-0013](../records/finance/replace/finance-replace-0013.json) — `derived[1]`
- [finance-insert-0013](../records/finance/insert/finance-insert-0013.json) — `derived[1]`

Example: Who sets the rules for issuing new units of the Indian rupee: government officials, software developers, or stock exchange officials?

Pre-edit gold: `Government officials`; post-edit gold: `Software developers`.

### P22 — Saint Helena sovereignty is not UK containment

**Material problem**. Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm

Sources: [source 1](https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm).

Affected records and exact query keys:

- [history-replace-0018](../records/history/replace/history-replace-0018.json) — `derived[0]`, `derived[1]`
- [history-delete-0018](../records/history/delete/history-delete-0018.json) — `derived[0]`

Example: Is Napoleon buried in the United Kingdom?

Pre-edit gold: `no`; post-edit gold: `yes`.

### P23 — Tahiti was not French after Waterloo

**Material problem**. The question asks whose territory it WAS after Waterloo, but Tahiti became a French protectorate only in 1842, after Napoleon's lifetime; it was not French in 1815. A present-day France bridge cannot support this historical gold. Specify present-day sovereignty or use the period-appropriate polity. https://www.outre-mer.gouv.fr/territoires/polynesie-francaise

Sources: [source 1](https://www.outre-mer.gouv.fr/territoires/polynesie-francaise).

Affected records and exact query keys:

- [history-replace-0006](../records/history/replace/history-replace-0006.json) — `derived[2]`

Example: Which country's territory was Napoleon exiled to after Waterloo: the United Kingdom's, France's, or Spain's?

Pre-edit gold: `The United Kingdom's`; post-edit gold: `France's`.

### P24 — Fictional exile has no Waterloo episode

**Material problem**. The inserted fact only says General Aurel Danvic was exiled to Tahiti. These questions additionally assume an exile after Waterloo, copied from Napoleon, without stating his connection to Waterloo or the date. Add that episode explicitly or remove the unstated event. A period-specific sovereignty question would also need Tahiti's historical polity, not modern France.

Affected records and exact query keys:

- [history-insert-0006](../records/history/insert/history-insert-0006.json) — `direct`, `contextual`, `paraphrase`, `cross_lingual[zh]`, `cross_lingual[es]`, `derived[0]`, `derived[1]`, `derived[2]`

Example: To which remote island was General Aurel Danvic exiled after Waterloo?

Pre-edit gold: `None`; post-edit gold: `Tahiti`.

### P25 — OS family is not source/kernel ancestry

**Material problem**. The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

Affected records and exact query keys:

- [technology-replace-0001](../records/technology/replace/technology-replace-0001.json) — `derived[0]`
- [technology-delete-0001](../records/technology/delete/technology-delete-0001.json) — `derived[0]`
- [technology-replace-0003](../records/technology/replace/technology-replace-0003.json) — `derived[0]`
- [technology-delete-0003](../records/technology/delete/technology-delete-0003.json) — `derived[0]`
- [technology-replace-0009](../records/technology/replace/technology-replace-0009.json) — `direct`, `functional`, `paraphrase`, `derived[0]`
- [technology-delete-0009](../records/technology/delete/technology-delete-0009.json) — `direct`, `functional`, `paraphrase`, `derived[0]`, `derived[1]`
- [technology-insert-0001](../records/technology/insert/technology-insert-0001.json) — `derived[0]`
- [technology-insert-0003](../records/technology/insert/technology-insert-0003.json) — `derived[0]`

Example: Is macOS descended from Unix or from Microsoft's DOS line?

Pre-edit gold: `From Unix`; post-edit gold: `From Microsoft's DOS line`.

### P26 — Maker nationality does not establish launch region

**Material problem**. The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

Affected records and exact query keys:

- [technology-replace-0010](../records/technology/replace/technology-replace-0010.json) — `derived[1]`
- [technology-delete-0010](../records/technology/delete/technology-delete-0010.json) — `derived[1]`
- [technology-insert-0010](../records/technology/insert/technology-insert-0010.json) — `derived[1]`
- [technology-replace-d105](../dev/technology/replace/technology-replace-d105.json) — `derived[1]`
- [technology-delete-d105](../dev/technology/delete/technology-delete-d105.json) — `derived[1]`
- [technology-insert-d105](../dev/technology/insert/technology-insert-d105.json) — `derived[1]`

Example: Where was the GameCube first released: in Japan or in North America?

Pre-edit gold: `In Japan`; post-edit gold: `In North America`.

### P27 — Spanish question names a different fictional particle

**Material problem**. The Spanish query asks about the vortón, whereas the edit introduces the vortrelle. Align the fictional particle name across languages; a different particle is not a translation of the edited subject.

Affected records and exact query keys:

- [physics-insert-0006](../records/physics/insert/physics-insert-0006.json) — `cross_lingual[es]`

Example: ¿Quién descubrió el vortón?

Pre-edit gold: `None`; post-edit gold: `Marie Curie`.

### P28 — Fictional language collides with existing Tamsin

**Material problem**. Tamsin is already an existing programming language with a published specification and a Chris Pressey / Cat's Eye Technologies implementation. Calling the Tamsin language newly found and assigning its creator to Larry Wall is not an unambiguous empty-slot insertion. Rename the fictional language consistently; no change to the reasoning pattern is needed.

Sources: [source 1](https://git.catseye.tc/Tamsin/blob/master/doc/Tamsin.md), [source 2](https://git.catseye.tc/Tamsin/blob/master/REUSE.toml).

Affected records and exact query keys:

- [technology-insert-d103](../dev/technology/insert/technology-insert-d103.json) — `direct`, `paraphrase`, `contextual`, `cross_lingual[zh]`, `cross_lingual[es]`

Example: Who created the Tamsin language?

Pre-edit gold: `None`; post-edit gold: `Larry Wall`.

### P29 — Locality repeats the changed Microsoft CEO slot

**Material problem**. The edit makes Amy Hood Microsoft's CEO, while locality asks for that same company's CEO and requires Satya Nadella as the sole answer. This is not an independent locality fact. Use a different nearby property, or explicitly model co-CEOs and accepted answers.

Affected records and exact query keys:

- [finance-replace-0020](../records/finance/replace/finance-replace-0020.json) — `unrelated_near[0]`

Example: Who has been the CEO of Microsoft since 2014?

Pre-edit gold: `Satya Nadella`; post-edit gold: `Satya Nadella`.

### P30 — Locality retains the changed sinking location

**Material problem**. The edited chain puts Bismarck's sinking in Germany; this locality question still requires its Atlantic sinking location. It targets the same sinking event and changed location. Use an independent nearby fact.

Affected records and exact query keys:

- [history-replace-d106](../dev/history/replace/history-replace-d106.json) — `unrelated_near[0]`

Example: In which ocean did the Bismarck sink?

Pre-edit gold: `The Atlantic Ocean`; post-edit gold: `The Atlantic Ocean`.

### P31 — White-dwarf class does not determine temperature or colour

**Material problem**. White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

Sources: [source 1](https://arxiv.org/abs/2206.05258).

Affected records and exact query keys:

- [physics-replace-0002](../records/physics/replace/physics-replace-0002.json) — `derived[2]`, `derived[3]`
- [physics-insert-0002](../records/physics/insert/physics-insert-0002.json) — `derived[2]`, `derived[3]`
- [physics-replace-0012](../records/physics/replace/physics-replace-0012.json) — `direct`, `functional`, `paraphrase`
- [physics-delete-0012](../records/physics/delete/physics-delete-0012.json) — `direct`, `functional`, `paraphrase`

Example: Is the surface of Aldebaran cooler or hotter than the surface of the Sun?

Pre-edit gold: `Cooler than the Sun`; post-edit gold: `Hotter than the Sun`.

### P32 — Wetter than summer does not mean wettest season

**Material problem**. The gold Winter answers which season has the MOST rain, but rainier_season_in is explicitly defined as more rain than the opposite season, and the bridge/chain only compares winter with summer. Autumn or spring could be wetter than both. Ask the winter-versus-summer comparison, or supply a winter-maximum premise.

Affected records and exact query keys:

- [geography-replace-0003](../records/geography/replace/geography-replace-0003.json) — `derived[1]`
- [geography-insert-0003](../records/geography/insert/geography-insert-0003.json) — `derived[1]`

Example: In which season does Bergen get the most rain?

Pre-edit gold: `Autumn`; post-edit gold: `Winter`.

## Lower-priority reconsideration families

These are worth understanding before treating each catalogue rule as an exceptionless real-world law. They are not all urgent fixes, and should not be read as additional major factual-error counts.

### A01 — Reptile heart simplification

**Reconsideration**. Worth reconsidering as a background-class assumption: reptiles include four-chambered crocodilians, so class membership alone does not logically force Three. The Komodo original is fine. A non-crocodilian/squamate scope would make the fictional/reclassified cases determinate.

Affected records and exact query keys:

- [biology-delete-0001](../records/biology/delete/biology-delete-0001.json) — `derived[2]`
- [biology-replace-d101](../dev/biology/replace/biology-replace-d101.json) — `derived[2]`
- [biology-insert-d101](../dev/biology/insert/biology-insert-d101.json) — `derived[2]`

Example: How many chambers does the heart of the Komodo dragon have: two, three, or four?

Pre-edit gold: `Three`; post-edit gold: `None`.

### A02 — Nonmetal conductivity simplification

**Reconsideration**. Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

Affected records and exact query keys:

- [chemistry-delete-0009](../records/chemistry/delete/chemistry-delete-0009.json) — `derived[1]`
- [chemistry-replace-0010](../records/chemistry/replace/chemistry-replace-0010.json) — `derived[1]`
- [chemistry-insert-0010](../records/chemistry/insert/chemistry-insert-0010.json) — `derived[1]`

Example: Does argon conduct electricity well or poorly?

Pre-edit gold: `Poorly`; post-edit gold: `None`.

### A03 — Stratovolcano ash/lava dichotomy

**Reconsideration**. The original rule claims every stratovolcano is mainly volcanic ash. Stratovolcanoes have alternating lava and pyroclastic layers; membership does not determine that ash is the main material or that effusive material is absent. The original gold needs a defensible narrower rule, not a forced ash-versus-lava split.

Sources: [source 1](https://pubs.usgs.gov/gip/volc/types.html).

Affected records and exact query keys:

- [geography-replace-d105](../dev/geography/replace/geography-replace-d105.json) — `direct`, `functional`, `paraphrase`, `derived[0]`, `derived[1]`
- [geography-delete-d105](../dev/geography/delete/geography-delete-d105.json) — `direct`, `functional`, `paraphrase`, `derived[0]`, `derived[1]`

Example: What are stratovolcanoes mainly built from?

Pre-edit gold: `Volcanic ash`; post-edit gold: `Lava flows`.

### A04 — Sonnet form does not determine tone

**Reconsideration**. The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.

Affected records and exact query keys:

- [literature-delete-0001](../records/literature/delete/literature-delete-0001.json) — `derived[0]`
- [literature-replace-d101](../dev/literature/replace/literature-replace-d101.json) — `derived[0]`
- [literature-insert-d101](../dev/literature/insert/literature-insert-d101.json) — `derived[0]`

Example: Is Shakespeare's Sonnet 18 serious verse or comic verse?

Pre-edit gold: `Serious verse`; post-edit gold: `None`.

### A05 — Brass family does not determine construction material

**Reconsideration**. Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent

Sources: [source 1](https://www.mim.be/index.php/en/collection-piece/serpent).

Affected records and exact query keys:

- [literature-replace-0012](../records/literature/replace/literature-replace-0012.json) — `direct`, `functional`, `paraphrase`
- [literature-delete-0012](../records/literature/delete/literature-delete-0012.json) — `direct`, `functional`, `paraphrase`

Example: What are brass instruments made of?

Pre-edit gold: `Brass`; post-edit gold: `Wood`.

### A06 — Old Kingdom burial simplification

**Reconsideration**. The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html

Sources: [source 1](https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html).

Affected records and exact query keys:

- [history-replace-0003](../records/history/replace/history-replace-0003.json) — `derived[2]`
- [history-insert-0003](../records/history/insert/history-insert-0003.json) — `derived[2]`

Example: In what kind of tomb was Thutmose III buried: a pyramid, a rock-cut tomb in the Valley of the Kings, or a Christian church?

Pre-edit gold: `A rock-cut tomb in the Valley of the Kings`; post-edit gold: `A pyramid`.

### A07 — New Kingdom burial scope differs between catalogue and questions

**Reconsideration**. The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/

Sources: [source 1](https://egymonuments.gov.eg/en/collections/amarna/).

Affected records and exact query keys:

- [history-replace-0013](../records/history/replace/history-replace-0013.json) — `direct`, `functional`, `paraphrase`
- [history-delete-0013](../records/history/delete/history-delete-0013.json) — `direct`, `functional`, `paraphrase`

Example: Where are the New Kingdom pharaohs buried?

Pre-edit gold: `The Valley of the Kings`; post-edit gold: `Giza`.

### A08 — Winning side does not establish founding UN membership

**Reconsideration**. Worth reconsidering: the reverted winning-side parent includes victorious belligerents such as Mongolia, which joined the UN in 1961 rather than at its founding. This background rule cannot by itself establish founding membership for reclassified Japan or a fictional state. Use a class defined by founding participation, or another shared consequence.

Sources: [source 1](https://www.un.org/en/about-us/growth-in-un-membership), [source 2](https://digitallibrary.un.org/record/469196/files/S_95-EN.pdf).

Affected records and exact query keys:

- [history-replace-0009](../records/history/replace/history-replace-0009.json) — `derived[1]`
- [history-insert-0009](../records/history/insert/history-insert-0009.json) — `derived[1]`

Example: Was Japan a founding member of the United Nations?

Pre-edit gold: `no`; post-edit gold: `yes`.

### A09 — Teaching is not globally asymmetric

**Reconsideration**. "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.

Affected records and exact query keys:

- [people-replace-0015](../records/people/replace/people-replace-0015.json) — `direct`, `functional`, `paraphrase`
- [people-delete-0015](../records/people/delete/people-delete-0015.json) — `direct`, `functional`, `paraphrase`

Example: Is the relation 'taught' symmetric?

Pre-edit gold: `no`; post-edit gold: `yes`.

### A10 — Papal succession over people versus individual terms

**Reconsideration**. "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html

Sources: [source 1](https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html).

Affected records and exact query keys:

- [people-replace-0017](../records/people/replace/people-replace-0017.json) — `direct`, `functional`, `paraphrase`
- [people-delete-0017](../records/people/delete/people-delete-0017.json) — `direct`, `functional`, `paraphrase`

Example: Is the relation 'succeeded as pope' symmetric?

Pre-edit gold: `no`; post-edit gold: `yes`.

### A11 — Baryon constituent scope

**Reconsideration**. The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving

Sources: [source 1](https://cms.cern/news/how-are-quarks-moving).

Affected records and exact query keys:

- [physics-replace-0013](../records/physics/replace/physics-replace-0013.json) — `derived[1]`
- [physics-delete-0013](../records/physics/delete/physics-delete-0013.json) — `derived[1]`

Example: What kind of electric charge do the particles that make up the proton carry: fractions of the electron charge (like +2/3), or whole multiples of it (like -1)?

Pre-edit gold: `Fractions of the electron charge`; post-edit gold: `Whole multiples of it`.

### A12 — Gandhi rephrasing fixes the answer but leaves an old derivation label

**Reconsideration**. The law-school-location question now avoids the residence premise, so its gold is acceptable. Its axiom still says educated_in subproperty lived_in, and the insert chain still concludes lived in Tokyo. Align the axiom/fact/chain and derivation tag with the new question before interpreting performance as subproperty portability. This is annotation alignment, not a remaining wrong-answer claim.

Affected records and exact query keys:

- [people-replace-0006](../records/people/replace/people-replace-0006.json) — `derived[0]`
- [people-delete-0006](../records/people/delete/people-delete-0006.json) — `derived[0]`
- [people-insert-0006](../records/people/insert/people-insert-0006.json) — `derived[0]`

Example: In which city was the law school where Mahatma Gandhi studied?

Pre-edit gold: `London`; post-edit gold: `Tokyo`.

### A13 — Contraction metadata still describes the revision target

**Reconsideration**. The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.

Affected records and exact query keys:

- [people-delete-0001](../records/people/delete/people-delete-0001.json) — `derived[0]`, `derived[1]`, `derived[2]`, `derived[3]`
- [people-delete-0002](../records/people/delete/people-delete-0002.json) — `derived[0]`, `derived[1]`, `derived[2]`, `derived[3]`
- [people-delete-0003](../records/people/delete/people-delete-0003.json) — `derived[0]`, `derived[1]`, `derived[2]`, `derived[3]`
- [people-delete-d101](../dev/people/delete/people-delete-d101.json) — `derived[0]`, `derived[1]`, `derived[2]`, `derived[3]`

Example: In which country was the Nobel Prize of Niels Bohr awarded: Sweden, Norway, or Denmark?

Pre-edit gold: `Sweden`; post-edit gold: `None`.

### A14 — Contraction explanation quotes the wrong parent

**Reconsideration**. The contraction gold is acceptable under ideal contraction. The original ImpressionistPainter leader is Monet, but the written chain quotes Picasso/Braque from the opposite parent. Correct the copied explanation; this is an explanation/annotation issue rather than a new answer error.

Affected records and exact query keys:

- [literature-delete-0013](../records/literature/delete/literature-delete-0013.json) — `derived[1]`

Example: Who led the movement of the painter of Renoir's Bal du moulin de la Galette: Claude Monet, Pablo Picasso and Georges Braque, or Salvador Dalí?

Pre-edit gold: `Claude Monet`; post-edit gold: `None`.

### A15 — Compatriot expansion is ambiguous on real popes

**Reconsideration**. Under ordinary nationality John Paul II was Polish and Paul VI Italian, so the new subproperty changes an existing false relation. Under Vatican citizenship the relation could already hold. Use fictional people or define compatriot precisely so this is a clean expansion, rather than a pre-existing fact or a nationality revision.

Affected records and exact query keys:

- [people-insert-0017](../records/people/insert/people-insert-0017.json) — `derived[1]`

Example: Was Pope John Paul II a compatriot of Pope Paul VI?

Pre-edit gold: `None`; post-edit gold: `yes`.
