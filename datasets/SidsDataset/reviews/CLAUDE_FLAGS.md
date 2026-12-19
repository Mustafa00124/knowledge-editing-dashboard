# Claude flags

Orange (angle) and red (problem) Claude marks, one section per flagged record.
Pass of 2026-12-19: main TBox revisions (0009 to 0014) and RBox revisions 0016,
0018 and 0020, all topics; people, physics and technology are not reviewed yet,
and RBox 0017 and 0019 wait for the rbox-chains branch. Reds were checked by
the lead reviewer before listing.

**Design note, revision slot 0009 (all ten topics).** An equivalence edit
C ≡ D' leaves open, for each individual, which belief gives way: its class
membership or its defining property. derived[0] and [1] keep the class label and
change the property (measles stays a viral disease, so it is caused by a
bacterium; the GameCube stays a Nintendo console, so Microsoft made it), while
derived[2] and [3] keep the property and change the label (tuberculosis is still
bacterial, so it is now a viral disease). Both choices are minimal, so the
old-polarity yes/no variants that expect "no" (e.g. "Is measles caused by a
virus?", "Was the GameCube made by Nintendo?") rest on an unstated
entrenchment choice. history-replace-0009 is marked below; the other nine
have the same structure.

## history-replace-0009

- **derived[0]@yes_no2** (problem): "Was Emperor Titus a member of the Flavian dynasty?" expects no. The equivalence edit (Flavian emperor ≡ member of the Julio-Claudian dynasty) allows two equally small revisions: keep "Titus was a Flavian emperor" and move him to the Julio-Claudian dynasty, or keep his Flavian-dynasty membership and drop "Flavian emperor". Only the first gives no. The same structure is in every slot-0009 equivalence record (e.g. people-replace-0009: Jesuit ≡ member of the Dominican order).
- **derived[0], derived[0]@choice** (angle): "Which Roman dynasty did Titus belong to?" has two fair answers for the reason above.
- **derived[1], derived[1]@choice, derived[1]@yes_no2** (angle): "the last ruler of Titus's dynasty" is Domitian if Titus stays Flavian, Nero otherwise.

## history-replace-0010

- **derived[0] to derived[3] and their yes/no variants** (problem): the chains rest on "The early Principate spans 27 BC to AD 68 in this classification" and "Early-Principate emperors ruled before the Year of the Four Emperors", both catalogue stipulations that are false in ordinary usage (the early Principate runs well past AD 69 and includes the Flavians) and unstated in the prompts. Under the 2026-12-16 ruling (rules must be true) "27 BC to AD 68" and "Before" do not follow.
- **direct, contextual, paraphrase, cross_lingual[zh], cross_lingual[es] and their yes/no variants** (angle): "Did the Flavian emperors rule during the early Principate or the late first century AD?" Both are true in ordinary usage, so the edit may already hold before it is made, and the question has two fair answers.
- **functional, propositional[0] to [2]** (angle): the old/new values need early Principate and late first century to be disjoint, which only the catalogue says.
- **clear-and-sensible, serves-the-purpose** (angle): the record's revision is not a counterfactual in ordinary usage; propagation measures the catalogue's period definition rather than the edit.

## history-replace-0014

- **derived[1], derived[3]** (angle): the chain rule "A ruler is related to the founder of his dynasty" has real exceptions (succession by marriage or adoption of unrelated heirs); "by blood or adoption" in the question is narrower than the rule.

## literature-replace-0018

- **derived[1], derived[1]@yes_no, derived[1]@yes_no2** (angle): original key "none of them" for "In which of these countries was the Mona Lisa painted: France, Spain, Germany" is debatable; Leonardo is commonly said to have kept working on it in France after 1516.

## biology-replace-0018

- **derived[0]** (angle): the role chain (produced_by_organ ∘ adjacent_to) can be applied again (adrenal gland → diaphragm → lungs), so distractors such as the lungs also follow from the edit; only the single-step neighbour gives "the kidney". Yes/no variants avoid this.
- **derived[2]** (angle): same repeated-chain risk for insulin (duodenum keyed; stomach, liver, diaphragm neighbours lead further).

## chemistry-replace-0016

- **derived[0], derived[1]** (angle): original key "none of them" where Friedrich Wöhler is popularly credited with urea (1828 synthesis); defensible (Rouelle discovered it) but a model may answer Wöhler before the edit, blurring the old/new contrast.

## geography-replace-0020

- **derived[1]@yes_no2, derived[3]@yes_no2** (angle): "Does Morocco have Rabat as its capital?" and "Does Kazakhstan have Astana as its capital?" expect no; that follows only through the catalogue's functional has_capital, which neither the edit nor the chain states, and multi-capital countries exist (Bolivia, South Africa). The reviewer marked them red; downgraded to orange on verification.
