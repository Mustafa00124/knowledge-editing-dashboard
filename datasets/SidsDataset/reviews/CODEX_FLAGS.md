# Codex main-split follow-up — 2026-11-26

Rechecked the **57 previously material-flagged main records**, plus the **six other changed main records**. The latest dev-only review follows this main section. This follow-up changes review metadata only.

## Did the 57 get fixed?

**12 former material concerns are resolved; 45 remain.** Of the remaining 45, **43 have no relevant record change** and retain the earlier concern. Two are partial repairs: the vortrelle Spanish name is corrected while its discovery-location inference remains, and the Meyrin-site wording narrows CERN without yet establishing one country.

There is also **one newly introduced naming mismatch** outside the original 57: `biology-insert-0007` asks about the marl cat but edits/tests the marvessa.

Current main marks: **525 without concerns, 46 with a material concern, 29 with lower-priority notes only**. These are record counts, not independent factual errors. All current main query/manual marks are present and none is stale. The 537 records outside this focused follow-up retain the prior judgments; all changed main records were covered.

## Fixes credited

| Former concern | Records | Result |
| --- | --- | --- |
| Two correct haemoglobin-gene MCQ choices | biology replace 0004 | Fixed: unchanged encoding gene removed from the options; original answer is now None of them |
| Vector change does not exclude original vector | biology replace 0008 | Fixed: edit and original now explicitly state only the indicated animal-vector class |
| Ownership questions on control edits | finance replace/delete/insert 0014 | Material mismatch fixed; copied owner wording in one written chain remains an angle only |
| Locality repeats Microsoft CEO slot | finance replace 0020 | Fixed: now asks headquarters state |
| Historical Tahiti sovereignty | history replace 0006 | Fixed: now asks which country the island belongs to today |
| Fictional exile assumes Waterloo | history insert 0006 | Fixed: unrelated Waterloo episode removed |
| Museum holdings imply display | literature replace/delete 0018, insert 0007/0008 | Fixed: statement, premises and catalogue now explicitly mean displayed on show |

Nine of these records are now fully green:

- `biology-replace-0004`
- `biology-replace-0008`
- `finance-replace-0020`
- `history-insert-0006`
- `history-replace-0006`
- `literature-delete-0018`
- `literature-insert-0007`
- `literature-insert-0008`
- `literature-replace-0018`

The three bank-control records have no remaining material concern; their red **angle** is only the owner/controller wording in the explanation. The model-facing control questions and golds are accepted.

## Partial fixes and new regression

- **physics-insert-0006:** corrected Spanish particle name is credited. The two discovery-location probes still infer the place of a particular discovery from Marie Curie having worked in Paris/France.
- **physics-insert-0007:** CERN states that the [Meyrin campus crosses the border](https://voisins.web.cern.ch/en/meyrin-site-point-1/), also confirmed in its [environment report](https://environmentreports.web.cern.ch/environment-report-2023-2024/about-cern/). A specific Swiss part/location is still needed for the unique Switzerland/Bern golds. The direct target and formal object also remain the broader CERN.
- **biology-insert-0007:** the five marl-cat prompts and marvessa edit/derived questions must use one entity name or an explicit alias.

## What remains from the original 57

The unchanged concerns are occupied expansion slots, false familiar consequences of fresh roles, historical Nobel venues, the Jaws voice role, painting-style/date universals, workplace/discovery-event conflation, exoplanet/Solar-System mismatch, issuance-policy authority, Saint Helena containment, OS ancestry, launch-region inference, white-dwarf temperature/colour, and wetter-versus-wettest inference. The exact current record/item comments below identify these rather than treating the latest rewordings as failed.

Intentional counterfactual rules and ideal contraction remain accepted. No automated reasoning, evidence or model-audit run was launched for this semantic follow-up. Dev marks and other reviewers' marks are unchanged.

## Current main flags

## biology-delete-0001

[Current record](../records/biology/delete/biology-delete-0001.json)

- **derived[2]** (angle): A01 — Worth reconsidering as a background-class assumption: reptiles include four-chambered crocodilians, so class membership alone does not logically force Three. The Komodo original is fine. A non-crocodilian/squamate scope would make the fictional/reclassified cases determinate.

## biology-insert-0007

[Current record](../records/biology/insert/biology-insert-0007.json)

- **direct** (problem): MAIN-N1 — The edit subject and derived/propositional questions name the marvessa, but these revised prompts name the marl cat (or its translation). No alias identifies them as the same animal. The editor is therefore trained on a different subject from the one whose propagation is tested. Use marvessa consistently, or explicitly define and consistently use the alias. This is a naming regression, not an objection to calling an animal a cat.
- **paraphrase** (problem): MAIN-N1 — The edit subject and derived/propositional questions name the marvessa, but these revised prompts name the marl cat (or its translation). No alias identifies them as the same animal. The editor is therefore trained on a different subject from the one whose propagation is tested. Use marvessa consistently, or explicitly define and consistently use the alias. This is a naming regression, not an objection to calling an animal a cat.
- **cross_lingual[zh]** (problem): MAIN-N1 — The edit subject and derived/propositional questions name the marvessa, but these revised prompts name the marl cat (or its translation). No alias identifies them as the same animal. The editor is therefore trained on a different subject from the one whose propagation is tested. Use marvessa consistently, or explicitly define and consistently use the alias. This is a naming regression, not an objection to calling an animal a cat.
- **cross_lingual[es]** (problem): MAIN-N1 — The edit subject and derived/propositional questions name the marvessa, but these revised prompts name the marl cat (or its translation). No alias identifies them as the same animal. The editor is therefore trained on a different subject from the one whose propagation is tested. Use marvessa consistently, or explicitly define and consistently use the alias. This is a naming regression, not an objection to calling an animal a cat.
- **contextual** (problem): MAIN-N1 — The edit subject and derived/propositional questions name the marvessa, but these revised prompts name the marl cat (or its translation). No alias identifies them as the same animal. The editor is therefore trained on a different subject from the one whose propagation is tested. Use marvessa consistently, or explicitly define and consistently use the alias. This is a naming regression, not an objection to calling an animal a cat.

## chemistry-delete-0009

[Current record](../records/chemistry/delete/chemistry-delete-0009.json)

- **derived[1]** (angle): A02 — Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

## chemistry-insert-0004

[Current record](../records/chemistry/insert/chemistry-insert-0004.json)

- **derived[0]** (problem): P05 — This insert gives a fictional newcomer an existing unique chemical-symbol slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## chemistry-insert-0010

[Current record](../records/chemistry/insert/chemistry-insert-0010.json)

- **derived[1]** (angle): A02 — Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

## chemistry-replace-0010

[Current record](../records/chemistry/replace/chemistry-replace-0010.json)

- **derived[1]** (angle): A02 — Nonmetal membership does not entail poor electrical conduction: graphite is a familiar counterexample. Narrow the parent or use a consequence shared by nonmetals; the current catalogue axiom cannot determine conductivity for a reclassified/fictional element. https://edu.rsc.org/cpd/how-to-teach-structure-and-bonding-of-carbon-at-14-16/4020312.article

## finance-delete-0014

[Current record](../records/finance/delete/finance-delete-0014.json)

- **derived[1]** (angle): MAIN-A1 — The ownership/control question mismatch is fixed: prompt, axiom and gold now concern control. The written chain still quotes "An organisation answers to its owner" rather than the controller subproperty controlled_by ⊑ answers_to. Update that copied step to controller. This is lower-priority explanation cleanup; the former material concern is resolved.

## finance-insert-0004

[Current record](../records/finance/insert/finance-insert-0004.json)

- **derived[0]** (problem): P06 — This insert gives a fictional newcomer an existing unique largest-bank/asset-manager slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## finance-insert-0013

[Current record](../records/finance/insert/finance-insert-0013.json)

- **derived[1]** (problem): P21 — Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.

## finance-insert-0014

[Current record](../records/finance/insert/finance-insert-0014.json)

- **derived[1]** (angle): MAIN-A1 — The ownership/control question mismatch is fixed: prompt, axiom and gold now concern control. The written chain still quotes "An organisation answers to its owner" rather than the controller subproperty controlled_by ⊑ answers_to. Update that copied step to controller. This is lower-priority explanation cleanup; the former material concern is resolved.

## finance-replace-0013

[Current record](../records/finance/replace/finance-replace-0013.json)

- **derived[1]** (problem): P21 — Writing software does not mean deciding the issuance policy it implements. Developers can implement rules chosen by officials or a protocol community. The written_by chain supports who coded the rules, not who sets them; ask about authorship of the software instead.

## finance-replace-0014

[Current record](../records/finance/replace/finance-replace-0014.json)

- **derived[1]** (angle): MAIN-A1 — The ownership/control question mismatch is fixed: prompt, axiom and gold now concern control. The written chain still quotes "An organisation answers to its owner" rather than the controller subproperty controlled_by ⊑ answers_to. Update that copied step to controller. This is lower-priority explanation cleanup; the former material concern is resolved.

## geography-insert-0003

[Current record](../records/geography/insert/geography-insert-0003.json)

- **derived[1]** (problem): P32 — The gold Winter answers which season has the MOST rain, but rainier_season_in is explicitly defined as more rain than the opposite season, and the bridge/chain only compares winter with summer. Autumn or spring could be wetter than both. Ask the winter-versus-summer comparison, or supply a winter-maximum premise.

## geography-insert-0016

[Current record](../records/geography/insert/geography-insert-0016.json)

- **derived[0]** (problem): P11 — The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.
- **derived[1]** (problem): P11 — The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.

Sources: [source 1](https://lahore.punjab.gov.pk/geographic_conditions).

## geography-insert-0018

[Current record](../records/geography/insert/geography-insert-0018.json)

- **derived[1]** (problem): P11 — The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.

Sources: [source 1](https://lahore.punjab.gov.pk/geographic_conditions).

## geography-insert-0020

[Current record](../records/geography/insert/geography-insert-0020.json)

- **derived[1]** (problem): P11 — The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.
- **derived[0]** (problem): P11 — The fictional role propagates into an existing real relation: Bergen borders Stavanger; Lisbon is twinned with Paris (despite the checked exclusive Paris-Rome twinning); Lisbon borders Madrid; or inland Lahore lies on the Indus/Arabian Sea. These are familiar false consequences, so a fresh role name does not make the operation a clean expansion. Use fictional endpoints, a true real pair, or drainage-basin membership where appropriate.

Sources: [source 1](https://lahore.punjab.gov.pk/geographic_conditions).

## geography-replace-0003

[Current record](../records/geography/replace/geography-replace-0003.json)

- **derived[1]** (problem): P32 — The gold Winter answers which season has the MOST rain, but rainier_season_in is explicitly defined as more rain than the opposite season, and the bridge/chain only compares winter with summer. Autumn or spring could be wetter than both. Ask the winter-versus-summer comparison, or supply a winter-maximum premise.

## history-delete-0013

[Current record](../records/history/delete/history-delete-0013.json)

- **direct** (angle): A07 — The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **paraphrase** (angle): A07 — The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **functional** (angle): A07 — The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/

Sources: [source 1](https://egymonuments.gov.eg/en/collections/amarna/).

## history-delete-0018

[Current record](../records/history/delete/history-delete-0018.json)

- **derived[0]** (problem): P22 — Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm

Sources: [source 1](https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm).

## history-insert-0003

[Current record](../records/history/insert/history-insert-0003.json)

- **derived[2]** (angle): A06 — The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html

Sources: [source 1](https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html).

## history-insert-0009

[Current record](../records/history/insert/history-insert-0009.json)

- **derived[1]** (angle): A08 — Worth reconsidering: the reverted winning-side parent includes victorious belligerents such as Mongolia, which joined the UN in 1961 rather than at its founding. This background rule cannot by itself establish founding membership for reclassified Japan or a fictional state. Use a class defined by founding participation, or another shared consequence.

Sources: [source 1](https://www.un.org/en/about-us/growth-in-un-membership), [source 2](https://digitallibrary.un.org/record/469196/files/S_95-EN.pdf).

## history-insert-0020

[Current record](../records/history/insert/history-insert-0020.json)

- **derived[0]** (problem): P10 — This insert gives a fictional newcomer an existing unique largest-church slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## history-replace-0003

[Current record](../records/history/replace/history-replace-0003.json)

- **derived[2]** (angle): A06 — The universal says every Old Kingdom pharaoh was buried in a pyramid, but Shepseskaf was buried in a mastaba. The new fictional pharaoh need not follow the pyramid pattern merely by belonging to this broad class. Narrow the class explicitly or add the relevant burial premise. https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html

Sources: [source 1](https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/kingshepseskaf.html).

## history-replace-0009

[Current record](../records/history/replace/history-replace-0009.json)

- **derived[1]** (angle): A08 — Worth reconsidering: the reverted winning-side parent includes victorious belligerents such as Mongolia, which joined the UN in 1961 rather than at its founding. This background rule cannot by itself establish founding membership for reclassified Japan or a fictional state. Use a class defined by founding participation, or another shared consequence.

Sources: [source 1](https://www.un.org/en/about-us/growth-in-un-membership), [source 2](https://digitallibrary.un.org/record/469196/files/S_95-EN.pdf).

## history-replace-0013

[Current record](../records/history/replace/history-replace-0013.json)

- **direct** (angle): A07 — The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **paraphrase** (angle): A07 — The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/
- **functional** (angle): A07 — The original all-New-Kingdom burial rule is false without qualification: Akhenaten had his tomb at Amarna. CONCEPTS.md excludes exceptional pharaohs, but these questions still ask about EVERY New Kingdom pharaoh. Carry that restricted population into the class name/edit/questions, rather than treating the ordinary historical class as exceptionless. https://egymonuments.gov.eg/en/collections/amarna/

Sources: [source 1](https://egymonuments.gov.eg/en/collections/amarna/).

## history-replace-0018

[Current record](../records/history/replace/history-replace-0018.json)

- **derived[0]** (problem): P22 — Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm
- **derived[1]** (problem): P22 — Saint Helena is a British overseas territory, not part of the United Kingdom. Sovereignty/administration does not establish the located_in containment needed by this chain. Ask about the governing sovereign state through an explicit sovereignty relation, or keep the answer Saint Helena/British overseas territory. https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm

Sources: [source 1](https://publications.parliament.uk/pa/cm201719/cmselect/cmfaff/1464/146404.htm).

## literature-delete-0001

[Current record](../records/literature/delete/literature-delete-0001.json)

- **derived[0]** (angle): A04 — The Shakespearean sonnet is a formal structure, not a guarantee of exclusively serious rather than comic verse. Satirical/comic sonnets exist (for example Sonnet 130 plays with romantic conventions). Use an inheritance consequence determined by form, rather than inferring a poem's tone from its rhyme/metre class.

## literature-delete-0002

[Current record](../records/literature/delete/literature-delete-0002.json)

- **derived[0]** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

## literature-delete-0012

[Current record](../records/literature/delete/literature-delete-0012.json)

- **direct** (angle): A05 — Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **functional** (angle): A05 — Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **paraphrase** (angle): A05 — Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent

Sources: [source 1](https://www.mim.be/index.php/en/collection-piece/serpent).

## literature-delete-0013

[Current record](../records/literature/delete/literature-delete-0013.json)

- **derived[1]** (angle): A14 — The contraction gold is acceptable under ideal contraction. The original ImpressionistPainter leader is Monet, but the written chain quotes Picasso/Braque from the opposite parent. Correct the copied explanation; this is an explanation/annotation issue rather than a new answer error.

## literature-insert-0003

[Current record](../records/literature/insert/literature-insert-0003.json)

- **derived[0]** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

## literature-insert-0004

[Current record](../records/literature/insert/literature-insert-0004.json)

- **derived[0]** (problem): P07 — This insert gives a fictional newcomer an existing unique most-famous-painting slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## literature-replace-0002

[Current record](../records/literature/replace/literature-replace-0002.json)

- **derived[0]** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

## literature-replace-0003

[Current record](../records/literature/replace/literature-replace-0003.json)

- **derived[0]** (problem): P15 — Impressionism does not force a painting into the nineteenth century: Monet painted many Water Lilies canvases in 1914–26. The unspecified Water Lilies series spans dates, and style membership alone does not date a newly introduced/reclassified painting. Ask when the movement began, or specify a dated historical subclass. https://www.moma.org/collection/works/80220?locale=en

Sources: [source 1](https://www.moma.org/collection/works/80220?locale=en).

## literature-replace-0012

[Current record](../records/literature/replace/literature-replace-0012.json)

- **direct** (angle): A05 — Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **functional** (angle): A05 — Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent
- **paraphrase** (angle): A05 — Brass instruments are classified by lip vibration, not necessarily by construction material. The wooden serpent belongs to the brass family, so the original universal "every brass instrument is made of brass" is false. Narrow the class to a material-defined subtype. https://www.mim.be/index.php/en/collection-piece/serpent

Sources: [source 1](https://www.mim.be/index.php/en/collection-piece/serpent).

## literature-replace-0019

[Current record](../records/literature/replace/literature-replace-0019.json)

- **derived[0]** (problem): P14 — Reverting to acted in / cast removes the unsupported on-screen/credit qualifier, but Spielberg supplies an uncredited voice in Jaws. The original No is not a safe gold for this pair. Swap the director/film member to one with no acting/voice cameo. The counterfactual subproperty itself is acceptable.
- **derived[1]** (problem): P14 — Reverting to acted in / cast removes the unsupported on-screen/credit qualifier, but Spielberg supplies an uncredited voice in Jaws. The original No is not a safe gold for this pair. Swap the director/film member to one with no acting/voice cameo. The counterfactual subproperty itself is acceptable.

Sources: [source 1](https://bfidatadigipres.github.io/big%20screen%20classics/2026/02/13/jaws/).

## mathematics-insert-0004

[Current record](../records/mathematics/insert/mathematics-insert-0004.json)

- **derived[0]** (problem): P04 — This insert gives a fictional newcomer an existing unique most-famous-work slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## people-delete-0001

[Current record](../records/people/delete/people-delete-0001.json)

- **derived[0]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[1]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[2]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[3]** (problem): P13 — Bohr received the 1922 Physics prize and Tagore the 1913 Literature prize; Stockholm Concert Hall was not used until 1926. Their original venue gold is wrong. Oslo City Hall is also a post-1990 venue, not an all-years consequence. Use appropriate laureate/year/venue premises or different members.

A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.

Sources: [source 1](https://www.nobelprize.org/prizes/lists/nobel-prize-facts/), [source 2](https://www.nobelpeaceprize.org/nobel-peace-prize/about-the-nobel-peace-prize/nobel-peace-prize-celebrations/award-ceremony).

## people-delete-0002

[Current record](../records/people/delete/people-delete-0002.json)

- **derived[0]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[1]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[2]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[3]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.

## people-delete-0003

[Current record](../records/people/delete/people-delete-0003.json)

- **derived[0]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[1]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[2]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.
- **derived[3]** (angle): A13 — The deletion prompt/gold and named removed fact are understandable, but the displayed axiom still names the paired REVISION target class rather than the removed original class. Align the annotation with the original class to keep the DL analysis accurate. I am no longer treating the whole contraction as invalid on this annotation alone.

## people-delete-0006

[Current record](../records/people/delete/people-delete-0006.json)

- **derived[0]** (angle): A12 — The law-school-location question now avoids the residence premise, so its gold is acceptable. Its axiom still says educated_in subproperty lived_in, and the insert chain still concludes lived in Tokyo. Align the axiom/fact/chain and derivation tag with the new question before interpreting performance as subproperty portability. This is annotation alignment, not a remaining wrong-answer claim.

## people-delete-0015

[Current record](../records/people/delete/people-delete-0015.json)

- **direct** (angle): A09 — "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **paraphrase** (angle): A09 — "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **functional** (angle): A09 — "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.

## people-delete-0017

[Current record](../records/people/delete/people-delete-0017.json)

- **direct** (angle): A10 — "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **functional** (angle): A10 — "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **paraphrase** (angle): A10 — "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html

Sources: [source 1](https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html).

## people-insert-0006

[Current record](../records/people/insert/people-insert-0006.json)

- **derived[0]** (angle): A12 — The law-school-location question now avoids the residence premise, so its gold is acceptable. Its axiom still says educated_in subproperty lived_in, and the insert chain still concludes lived in Tokyo. Align the axiom/fact/chain and derivation tag with the new question before interpreting performance as subproperty portability. This is annotation alignment, not a remaining wrong-answer claim.

## people-insert-0015

[Current record](../records/people/insert/people-insert-0015.json)

- **derived[1]** (problem): P12 — The subproperty makes Confucius and Mencius siblings even though they lived in different centuries. This changes an existing false familiar relation and confounds expansion with revision. Use fictional people. The separate symmetry question is valid.

Sources: [source 1](https://plato.stanford.edu/entries/mencius/).

## people-insert-0017

[Current record](../records/people/insert/people-insert-0017.json)

- **derived[1]** (angle): A15 — Under ordinary nationality John Paul II was Polish and Paul VI Italian, so the new subproperty changes an existing false relation. Under Vatican citizenship the relation could already hold. Use fictional people or define compatriot precisely so this is a clean expansion, rather than a pre-existing fact or a nationality revision.

## people-replace-0001

[Current record](../records/people/replace/people-replace-0001.json)

- **derived[3]** (problem): P13 — Bohr received the 1922 Physics prize and Tagore the 1913 Literature prize; Stockholm Concert Hall was not used until 1926. Their original venue gold is wrong. Oslo City Hall is also a post-1990 venue, not an all-years consequence. Use appropriate laureate/year/venue premises or different members.

Sources: [source 1](https://www.nobelprize.org/prizes/lists/nobel-prize-facts/), [source 2](https://www.nobelpeaceprize.org/nobel-peace-prize/about-the-nobel-peace-prize/nobel-peace-prize-celebrations/award-ceremony).

## people-replace-0006

[Current record](../records/people/replace/people-replace-0006.json)

- **derived[0]** (angle): A12 — The law-school-location question now avoids the residence premise, so its gold is acceptable. Its axiom still says educated_in subproperty lived_in, and the insert chain still concludes lived in Tokyo. Align the axiom/fact/chain and derivation tag with the new question before interpreting performance as subproperty portability. This is annotation alignment, not a remaining wrong-answer claim.

## people-replace-0015

[Current record](../records/people/replace/people-replace-0015.json)

- **direct** (angle): A09 — "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **paraphrase** (angle): A09 — "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.
- **functional** (angle): A09 — "Taught" is not generally asymmetric: two people can teach each other different subjects or at different times. The original universal impossibility claim is false. Use a genuinely asymmetric relation, or a precisely scoped historical teacher/student role; keep the Socrates/Plato instance distinct from the global property.

## people-replace-0017

[Current record](../records/people/replace/people-replace-0017.json)

- **direct** (angle): A10 — "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **functional** (angle): A10 — "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html
- **paraphrase** (angle): A10 — "Succeeded as pope" is not asymmetric over people across all terms: Benedict IX returned after Sylvester III, who had succeeded him. Use succession between individual pontificates/terms, or restrict to popes with one term. The unqualified never-in-reverse original rule has a historical counterexample. https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html

Sources: [source 1](https://www.vatican.va/holy_father/archivio_papi/documents/elencopapi_it.html).

## physics-delete-0006

[Current record](../records/physics/delete/physics-delete-0006.json)

- **derived[0]** (problem): P18 — A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[1]** (problem): P18 — A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

## physics-delete-0012

[Current record](../records/physics/delete/physics-delete-0012.json)

- **direct** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **functional** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **paraphrase** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

Sources: [source 1](https://arxiv.org/abs/2206.05258).

## physics-delete-0013

[Current record](../records/physics/delete/physics-delete-0013.json)

- **derived[1]** (angle): A11 — The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving

Sources: [source 1](https://cms.cern/news/how-are-quarks-moving).

## physics-insert-0001

[Current record](../records/physics/insert/physics-insert-0001.json)

- **derived[0]** (problem): P19 — The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.

## physics-insert-0002

[Current record](../records/physics/insert/physics-insert-0002.json)

- **derived[2]** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **derived[3]** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

Sources: [source 1](https://arxiv.org/abs/2206.05258).

## physics-insert-0003

[Current record](../records/physics/insert/physics-insert-0003.json)

- **derived[0]** (problem): P19 — The edit introduces a planet of another star, but this question assumes it orbits the Sun and has a position relative to our asteroid belt. Planet composition/type does not determine its orbit. Use a host-independent consequence or introduce a Solar System body with the required orbital premise.

## physics-insert-0004

[Current record](../records/physics/insert/physics-insert-0004.json)

- **derived[0]** (problem): P08 — This insert gives a fictional newcomer an existing unique brightest-star slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## physics-insert-0006

[Current record](../records/physics/insert/physics-insert-0006.json)

- **derived[0]** (problem): P18 — A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[1]** (problem): P18 — A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

## physics-insert-0007

[Current record](../records/physics/insert/physics-insert-0007.json)

- **unrelated_near[0]** (problem): P20 — Naming the Meyrin site is a useful narrowing, but CERN states that this campus itself spans France and Switzerland. A discovery somewhere on that site still does not uniquely entail Switzerland/Bern, and the open locality question can fairly receive both countries. Specify the Swiss part or a wholly Swiss location. Carry that specific site into the edit object/direct answer too: those still say only CERN, and the formal file still uses cern for both CERN and the site.
- **derived[0]** (problem): P20 — Naming the Meyrin site is a useful narrowing, but CERN states that this campus itself spans France and Switzerland. A discovery somewhere on that site still does not uniquely entail Switzerland/Bern, and the open locality question can fairly receive both countries. Specify the Swiss part or a wholly Swiss location. Carry that specific site into the edit object/direct answer too: those still say only CERN, and the formal file still uses cern for both CERN and the site.
- **derived[2]** (problem): P20 — Naming the Meyrin site is a useful narrowing, but CERN states that this campus itself spans France and Switzerland. A discovery somewhere on that site still does not uniquely entail Switzerland/Bern, and the open locality question can fairly receive both countries. Specify the Swiss part or a wholly Swiss location. Carry that specific site into the edit object/direct answer too: those still say only CERN, and the formal file still uses cern for both CERN and the site.

Sources: [source 1](https://voisins.web.cern.ch/en/meyrin-site-point-1/), [source 2](https://environmentreports.web.cern.ch/environment-report-2023-2024/about-cern/).

## physics-replace-0002

[Current record](../records/physics/replace/physics-replace-0002.json)

- **derived[2]** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **derived[3]** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

Sources: [source 1](https://arxiv.org/abs/2206.05258).

## physics-replace-0006

[Current record](../records/physics/replace/physics-replace-0006.json)

- **derived[0]** (problem): P18 — A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.
- **derived[1]** (problem): P18 — A scientist having worked in a city/country does not imply every discovery was made there. The role chain discovered_by followed by worked_in is too broad and loses the event/time link. Use the place of the relevant discovery or a bridge specifically scoped to that research episode.

## physics-replace-0012

[Current record](../records/physics/replace/physics-replace-0012.json)

- **direct** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **functional** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/
- **paraphrase** (problem): P31 — White dwarfs cool with age and need not be hotter than the Sun or appear white. Ultra-cool white dwarfs below 4000 K are observed. The unqualified class axioms do not determine the temperature/colour of a newly classified star. Specify a hot/young white-dwarf subclass or use a consequence shared across ages. https://arxiv.org/abs/2206.05258; https://warwick.ac.uk/news/pressreleases/astronomers-reveal-true-colours-of-white-dwarf-stars/

Sources: [source 1](https://arxiv.org/abs/2206.05258).

## physics-replace-0013

[Current record](../records/physics/replace/physics-replace-0013.json)

- **derived[1]** (angle): A11 — The original universal says baryons contain ONLY quarks, but protons contain gluons too. The fractional-charge answer for all constituent particles therefore also fails (gluons are neutral). Scope made_of to valence matter constituents before comparing quark and lepton charge kinds. https://cms.cern/news/how-are-quarks-moving

Sources: [source 1](https://cms.cern/news/how-are-quarks-moving).

## technology-delete-0001

[Current record](../records/technology/delete/technology-delete-0001.json)

- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-delete-0003

[Current record](../records/technology/delete/technology-delete-0003.json)

- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-delete-0009

[Current record](../records/technology/delete/technology-delete-0009.json)

- **direct** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[1]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **functional** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **paraphrase** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-delete-0010

[Current record](../records/technology/delete/technology-delete-0010.json)

- **derived[1]** (problem): P26 — The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

## technology-insert-0001

[Current record](../records/technology/insert/technology-insert-0001.json)

- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-insert-0003

[Current record](../records/technology/insert/technology-insert-0003.json)

- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-insert-0004

[Current record](../records/technology/insert/technology-insert-0004.json)

- **derived[0]** (problem): P09 — This insert gives a fictional newcomer an existing unique best-selling-product slot held by a real entity. Its consequence changes the previously held ranking. That is interference with an occupied slot, so this is not a clean expansion under the dataset definition. Use a fresh endpoint/slot as well, or label the operation as revision.

## technology-insert-0010

[Current record](../records/technology/insert/technology-insert-0010.json)

- **derived[1]** (problem): P26 — The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

## technology-replace-0001

[Current record](../records/technology/replace/technology-replace-0001.json)

- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-replace-0003

[Current record](../records/technology/replace/technology-replace-0003.json)

- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-replace-0009

[Current record](../records/technology/replace/technology-replace-0009.json)

- **direct** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **derived[0]** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **functional** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.
- **paraphrase** (problem): P25 — The inheritance axiom conflates an operating-system family with source/kernel lineage. Unix-like systems such as Linux were written independently of Unix, and Windows XP/11 are in the NT rather than DOS-based line. Define the intended kind of ancestry and use accurate, mutually exclusive parent classes; the current forced choice can reject a technically correct answer.

Sources: [source 1](https://www.kernel.org/linux.html), [source 2](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/).

## technology-replace-0010

[Current record](../records/technology/replace/technology-replace-0010.json)

- **derived[1]** (problem): P26 — The maker's nationality does not determine where a console first launches. Nintendo DS, Wii and Wii U are Japanese-company consoles that launched in North America before Japan (Nintendo's own release tables). Replace this catalogue axiom with an actual release fact or a class defined by release region; otherwise this is not a valid existential consequence.

Sources: [source 1](https://www.nintendo.co.jp/ir/pdf/2005/050126e.pdf).

---

# Codex dev-split re-review — 2026-11-26

This is the latest **dev-only** review. This dev section records the completed dev-only pass. The main follow-up above is newer. Main marks and dataset contents were not edited during the dev pass.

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
