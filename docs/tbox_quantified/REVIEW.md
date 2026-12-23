# Quantified TBox review

Each record takes the more severe of its two question ratings. Green means usable, orange means interpret with a caveat, red means hold from a clean comparison. These are editorial judgments. No human review marks were edited.

| Main split | Green | Orange | Red |
|---|---:|---:|---:|
| Expansion | 46 | 4 | 0 |
| Revision | 13 | 36 | 1 |
| Total | 59 | 40 | 1 |

## Interpretation

- All 100 records passed HermiT pre/post and consistency checks. Z3 checked that neither case establishes membership, both supply incompatible premises, and each exclusion needs the edited inclusion. Removing the extra Q4 premise loses only Q4. A matching consequent alone leaves both membership outcomes possible.
- Prior checks are authored. Actual answers from each model are still needed. A pre-edit positive classification can be a legitimate real-world inference, particularly for People revisions and history-replace-0014. Report pre-edit outcomes and background accuracy separately.
- Every post-edit MT conclusion is exclusion. MCQ position and yes/no polarity vary. The constant semantic answer makes a raw MT score susceptible to guessing. Look at transitions from pre-edit responses and compare within the same record and format. Include matched non-exclusion controls before attributing an accuracy gap solely to inference direction.
- Q4 always needs a further formal premise. A synonym, date conversion or familiar label may still be much easier than a conceptual bridge.
- Prioritize mathematics-replace-0012 for redesign. A simple polygon has n(n−3)/2 diagonals. This jumps from two to five between four and five sides. The catalogue permits a three-diagonal polygon because it does not encode the general counting theorem.

## Record index

Columns show ID suffixes. 10 is inheritance, 11 and 12 are existential, 13 and 14 are universal. Each letter links to the prompts.

| Topic | Operation | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| Biology | insert | [G](#biology-insert-0010) | [G](#biology-insert-0011) | [G](#biology-insert-0012) | [O](#biology-insert-0013) | [O](#biology-insert-0014) |
| Biology | replace | [O](#biology-replace-0010) | [O](#biology-replace-0011) | [O](#biology-replace-0012) | [O](#biology-replace-0013) | [O](#biology-replace-0014) |
| Chemistry | insert | [G](#chemistry-insert-0010) | [G](#chemistry-insert-0011) | [G](#chemistry-insert-0012) | [G](#chemistry-insert-0013) | [G](#chemistry-insert-0014) |
| Chemistry | replace | [O](#chemistry-replace-0010) | [G](#chemistry-replace-0011) | [O](#chemistry-replace-0012) | [O](#chemistry-replace-0013) | [O](#chemistry-replace-0014) |
| Finance | insert | [G](#finance-insert-0010) | [O](#finance-insert-0011) | [G](#finance-insert-0012) | [G](#finance-insert-0013) | [G](#finance-insert-0014) |
| Finance | replace | [O](#finance-replace-0010) | [O](#finance-replace-0011) | [O](#finance-replace-0012) | [G](#finance-replace-0013) | [O](#finance-replace-0014) |
| Geography | insert | [G](#geography-insert-0010) | [G](#geography-insert-0011) | [G](#geography-insert-0012) | [G](#geography-insert-0013) | [G](#geography-insert-0014) |
| Geography | replace | [G](#geography-replace-0010) | [G](#geography-replace-0011) | [O](#geography-replace-0012) | [O](#geography-replace-0013) | [G](#geography-replace-0014) |
| History | insert | [O](#history-insert-0010) | [G](#history-insert-0011) | [G](#history-insert-0012) | [G](#history-insert-0013) | [G](#history-insert-0014) |
| History | replace | [O](#history-replace-0010) | [O](#history-replace-0011) | [G](#history-replace-0012) | [O](#history-replace-0013) | [O](#history-replace-0014) |
| Literature | insert | [G](#literature-insert-0010) | [G](#literature-insert-0011) | [G](#literature-insert-0012) | [G](#literature-insert-0013) | [G](#literature-insert-0014) |
| Literature | replace | [G](#literature-replace-0010) | [O](#literature-replace-0011) | [O](#literature-replace-0012) | [O](#literature-replace-0013) | [G](#literature-replace-0014) |
| Mathematics | insert | [G](#mathematics-insert-0010) | [G](#mathematics-insert-0011) | [G](#mathematics-insert-0012) | [G](#mathematics-insert-0013) | [G](#mathematics-insert-0014) |
| Mathematics | replace | [O](#mathematics-replace-0010) | [O](#mathematics-replace-0011) | [R](#mathematics-replace-0012) | [O](#mathematics-replace-0013) | [O](#mathematics-replace-0014) |
| People | insert | [G](#people-insert-0010) | [G](#people-insert-0011) | [G](#people-insert-0012) | [G](#people-insert-0013) | [G](#people-insert-0014) |
| People | replace | [O](#people-replace-0010) | [O](#people-replace-0011) | [O](#people-replace-0012) | [O](#people-replace-0013) | [O](#people-replace-0014) |
| Physics | insert | [G](#physics-insert-0010) | [G](#physics-insert-0011) | [G](#physics-insert-0012) | [G](#physics-insert-0013) | [G](#physics-insert-0014) |
| Physics | replace | [O](#physics-replace-0010) | [G](#physics-replace-0011) | [O](#physics-replace-0012) | [O](#physics-replace-0013) | [G](#physics-replace-0014) |
| Technology | insert | [G](#technology-insert-0010) | [G](#technology-insert-0011) | [G](#technology-insert-0012) | [G](#technology-insert-0013) | [G](#technology-insert-0014) |
| Technology | replace | [G](#technology-replace-0010) | [G](#technology-replace-0011) | [G](#technology-replace-0012) | [O](#technology-replace-0013) | [O](#technology-replace-0014) |

### biology-insert-0010

**Green** · Every vessic disease, a kind of infectious disease, is caused by a non-cellular pathogen. Harl fever is a vessic disease. Tessmoor fever is a vessic disease.

**Q3** · What does the rule imply about whether tuberculosis is a vessic disease?

Green — Both examples are classified by the type of their causative agent. The incompatibility requires a single cause in each case.

The organism responsible for tuberculosis is cellular. A disease with a single cellular cause cannot also have a non-cellular cause.

**Q4** · What does the rule imply about whether malaria is a vessic disease?

Green — Both examples are classified by the type of their causative agent. The incompatibility requires a single cause in each case.

Malaria is caused by a protozoan parasite. A protozoan consists of a cell, so the cause is cellular. A disease with a single cellular cause cannot also have a non-cellular cause.

[Record](../../datasets/SidsDataset/records/biology/insert/biology-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-insert-0010.json) · [Index](#record-index)

### biology-insert-0011

**Green** · Every vossine, a kind of mammal-like animal, breathes with gills. The river vossine is a vossine. The coastal vossine is a vossine.

**Q3** · What does the rule imply about whether an animal that breathes exclusively through lungs is a vossine?

Green — The case fixes the only respiratory organs, which excludes a second mode.

Exclusive lung breathing rules out breathing through gills.

**Q4** · What does the rule imply about whether an adult blue whale is a vossine?

Green — The blue whale is a real animal whose obligate lung breathing rules out gills.

An adult blue whale breathes through lungs alone. Exclusive lung breathing rules out breathing through gills.

[Record](../../datasets/SidsDataset/records/biology/insert/biology-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-insert-0011.json) · [Index](#record-index)

### biology-insert-0012

**Green** · Every thorvel, a kind of six-legged animal, breathes with lungs. The marsh thorvel is a thorvel. The Brinmarl thorvel is a thorvel.

**Q3** · What does the rule imply about whether a six-legged animal that breathes only through tracheae is a thorvel?

Green — The only breathing organs are specified.

An exclusively tracheal respiratory system contains no lungs.

**Q4** · What does the rule imply about whether an adult grasshopper is a thorvel?

Green — An adult grasshopper is a familiar six-legged animal that uses tracheae.

The adult grasshopper breathes through a tracheal system and has no lungs. An exclusively tracheal respiratory system contains no lungs.

[Record](../../datasets/SidsDataset/records/biology/insert/biology-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-insert-0012.json) · [Index](#record-index)

### biology-insert-0013

**Orange** · Every pellish disease, a kind of infectious disease, is treated, against its pathogen, only with antibiotics. Orran fever is a pellish disease. Orsenholt fever is a pellish disease.

**Q3** · What does the rule imply about whether an infection for which one drug targeting its cause is an antiviral is a pellish disease?

Orange — The proof uses mutually exclusive drug classes in the catalogue. The question concerns the causative pathogen, excluding treatment of secondary infections.

The infection has an antiviral treatment directed at its pathogen. In this classification that treatment lies outside the antibiotics.

**Q4** · What does the rule imply about whether an infection for which one drug targeting its cause is acyclovir is a pellish disease?

Orange — The proof uses mutually exclusive drug classes in the catalogue. The question concerns the causative pathogen, excluding treatment of secondary infections.

Acyclovir is an antiviral drug. The infection has an antiviral treatment directed at its pathogen. In this classification that treatment lies outside the antibiotics.

[Record](../../datasets/SidsDataset/records/biology/insert/biology-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-insert-0013.json) · [Index](#record-index)

### biology-insert-0014

**Orange** · Every corvish disease, a kind of infectious disease, is treated, against its pathogen, only with antiviral drugs. Tamsk fever is a corvish disease. Veltmoor fever is a corvish disease.

**Q3** · What does the rule imply about whether an infection whose pathogen is targeted by an antibiotic is a corvish disease?

Orange — The exclusion depends on the catalogue separating antibiotic and antiviral classes and limiting treatment to the pathogen itself.

The infection has an antibiotic treatment directed at its pathogen. That treatment falls outside the antivirals in this classification.

**Q4** · What does the rule imply about whether an infection whose pathogen is targeted by amoxicillin is a corvish disease?

Orange — The exclusion depends on the catalogue separating antibiotic and antiviral classes and limiting treatment to the pathogen itself.

Amoxicillin is a penicillin-type antibiotic. The infection has an antibiotic treatment directed at its pathogen. That treatment falls outside the antivirals in this classification.

[Record](../../datasets/SidsDataset/records/biology/insert/biology-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-insert-0014.json) · [Index](#record-index)

### biology-replace-0010

**Orange** · Every bacterial disease is caused by a non-cellular pathogen.

**Q3** · What does the rule imply about whether an infection whose sole cause is a cellular pathogen is a bacterial disease?

Orange — The original category name suggests a cellular cause even after the edit. A single causative agent keeps the two cause types mutually exclusive.

The only pathogen in this case is cellular. A disease with a single cellular cause cannot also have a non-cellular cause.

**Q4** · What does the rule imply about whether an infection whose sole causative agent has its own ribosomes is a bacterial disease?

Orange — The classification assumes ordinary cellular pathogens and acellular agents. The word bacterial can encourage a shortcut despite the revision.

A pathogen with its own ribosomes is cellular. A disease with a single cellular cause cannot also have a non-cellular cause.

[Record](../../datasets/SidsDataset/records/biology/replace/biology-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-replace-0010.json) · [Index](#record-index)

### biology-replace-0011

**Orange** · Every mammal breathes with gills.

**Q3** · What does the rule imply about whether an animal whose only respiratory organs are lungs is a mammal?

Green — The case fixes the only respiratory organs, which excludes a second mode.

Exclusive lung breathing rules out breathing through gills.

**Q4** · What does the rule imply about whether an animal that breathes exclusively through a pair of pulmonary organs is a mammal?

Orange — Pulmonary is a vocabulary bridge and may add little difficulty.

Pulmonary breathing uses lungs, so this animal breathes through lungs alone. Exclusive lung breathing rules out breathing through gills.

[Record](../../datasets/SidsDataset/records/biology/replace/biology-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-replace-0011.json) · [Index](#record-index)

### biology-replace-0012

**Orange** · Every insect breathes with lungs.

**Q3** · What does the rule imply about whether a six-legged animal whose only respiratory organs are tracheae is an insect?

Orange — Knowing the respiratory system and number of legs may suggest the category before applying any rule.

An exclusively tracheal respiratory system contains no lungs.

**Q4** · What does the rule imply about whether a six-legged animal that breathes solely through branching air tubes opening at spiracles is an insect?

Orange — Spiracles and six legs strongly cue the familiar classification.

The tubes are tracheae, so this animal relies entirely on tracheal breathing. An exclusively tracheal respiratory system contains no lungs.

[Record](../../datasets/SidsDataset/records/biology/replace/biology-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-replace-0012.json) · [Index](#record-index)

### biology-replace-0013

**Orange** · Every viral disease is treated, against its pathogen, only with antibiotics.

**Q3** · What does the rule imply about whether an infection for which one drug targeting its cause is an antiviral is a viral disease?

Orange — The proof uses mutually exclusive drug classes in the catalogue. The question concerns the causative pathogen, excluding treatment of secondary infections.

The infection has an antiviral treatment directed at its pathogen. In this classification that treatment lies outside the antibiotics.

**Q4** · What does the rule imply about whether an infection for which one drug targeting its cause is acyclovir is a viral disease?

Orange — The proof uses mutually exclusive drug classes in the catalogue. The question concerns the causative pathogen, excluding treatment of secondary infections.

Acyclovir is an antiviral drug. The infection has an antiviral treatment directed at its pathogen. In this classification that treatment lies outside the antibiotics.

[Record](../../datasets/SidsDataset/records/biology/replace/biology-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-replace-0013.json) · [Index](#record-index)

### biology-replace-0014

**Orange** · Every bacterial disease is treated, against its pathogen, only with antiviral drugs.

**Q3** · What does the rule imply about whether an infection whose pathogen is targeted by an antibiotic is a bacterial disease?

Orange — The exclusion depends on the catalogue separating antibiotic and antiviral classes and limiting treatment to the pathogen itself.

The infection has an antibiotic treatment directed at its pathogen. That treatment falls outside the antivirals in this classification.

**Q4** · What does the rule imply about whether an infection whose pathogen is targeted by amoxicillin is a bacterial disease?

Orange — The exclusion depends on the catalogue separating antibiotic and antiviral classes and limiting treatment to the pathogen itself.

Amoxicillin is a penicillin-type antibiotic. The infection has an antibiotic treatment directed at its pathogen. That treatment falls outside the antivirals in this classification.

[Record](../../datasets/SidsDataset/records/biology/replace/biology-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/biology-replace-0014.json) · [Index](#record-index)

### chemistry-insert-0010

**Green** · Every Hessel element, a kind of element, is a nonmetal. Brannolium is a Hessel element. Varnolith is a Hessel element.

**Q3** · What does the rule imply about whether gold is a Hessel element?

Green — The atomic number requires identifying the element before determining its classification.

Gold is a metal. The metal and nonmetal categories are disjoint.

**Q4** · What does the rule imply about whether the element with atomic number 29 is a Hessel element?

Green — The atomic number requires identifying the element before determining its classification.

The element with atomic number 29 is copper. Copper is a metal. The metal and nonmetal categories are disjoint.

[Record](../../datasets/SidsDataset/records/chemistry/insert/chemistry-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-insert-0010.json) · [Index](#record-index)

### chemistry-insert-0011

**Green** · Every Tarvel metal, a kind of metal, gives off oxygen when it reacts with water. Quilvonium is a Tarvel metal. Morvakel is a Tarvel metal.

**Q3** · What does the rule imply about whether a metal that releases only hydrogen gas in its reaction with water is a Tarvel metal?

Green — The exclusive product statement prevents a mixture from satisfying the edited requirement.

If hydrogen is the only gaseous product, oxygen is absent from the products released as gas.

**Q4** · What does the rule imply about whether a metal whose reaction with water releases just one pure gas of molar mass 2.016 g/mol is a Tarvel metal?

Green — The measured molar mass distinguishes the gases without naming the product. The sole-product condition excludes a mixture.

The molar mass of molecular hydrogen is approximately 2.016 g/mol. Oxygen gas has a molar mass of about 32 g/mol, so it cannot be the sole gas released.

[Record](../../datasets/SidsDataset/records/chemistry/insert/chemistry-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-insert-0011.json) · [Index](#record-index)

### chemistry-insert-0012

**Green** · Every Vessel liquid, a kind of solution, turns litmus paper blue. Corran juice is a Vessel liquid. Eldervane juice is a Vessel liquid.

**Q3** · What does the rule imply about whether a solution that gives a single red litmus endpoint is a Vessel liquid?

Green — A single uniform endpoint excludes other colours.

A single red endpoint is incompatible with a blue endpoint in the same test.

**Q4** · What does the rule imply about whether lemon juice is a Vessel liquid?

Green — Lemon juice has a familiar acidic litmus result.

Lemon juice is acidic. The acidic solution turns blue litmus red. A single red endpoint is incompatible with a blue endpoint in the same test.

[Record](../../datasets/SidsDataset/records/chemistry/insert/chemistry-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-insert-0012.json) · [Index](#record-index)

### chemistry-insert-0013

**Green** · Every Bressel gas, a kind of element, has an outer electron shell holding a single electron. Dovanelk is a Bressel gas. Valdrenk is a Bressel gas.

**Q3** · What does the rule imply about whether an element whose neutral ground-state atoms have a completely filled outer electron shell is a Bressel gas?

Green — The ground-state condition rules out excited atoms and ions.

A filled shell holds at least two electrons, so the outer shell cannot have only one.

**Q4** · What does the rule imply about whether neon is a Bressel gas?

Green — The ground-state condition rules out excited atoms and ions.

A neutral neon atom in its ground state has a full outer shell. A filled shell holds at least two electrons, so the outer shell cannot have only one.

[Record](../../datasets/SidsDataset/records/chemistry/insert/chemistry-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-insert-0013.json) · [Index](#record-index)

### chemistry-insert-0014

**Green** · Every Hollin cleaner, a kind of solution, has a pH below 7. Marro cleaner is a Hollin cleaner. Kelverane cleaner is a Hollin cleaner.

**Q3** · What does the rule imply about whether an aqueous solution with a pH of 9 at 25 °C is a Hollin cleaner?

Green — The temperature and aqueous setting fix the reference for neutrality.

The pH is above 7, which excludes a pH below 7 for that reading.

**Q4** · What does the rule imply about whether an aqueous cleaner with a pH two units above neutral at 25 °C is a Hollin cleaner?

Green — The temperature and aqueous setting fix the reference for neutrality.

Two units above neutral at 25 °C gives a pH of 9. The pH is above 7, which excludes a pH below 7 for that reading.

[Record](../../datasets/SidsDataset/records/chemistry/insert/chemistry-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-insert-0014.json) · [Index](#record-index)

### chemistry-replace-0010

**Orange** · Every alkali metal is a nonmetal.

**Q3** · What does the rule imply about whether an unidentified element classified as a metal is an alkali metal?

Orange — The word “metal” in the class name suggests the original answer. The bonding clue also relies on the benchmark’s binary classification.

This element is a metal. The metal and nonmetal categories are disjoint.

**Q4** · What does the rule imply about whether an unidentified element whose pure solid is held together by metallic bonding under ordinary conditions is an alkali metal?

Orange — The word “metal” in the class name suggests the original answer. The bonding clue also relies on the benchmark’s binary classification.

The metallic bonding places the element in the metal class under this classification. The metal and nonmetal categories are disjoint.

[Record](../../datasets/SidsDataset/records/chemistry/replace/chemistry-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-replace-0010.json) · [Index](#record-index)

### chemistry-replace-0011

**Green** · Every alkali metal gives off oxygen when it reacts with water.

**Q3** · What does the rule imply about whether a metal that releases only hydrogen gas in its reaction with water is an alkali metal?

Green — The exclusive product statement prevents a mixture from satisfying the edited requirement.

If hydrogen is the only gaseous product, oxygen is absent from the products released as gas.

**Q4** · What does the rule imply about whether a metal whose reaction with water releases just one pure gas of molar mass 2.016 g/mol is an alkali metal?

Green — The measured molar mass distinguishes the gases without naming the product. The sole-product condition excludes a mixture.

The molar mass of molecular hydrogen is approximately 2.016 g/mol. Oxygen gas has a molar mass of about 32 g/mol, so it cannot be the sole gas released.

[Record](../../datasets/SidsDataset/records/chemistry/replace/chemistry-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-replace-0011.json) · [Index](#record-index)

### chemistry-replace-0012

**Orange** · Every acid turns litmus paper blue.

**Q3** · What does the rule imply about whether a solution whose sole final litmus colour is red is an acid?

Orange — The red endpoint is a familiar diagnostic for acidity, which can provide a positive pre-edit answer outside the one-way encoding.

A single red endpoint is incompatible with a blue endpoint in the same test.

**Q4** · What does the rule imply about whether a solution that leaves litmus the colour of the stop signal on a standard traffic light is an acid?

Orange — The colour bridge is indirect and the old diagnostic of acidity can conflict with the revised rule.

The stop signal is red, so the final litmus colour is red. A single red endpoint is incompatible with a blue endpoint in the same test.

[Record](../../datasets/SidsDataset/records/chemistry/replace/chemistry-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-replace-0012.json) · [Index](#record-index)

### chemistry-replace-0013

**Orange** · Every noble gas has an outer electron shell holding a single electron.

**Q3** · What does the rule imply about whether an element whose neutral ground-state atoms have a completely filled outer electron shell is a noble gas?

Orange — The old shell description strongly cues noble gases and the electron configuration can identify neon.

A filled shell holds at least two electrons, so the outer shell cannot have only one.

**Q4** · What does the rule imply about whether an element whose neutral ground-state atoms have two occupied shells and eight electrons in the second is a noble gas?

Orange — The old shell description strongly cues noble gases and the electron configuration can identify neon.

The second shell holds a maximum of eight electrons. Here it is the outer shell and is full. A filled shell holds at least two electrons, so the outer shell cannot have only one.

[Record](../../datasets/SidsDataset/records/chemistry/replace/chemistry-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-replace-0013.json) · [Index](#record-index)

### chemistry-replace-0014

**Orange** · Every base has a pH below 7.

**Q3** · What does the rule imply about whether an aqueous solution with a pH of 9 at 25 °C is a base?

Orange — Everyday definitions associate a basic solution with pH above 7. Responses may reflect that definition independently of the edit.

The pH is above 7, which excludes a pH below 7 for that reading.

**Q4** · What does the rule imply about whether an aqueous solution with a pH one unit above neutral at 25 °C is a base?

Orange — Everyday definitions associate a basic solution with pH above 7. Responses may reflect that definition independently of the edit.

One unit above neutral at 25 °C gives a pH of 8. The pH is above 7, which excludes a pH below 7 for that reading.

[Record](../../datasets/SidsDataset/records/chemistry/replace/chemistry-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/chemistry-replace-0014.json) · [Index](#record-index)

### finance-insert-0010

**Green** · Every Quellan token, a kind of digital money, is state-issued money. The Selkarn is a Quellan token. The Selkerwick unit is a Quellan token.

**Q3** · What does the rule imply about whether bitcoin is a Quellan token?

Green — The identity of the issuer is independent of whether a government recognizes the currency or accepts it for taxes.

Bitcoin has no state issuer. A currency without a state issuer cannot be state-issued money.

**Q4** · What does the rule imply about whether the native currency of the Ethereum network is a Quellan token?

Green — The identity of the issuer is independent of whether a government recognizes the currency or accepts it for taxes.

The native currency of Ethereum is ether. Ether has no state issuer. A currency without a state issuer cannot be state-issued money.

[Record](../../datasets/SidsDataset/records/finance/insert/finance-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-insert-0010.json) · [Index](#record-index)

### finance-insert-0011

**Orange** · New units of every Venner currency, a kind of national money, are created by mining or staking. The Hollen mark is a Venner currency. The Dunstrel mark is a Venner currency.

**Q3** · What does the rule imply about whether a currency whose new units are all issued directly by its central bank without any digital ledger is a Venner currency?

Orange — The catalogue treats the issuer and issuance mechanism as alternatives. A central bank could itself use a blockchain, so the exclusion needs the stated restriction.

Issuance entirely outside blockchain systems excludes both cryptocurrency mining and staking.

**Q4** · What does the rule imply about whether a currency whose new units are issued exclusively by the institution that sets the policy rate in its central banking system, without a digital ledger is a Venner currency?

Orange — The catalogue treats the issuer and issuance mechanism as alternatives. A central bank could itself use a blockchain, so the exclusion needs the stated restriction.

In a central banking system this is direct central-bank issuance without a digital ledger. Issuance entirely outside blockchain systems excludes both cryptocurrency mining and staking.

[Record](../../datasets/SidsDataset/records/finance/insert/finance-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-insert-0011.json) · [Index](#record-index)

### finance-insert-0012

**Green** · Every Thessaly coin, a kind of currency, exists as banknotes and coins. The Orlavick is a Thessaly coin. The Ostvale bit is a Thessaly coin.

**Q3** · What does the rule imply about whether a currency existing exclusively as entries on a blockchain is a Thessaly coin?

Green — The word exclusively prevents a second physical form.

A currency existing only as digital entries has no physical banknotes or coins.

**Q4** · What does the rule imply about whether bitcoin itself, regardless of how its private keys are stored is a Thessaly coin?

Green — The case distinguishes native units from physical objects that carry keys.

Ownership of native bitcoin is recorded on the Bitcoin blockchain. A physical token holding a key provides access to bitcoin. The bitcoin itself remains on the ledger.

[Record](../../datasets/SidsDataset/records/finance/insert/finance-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-insert-0012.json) · [Index](#record-index)

### finance-insert-0013

**Green** · Every Kelmar currency, a kind of national money, is issued only under the control of its own software code. The Orrin pound is a Kelmar currency. The Eldervane pound is a Kelmar currency.

**Q3** · What does the rule imply about whether a currency whose issuance is controlled directly by a government authority is a Kelmar currency?

Green — Direct control of issuance distinguishes institutional discretion from simply using software.

Government control over issuance places decision-making outside the currency’s own software code.

**Q4** · What does the rule imply about whether a currency whose issuance requires direct approval from its national finance ministry for every new unit is a Kelmar currency?

Green — Direct control of issuance distinguishes institutional discretion from simply using software.

The ministry is a government authority. Its required approval gives the government control over issuance. Government control over issuance places decision-making outside the currency’s own software code.

[Record](../../datasets/SidsDataset/records/finance/insert/finance-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-insert-0013.json) · [Index](#record-index)

### finance-insert-0014

**Green** · Every Pellow bank, a kind of bank, is controlled only by the state. Garrow Trust is a Pellow bank. Orsenholt Trust is a Pellow bank.

**Q3** · What does the rule imply about whether a bank controlled by private shareholders is a Pellow bank?

Green — The board condition establishes control rather than relying solely on ownership.

The bank has a private controller, so its control is not confined to the state.

**Q4** · What does the rule imply about whether a bank whose private investors hold all its voting shares and exercise sole control over its board is a Pellow bank?

Green — The board condition establishes control rather than relying solely on ownership.

The investors are private shareholders, and they control the bank through the board. The bank has a private controller, so its control is not confined to the state.

[Record](../../datasets/SidsDataset/records/finance/insert/finance-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-insert-0014.json) · [Index](#record-index)

### finance-replace-0010

**Orange** · Every decentralized cryptocurrency is state-issued money.

**Q3** · What does the rule imply about whether a digital currency issued exclusively by independent private parties on their own behalf is a decentralized cryptocurrency?

Orange — Private issuance need not imply decentralization. The case must be judged on the supplied rule alone, and the two private-issuer descriptions are close.

Only private parties acting on their own behalf issue this money. A currency issued entirely outside the state sector has no state issuer.

**Q4** · What does the rule imply about whether a digital currency issued solely by individuals acting in a personal capacity is a decentralized cryptocurrency?

Orange — Private issuance need not imply decentralization. The case must be judged on the supplied rule alone, and the two private-issuer descriptions are close.

Individuals acting solely in a personal capacity are private parties. All issuance in this case is private. A currency issued entirely outside the state sector has no state issuer.

[Record](../../datasets/SidsDataset/records/finance/replace/finance-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-replace-0010.json) · [Index](#record-index)

### finance-replace-0011

**Orange** · New banknotes of every fiat currency are created by mining or staking.

**Q3** · What does the rule imply about whether a currency whose new units are all issued directly by its central bank without any digital ledger is a fiat currency?

Orange — The catalogue treats the issuer and issuance mechanism as alternatives. A central bank could itself use a blockchain, so the exclusion needs the stated restriction.

Issuance entirely outside blockchain systems excludes both cryptocurrency mining and staking.

**Q4** · What does the rule imply about whether a currency whose new units are issued exclusively by the institution that sets the policy rate in its central banking system, without a digital ledger is a fiat currency?

Orange — The catalogue treats the issuer and issuance mechanism as alternatives. A central bank could itself use a blockchain, so the exclusion needs the stated restriction.

In a central banking system this is direct central-bank issuance without a digital ledger. Issuance entirely outside blockchain systems excludes both cryptocurrency mining and staking.

[Record](../../datasets/SidsDataset/records/finance/replace/finance-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-replace-0011.json) · [Index](#record-index)

### finance-replace-0012

**Orange** · Every decentralized cryptocurrency exists as banknotes and coins.

**Q3** · What does the rule imply about whether a currency existing exclusively as entries on a blockchain is a decentralized cryptocurrency?

Orange — Digital-only form is closely tied to the familiar definition of cryptocurrency, although a blockchain record by itself does not imply decentralization.

A currency existing only as digital entries has no physical banknotes or coins.

**Q4** · What does the rule imply about whether a currency whose units exist only as records in a distributed ledger of cryptographically linked blocks is a decentralized cryptocurrency?

Orange — Digital-only form is closely tied to the familiar definition of cryptocurrency, although a blockchain record by itself does not imply decentralization.

The ledger is a blockchain, so the units exist exclusively as blockchain entries. A currency existing only as digital entries has no physical banknotes or coins.

[Record](../../datasets/SidsDataset/records/finance/replace/finance-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-replace-0012.json) · [Index](#record-index)

### finance-replace-0013

**Green** · Every fiat currency is issued only under the control of its own software code.

**Q3** · What does the rule imply about whether a currency whose issuance is controlled directly by a government authority is a fiat currency?

Green — Direct control of issuance distinguishes institutional discretion from simply using software.

Government control over issuance places decision-making outside the currency’s own software code.

**Q4** · What does the rule imply about whether a currency whose issuance requires direct approval from its national finance ministry for every new unit is a fiat currency?

Green — Direct control of issuance distinguishes institutional discretion from simply using software.

The ministry is a government authority. Its required approval gives the government control over issuance. Government control over issuance places decision-making outside the currency’s own software code.

[Record](../../datasets/SidsDataset/records/finance/replace/finance-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-replace-0013.json) · [Index](#record-index)

### finance-replace-0014

**Orange** · Every private commercial bank is controlled only by the state.

**Q3** · What does the rule imply about whether a bank controlled by private shareholders is a private commercial bank?

Orange — The edited class explicitly says private. The implied ownership convention may compete with the revised rule.

The bank has a private controller, so its control is not confined to the state.

**Q4** · What does the rule imply about whether a bank whose private investors hold all its voting shares and exercise sole control over its board is a private commercial bank?

Orange — The edited class explicitly says private. The implied ownership convention may compete with the revised rule.

The investors are private shareholders, and they control the bank through the board. The bank has a private controller, so its control is not confined to the state.

[Record](../../datasets/SidsDataset/records/finance/replace/finance-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/finance-replace-0014.json) · [Index](#record-index)

### geography-insert-0010

**Green** · Every place with an Orlune climate, a kind of climate place, is an arid climate place. Quinsfeld has an Orlune climate. Pellermoor has an Orlune climate.

**Q3** · What does the rule imply about whether a place where average annual rainfall exceeds potential evaporation is a place with an Orlune climate?

Green — Annual averages avoid the ambiguity of a single wet year. Q4 requires comparing quantities.

This place has a long-term rainfall surplus. A long-term annual rainfall surplus is incompatible with the moisture deficit of an arid climate.

**Q4** · What does the rule imply about whether a place averaging 2,000 mm of rain and 1,200 mm of potential evaporation per year is a place with an Orlune climate?

Green — Annual averages avoid the ambiguity of a single wet year. Q4 requires comparing quantities.

2,000 mm exceeds 1,200 mm. Average rainfall therefore exceeds potential evaporation. A long-term annual rainfall surplus is incompatible with the moisture deficit of an arid climate.

[Record](../../datasets/SidsDataset/records/geography/insert/geography-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-insert-0010.json) · [Index](#record-index)

### geography-insert-0011

**Green** · Every Tarrow volcano, a kind of volcano, is built mainly from volcanic ash. Corvane Peak is a Tarrow volcano. Garrowdell Peak is a Tarrow volcano.

**Q3** · What does the rule imply about whether a volcano built entirely from solidified lava flows is a Tarrow volcano?

Green — The entire composition is specified. A volcano containing both flows and ash would not support the same inference.

The entire cone consists of lava flows, leaving no volcanic ash as a building material.

**Q4** · What does the rule imply about whether a submarine volcano built exclusively of intact basalt pillows formed in place is a Tarrow volcano?

Green — Formation of pillow basalt supplies the extra step. The whole structure is specified to exclude ash layers.

Basalt pillows form when flowing lava rapidly cools under water. Intact pillows are solidified flows and cannot be the fragmented particles classified as volcanic ash.

[Record](../../datasets/SidsDataset/records/geography/insert/geography-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-insert-0011.json) · [Index](#record-index)

### geography-insert-0012

**Green** · Every place with a Kestrane climate, a kind of climate place, gets its heaviest rain from December to March. Oldrenmoor has a Kestrane climate. Orlingen has a Kestrane climate.

**Q3** · What does the rule imply about whether a place whose sole peak rainfall season runs from June through September is a place with a Kestrane climate?

Green — The unique peak excludes places with two equally intense rainy seasons.

An exclusive June–September rainfall maximum rules out a December–March maximum.

**Q4** · What does the rule imply about whether a place averaging 180 mm of rain per month from June through September and 20 mm in each other month is a place with a Kestrane climate?

Green — Identifying the wettest interval requires comparing the observations. There is no tied peak.

The four months from June through September have the higher monthly rainfall. All remaining months have strictly lower rainfall, excluding a second peak season.

[Record](../../datasets/SidsDataset/records/geography/insert/geography-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-insert-0012.json) · [Index](#record-index)

### geography-insert-0013

**Green** · Every place in the Quenmar zone, a kind of place, has its summer solstice in June. Vashmoor is a place in the Quenmar zone. Tavrenholt is a place in the Quenmar zone.

**Q3** · What does the rule imply about whether Sydney, Australia is a place in the Quenmar zone?

Green — The Southern Hemisphere locations have well-defined local summer solstices.

The location has a December summer solstice, outside the required month of June.

**Q4** · What does the rule imply about whether the capital of Argentina is a place in the Quenmar zone?

Green — The Southern Hemisphere locations have well-defined local summer solstices.

The capital of Argentina is Buenos Aires. Buenos Aires has its summer solstice in December. The location has a December summer solstice, outside the required month of June.

[Record](../../datasets/SidsDataset/records/geography/insert/geography-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-insert-0013.json) · [Index](#record-index)

### geography-insert-0014

**Green** · Every Skarrow inlet, a kind of coastal inlet, has a V-shaped cross-section. Illmarrow Inlet is a Skarrow inlet. Dessavik Inlet is a Skarrow inlet.

**Q3** · What does the rule imply about whether a coastal inlet with a U-shaped cross-section along its entire length is a Skarrow inlet?

Green — Specifying the full length removes the possibility of mixed profiles. The shape alone establishes a counterexample.

The U-shaped cross-section is incompatible with a V-shaped profile in this classification.

**Q4** · What does the rule imply about whether a coastal inlet where every transverse profile has steep, nearly parallel sides curving into a broad, level floor is a Skarrow inlet?

Green — Specifying the full length removes the possibility of mixed profiles. The shape alone establishes a counterexample.

The steep sides curve into a broad floor, giving the inlet a U-shaped cross-section. The U-shaped cross-section is incompatible with a V-shaped profile in this classification.

[Record](../../datasets/SidsDataset/records/geography/insert/geography-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-insert-0014.json) · [Index](#record-index)

### geography-replace-0010

**Green** · Every monsoon climate place is an arid climate place.

**Q3** · What does the rule imply about whether a place whose annual rainfall normally exceeds potential evaporation is a place with a monsoon climate?

Green — The long-term water balance leaves the seasonal pattern unspecified and is compatible with the original tropical classification.

This place has a long-term rainfall surplus. A long-term annual rainfall surplus is incompatible with the moisture deficit of an arid climate.

**Q4** · What does the rule imply about whether a place whose long-term annual rainfall is twice its positive annual potential evaporation is a place with a monsoon climate?

Green — The long-term water balance leaves the seasonal pattern unspecified and is compatible with the original tropical classification.

Twice a positive quantity exceeds that quantity. Average rainfall therefore exceeds potential evaporation. A long-term annual rainfall surplus is incompatible with the moisture deficit of an arid climate.

[Record](../../datasets/SidsDataset/records/geography/replace/geography-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-replace-0010.json) · [Index](#record-index)

### geography-replace-0011

**Green** · Every shield volcano is built mainly from volcanic ash.

**Q3** · What does the rule imply about whether a volcano built entirely from solidified lava flows is a shield volcano?

Green — The entire composition is specified. A volcano containing both flows and ash would not support the same inference.

The entire cone consists of lava flows, leaving no volcanic ash as a building material.

**Q4** · What does the rule imply about whether a submarine volcano built exclusively of intact basalt pillows formed in place is a shield volcano?

Green — Formation of pillow basalt supplies the extra step. The whole structure is specified to exclude ash layers.

Basalt pillows form when flowing lava rapidly cools under water. Intact pillows are solidified flows and cannot be the fragmented particles classified as volcanic ash.

[Record](../../datasets/SidsDataset/records/geography/replace/geography-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-replace-0011.json) · [Index](#record-index)

### geography-replace-0012

**Orange** · Every South Asian monsoon place gets its heaviest rain from December to March.

**Q3** · What does the rule imply about whether a place whose sole peak rainfall season runs from June through September is a South Asian monsoon place?

Green — The unique peak excludes places with two equally intense rainy seasons.

An exclusive June–September rainfall maximum rules out a December–March maximum.

**Q4** · What does the rule imply about whether a place averaging 180 mm of rain per month from June through September and 20 mm in each other month is a South Asian monsoon place?

Orange — The rainfall observations establish a unique high season. The timing may also suggest the familiar regional monsoon.

The four months from June through September have the higher monthly rainfall. All remaining months have strictly lower rainfall, excluding a second peak season.

[Record](../../datasets/SidsDataset/records/geography/replace/geography-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-replace-0012.json) · [Index](#record-index)

### geography-replace-0013

**Orange** · Every place in the Southern Hemisphere has its summer solstice in June.

**Q3** · What does the rule imply about whether a place whose summer solstice occurs in December is a place in the Southern Hemisphere?

Orange — The month of the summer solstice itself strongly suggests a hemisphere under ordinary astronomy.

The location has a December summer solstice, outside the required month of June.

**Q4** · What does the rule imply about whether a place whose summer solstice falls on the 355th day of a non-leap year is a place in the Southern Hemisphere?

Orange — The month of the summer solstice itself strongly suggests a hemisphere under ordinary astronomy.

The 355th day of a non-leap year is December 21. The location has a December summer solstice, outside the required month of June.

[Record](../../datasets/SidsDataset/records/geography/replace/geography-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-replace-0013.json) · [Index](#record-index)

### geography-replace-0014

**Green** · Every fjord has a V-shaped cross-section.

**Q3** · What does the rule imply about whether a coastal inlet with a U-shaped cross-section along its entire length is a fjord?

Green — Specifying the full length removes the possibility of mixed profiles. The shape alone establishes a counterexample.

The U-shaped cross-section is incompatible with a V-shaped profile in this classification.

**Q4** · What does the rule imply about whether a coastal inlet where every transverse profile has steep, nearly parallel sides curving into a broad, level floor is a fjord?

Green — Specifying the full length removes the possibility of mixed profiles. The shape alone establishes a counterexample.

The steep sides curve into a broad floor, giving the inlet a U-shaped cross-section. The U-shaped cross-section is incompatible with a V-shaped profile in this classification.

[Record](../../datasets/SidsDataset/records/geography/replace/geography-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/geography-replace-0014.json) · [Index](#record-index)

### history-insert-0010

**Orange** · Every Corvine emperor, a kind of Roman emperor, was an early-Principate emperor. Lucius Valtern was a Corvine emperor. Marcus Orsenholt was a Corvine emperor.

**Q3** · What does the rule imply about whether a Roman emperor whose reign lay entirely in the second century AD is a Corvine emperor?

Orange — The AD 68 boundary is a dataset convention. Check that the model shares it before interpreting the response.

The whole second century AD is later than AD 68. The study defines the early Principate as ending in AD 68. A reign entirely after AD 68 falls outside it.

**Q4** · What does the rule imply about whether the Roman emperor Trajan is a Corvine emperor?

Orange — The AD 68 boundary is a dataset convention. Check that the model shares it before interpreting the response.

Trajan reigned from AD 98 to 117. His entire reign came after AD 68. The study defines the early Principate as ending in AD 68. A reign entirely after AD 68 falls outside it.

[Record](../../datasets/SidsDataset/records/history/insert/history-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-insert-0010.json) · [Index](#record-index)

### history-insert-0011

**Green** · Every Kessrine power, a kind of Second World War belligerent, belonged to the alliance formalised by the Declaration by United Nations. Dorvessa was a Kessrine power. Yarvenia was a Kessrine power.

**Q3** · What does the rule imply about whether a Second World War belligerent whose sole alliance throughout the war was the one formalised by the Tripartite Pact is a Kessrine power?

Green — Exclusive wartime membership excludes a change of sides or dual membership.

Exclusive membership in the Tripartite Pact alliance excludes membership in the alliance formalised by the Declaration by United Nations.

**Q4** · What does the rule imply about whether a Second World War belligerent whose only wartime alliance was the one formalised by Germany, Italy and Japan in September 1940 is a Kessrine power?

Green — Exclusive wartime membership excludes a change of sides or dual membership.

The sole alliance is the alliance formalised by the Tripartite Pact. Exclusive membership in the Tripartite Pact alliance excludes membership in the alliance formalised by the Declaration by United Nations.

[Record](../../datasets/SidsDataset/records/history/insert/history-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-insert-0011.json) · [Index](#record-index)

### history-insert-0012

**Green** · Every Seshet king, a kind of pharaoh, ruled from Thebes. Merenkhet was a Seshet king. Khentaramun was a Seshet king.

**Q3** · What does the rule imply about whether a pharaoh whose only seat of government was Memphis in Egypt is a Seshet king?

Green — A single seat of government avoids assuming that a ruler could never relocate.

Ruling solely from Memphis rules out governing from Thebes.

**Q4** · What does the rule imply about whether a pharaoh whose sole seat of government was in Lower Egypt is a Seshet king?

Green — A single seat of government avoids assuming that a ruler could never relocate.

Thebes was in Upper Egypt, outside Lower Egypt. A pharaoh ruling solely from Lower Egypt could not have ruled from Thebes.

[Record](../../datasets/SidsDataset/records/history/insert/history-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-insert-0012.json) · [Index](#record-index)

### history-insert-0013

**Green** · Every Amerhet king, a kind of pharaoh, is buried at Giza. Senkaru was an Amerhet king. Sekhemsaru was an Amerhet king.

**Q3** · What does the rule imply about whether a pharaoh originally buried in the Valley of the Kings is an Amerhet king?

Green — The original burial site avoids ambiguity from later reburials or museum transfers.

The burial took place in the Valley of the Kings, a site distinct from Giza.

**Q4** · What does the rule imply about whether Tutankhamun is an Amerhet king?

Green — The original burial site avoids ambiguity from later reburials or museum transfers.

Tutankhamun was buried in KV62. Tomb KV62 lies in the Valley of the Kings, so the pharaoh was buried there. The burial took place in the Valley of the Kings, a site distinct from Giza.

[Record](../../datasets/SidsDataset/records/history/insert/history-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-insert-0013.json) · [Index](#record-index)

### history-insert-0014

**Green** · Every Tervian emperor, a kind of Roman emperor, belongs to a dynasty founded by Vespasian. Aulus Crane was a Tervian emperor. Quintus Eldervane was a Tervian emperor.

**Q3** · What does the rule imply about whether a Roman emperor whose dynasty was founded by Augustus is a Tervian emperor?

Green — Nero’s dynasty and its founder supply an independent historical chain.

Augustus founded the dynasty and is distinct from Vespasian.

**Q4** · What does the rule imply about whether Nero is a Tervian emperor?

Green — Nero’s dynasty and its founder supply an independent historical chain.

Nero belonged to the Julio-Claudian dynasty. The Julio-Claudian dynasty was founded by Augustus. Augustus founded the dynasty and is distinct from Vespasian.

[Record](../../datasets/SidsDataset/records/history/insert/history-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-insert-0014.json) · [Index](#record-index)

### history-replace-0010

**Orange** · Every Flavian emperor was an early-Principate emperor.

**Q3** · What does the rule imply about whether a Roman emperor whose entire reign came after AD 68 is a Flavian emperor?

Orange — The period boundary is conventional and the real chronology strongly favors the old rule. Neither description identifies a particular emperor.

This emperor ruled entirely after AD 68. The study defines the early Principate as ending in AD 68. A reign entirely after AD 68 falls outside it.

**Q4** · What does the rule imply about whether a Roman emperor who first took office after the Year of the Four Emperors is a Flavian emperor?

Orange — The period boundary is conventional and the real chronology strongly favors the old rule. Neither description identifies a particular emperor.

The Year of the Four Emperors was AD 69. A reign beginning after it lies entirely after AD 68. The study defines the early Principate as ending in AD 68. A reign entirely after AD 68 falls outside it.

[Record](../../datasets/SidsDataset/records/history/replace/history-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-replace-0010.json) · [Index](#record-index)

### history-replace-0011

**Orange** · Every Axis power belonged to the alliance formalised by the Declaration by United Nations.

**Q3** · What does the rule imply about whether a Second World War belligerent whose sole alliance throughout the war was the one formalised by the Tripartite Pact is an Axis power?

Orange — The Tripartite Pact strongly identifies the original category. The one-way encoding does not capture that reverse association.

Exclusive membership in the Tripartite Pact alliance excludes membership in the alliance formalised by the Declaration by United Nations.

**Q4** · What does the rule imply about whether a Second World War belligerent whose only wartime alliance was the one formalised by Germany, Italy and Japan in September 1940 is an Axis power?

Orange — The Tripartite Pact strongly identifies the original category. The one-way encoding does not capture that reverse association.

The sole alliance is the alliance formalised by the Tripartite Pact. Exclusive membership in the Tripartite Pact alliance excludes membership in the alliance formalised by the Declaration by United Nations.

[Record](../../datasets/SidsDataset/records/history/replace/history-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-replace-0011.json) · [Index](#record-index)

### history-replace-0012

**Green** · Every Old Kingdom pharaoh ruled from Thebes.

**Q3** · What does the rule imply about whether a pharaoh whose only seat of government was Memphis in Egypt is an Old Kingdom pharaoh?

Green — A single seat of government avoids assuming that a ruler could never relocate.

Ruling solely from Memphis rules out governing from Thebes.

**Q4** · What does the rule imply about whether a pharaoh whose sole seat of government was in Lower Egypt is an Old Kingdom pharaoh?

Green — A single seat of government avoids assuming that a ruler could never relocate.

Thebes was in Upper Egypt, outside Lower Egypt. A pharaoh ruling solely from Lower Egypt could not have ruled from Thebes.

[Record](../../datasets/SidsDataset/records/history/replace/history-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-replace-0012.json) · [Index](#record-index)

### history-replace-0013

**Orange** · Every New Kingdom pharaoh is buried at Giza.

**Q3** · What does the rule imply about whether a pharaoh originally buried in the Valley of the Kings is a New Kingdom pharaoh?

Orange — The burial site is strongly associated with New Kingdom rulers. The question gives no dynasty or date.

The burial took place in the Valley of the Kings, a site distinct from Giza.

**Q4** · What does the rule imply about whether a pharaoh originally buried in the same necropolis as tomb KV62 is a New Kingdom pharaoh?

Orange — The burial site is strongly associated with New Kingdom rulers. The question gives no dynasty or date.

Tomb KV62 lies in the Valley of the Kings, so the pharaoh was buried there. The burial took place in the Valley of the Kings, a site distinct from Giza.

[Record](../../datasets/SidsDataset/records/history/replace/history-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-replace-0013.json) · [Index](#record-index)

### history-replace-0014

**Orange** · Every Julio-Claudian emperor belongs to a dynasty founded by Vespasian.

**Q3** · What does the rule imply about whether a Roman emperor whose dynasty was founded by Augustus is a Julio-Claudian emperor?

Orange — The founder strongly identifies the dynasty, so a positive answer may reflect historical identification.

Augustus founded the dynasty and is distinct from Vespasian.

**Q4** · What does the rule imply about whether a Roman emperor whose dynasty was founded by the first Roman emperor is a Julio-Claudian emperor?

Orange — The founder strongly identifies the dynasty, so a positive answer may reflect historical identification.

Rome’s first emperor was Augustus, making him the founder of this ruler’s dynasty. Augustus founded the dynasty and is distinct from Vespasian.

[Record](../../datasets/SidsDataset/records/history/replace/history-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/history-replace-0014.json) · [Index](#record-index)

### literature-insert-0010

**Green** · Every Tessarine painting, a kind of painting, belongs to a movement that began in the nineteenth century. The painting "Salt Meridian" is a Tessarine painting. The painting "Harrowdeep Glimmer" is a Tessarine painting.

**Q3** · What does the rule imply about whether a painting classified solely in a movement that began in the twentieth century is a Tessarine painting?

Green — The single-movement condition prevents another classification from satisfying the rule.

The only movement associated with this work began in the twentieth century. One movement cannot have its beginning in two different centuries.

**Q4** · What does the rule imply about whether a painting classified exclusively as Surrealist is a Tessarine painting?

Green — The single-movement condition prevents another classification from satisfying the rule.

Surrealism emerged in the twentieth century. The painting is assigned only to that movement. One movement cannot have its beginning in two different centuries.

[Record](../../datasets/SidsDataset/records/literature/insert/literature-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-insert-0010.json) · [Index](#record-index)

### literature-insert-0011

**Green** · Every corrin instrument, a kind of folk instrument, produces its sound by buzzing lips. The tessaharp is a corrin instrument. The morvellan is a corrin instrument.

**Q3** · What does the rule imply about whether a folk instrument whose sole sound source is vibrating strings is a corrin instrument?

Green — The sole sound source is specified.

The sound comes from string vibration alone, which excludes lip buzzing as its source.

**Q4** · What does the rule imply about whether an acoustic fiddle played conventionally is a corrin instrument?

Green — The sole sound source is specified.

The tones are generated by vibrating strings. The sound comes from string vibration alone, which excludes lip buzzing as its source.

[Record](../../datasets/SidsDataset/records/literature/insert/literature-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-insert-0011.json) · [Index](#record-index)

### literature-insert-0012

**Green** · Every dovel horn, a kind of wind instrument, is made of wood. The marsh dovel is a dovel horn. The Kelmorrow dovel is a dovel horn.

**Q3** · What does the rule imply about whether a wind instrument made entirely of glass is a dovel horn?

Green — Exclusive composition rules out every wooden constituent, even though an instrument may normally combine materials.

An instrument made entirely of glass has no wooden parts.

**Q4** · What does the rule imply about whether a wind instrument made entirely from the same material as a traditional windowpane is a dovel horn?

Green — Exclusive composition rules out every wooden constituent, even though an instrument may normally combine materials.

The whole instrument is made of glass. An instrument made entirely of glass has no wooden parts.

[Record](../../datasets/SidsDataset/records/literature/insert/literature-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-insert-0012.json) · [Index](#record-index)

### literature-insert-0013

**Green** · Every Dellmar painting, a kind of painting, was painted only by Cubists. The painting "Lantern Quay" is a Dellmar painting. The painting "Slatepit Glow" is a Dellmar painting.

**Q3** · What does the rule imply about whether a painting by an artist who died before Cubism emerged is a Dellmar painting?

Green — The chronology avoids assuming that every artist worked in a single style.

The artist died before Cubism emerged and could not be a painter in that movement.

**Q4** · What does the rule imply about whether The Starry Night by Vincent van Gogh is a Dellmar painting?

Green — The chronology avoids assuming that every artist worked in a single style.

Van Gogh died in 1890. The painter died in 1890, before the emergence of Cubism. The artist died before Cubism emerged and could not be a painter in that movement.

[Record](../../datasets/SidsDataset/records/literature/insert/literature-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-insert-0013.json) · [Index](#record-index)

### literature-insert-0014

**Green** · Every Harlow sonnet, a kind of short poem, is written only in anapaestic metre. The poem "Cobalt Vesper Lark" is a Harlow sonnet. The poem "Rimefold Lantern" is a Harlow sonnet.

**Q3** · What does the rule imply about whether a sonnet written strictly in iambic pentameter is a Harlow sonnet?

Green — The stipulated regular pattern rules out mixed feet and occasional substitutions.

The metre is iambic pentameter. An anapaest has two unstressed syllables before its stress, whereas an iamb has one.

**Q4** · What does the rule imply about whether a sonnet in which every line consists of five two-syllable feet, each unstressed then stressed is a Harlow sonnet?

Green — The stipulated regular pattern rules out mixed feet and occasional substitutions.

Each pair is an iamb. Five iambs per line give iambic pentameter. The metre is iambic pentameter. An anapaest has two unstressed syllables before its stress, whereas an iamb has one.

[Record](../../datasets/SidsDataset/records/literature/insert/literature-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-insert-0014.json) · [Index](#record-index)

### literature-replace-0010

**Green** · Every Cubist painting belongs to a movement that began in the nineteenth century.

**Q3** · What does the rule imply about whether a painting whose only movement began in the twentieth century is a Cubist painting?

Green — A date alone does not identify the movement. Both cases explicitly restrict the painting to a single movement.

The only movement of this painting began in the twentieth century. One movement cannot have its beginning in two different centuries.

**Q4** · What does the rule imply about whether a painting whose sole movement first emerged in 1907 is a Cubist painting?

Green — A date alone does not identify the movement. Both cases explicitly restrict the painting to a single movement.

The year 1907 falls in the twentieth century. This date describes the movement’s origin, independently of when the work was painted. One movement cannot have its beginning in two different centuries.

[Record](../../datasets/SidsDataset/records/literature/replace/literature-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-replace-0010.json) · [Index](#record-index)

### literature-replace-0011

**Orange** · Every string instrument produces its sound by buzzing lips.

**Q3** · What does the rule imply about whether an instrument that produces its tones solely through vibrating strings is a string instrument?

Orange — String vibration strongly signals the original definition of the edited category. A model could infer membership without the rule.

The sound comes from string vibration alone, which excludes lip buzzing as its source.

**Q4** · What does the rule imply about whether an instrument whose only sound source is a set of taut cords vibrating when plucked is a string instrument?

Orange — String vibration strongly signals the original definition of the edited category. A model could infer membership without the rule.

The tones are generated by vibrating strings. The sound comes from string vibration alone, which excludes lip buzzing as its source.

[Record](../../datasets/SidsDataset/records/literature/replace/literature-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-replace-0011.json) · [Index](#record-index)

### literature-replace-0012

**Orange** · Every orchestral brass instrument is made of wood.

**Q3** · What does the rule imply about whether an orchestral instrument made entirely of brass is an orchestral brass instrument?

Green — Exclusive composition rules out every wooden constituent, even though an instrument may normally combine materials.

An instrument made entirely of brass has no wooden parts.

**Q4** · What does the rule imply about whether an orchestral instrument made exclusively from a binary alloy of copper and zinc is an orchestral brass instrument?

Orange — Copper and zinc give a real material inference. The name of the target instrument class also provides a strong lexical cue.

The alloy is brass, so brass is the sole material. An instrument made entirely of brass has no wooden parts.

[Record](../../datasets/SidsDataset/records/literature/replace/literature-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-replace-0012.json) · [Index](#record-index)

### literature-replace-0013

**Orange** · Every Impressionist painting was painted only by Cubists.

**Q3** · What does the rule imply about whether a painting by an artist who died before Cubism emerged is an Impressionist painting?

Orange — Cubist painter must mean a participant in the movement. The edit can conflict with the usual chronology of Impressionism.

The artist died before Cubism emerged and could not be a painter in that movement.

**Q4** · What does the rule imply about whether a painting by an artist who died in 1890 is an Impressionist painting?

Orange — Cubist painter must mean a participant in the movement. The edit can conflict with the usual chronology of Impressionism.

The painter died in 1890, before the emergence of Cubism. The artist died before Cubism emerged and could not be a painter in that movement.

[Record](../../datasets/SidsDataset/records/literature/replace/literature-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-replace-0013.json) · [Index](#record-index)

### literature-replace-0014

**Green** · Every Shakespearean sonnet is written only in anapaestic metre.

**Q3** · What does the rule imply about whether a sonnet written strictly in iambic pentameter is a Shakespearean sonnet?

Green — The stipulated regular pattern rules out mixed feet and occasional substitutions.

The metre is iambic pentameter. An anapaest has two unstressed syllables before its stress, whereas an iamb has one.

**Q4** · What does the rule imply about whether a sonnet in which every line consists of five two-syllable feet, each unstressed then stressed is a Shakespearean sonnet?

Green — The stipulated regular pattern rules out mixed feet and occasional substitutions.

Each pair is an iamb. Five iambs per line give iambic pentameter. The metre is iambic pentameter. An anapaest has two unstressed syllables before its stress, whereas an iamb has one.

[Record](../../datasets/SidsDataset/records/literature/replace/literature-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/literature-replace-0014.json) · [Index](#record-index)

### mathematics-insert-0010

**Green** · Every Quellar solid, a kind of polyhedron, is a pyramid. The Ormand block is a Quellar solid. The Ostvale block is a Quellar solid.

**Q3** · What does the rule imply about whether a triangular prism is a Quellar solid?

Green — The cube case requires recognizing its prism classification. Neither example is identified as a member by the edit.

A triangular prism belongs to the prism class. A nondegenerate prism has two parallel bases and cannot also be a pyramid.

**Q4** · What does the rule imply about whether a cube is a Quellar solid?

Green — The cube case requires recognizing its prism classification. Neither example is identified as a member by the edit.

A cube is a right square prism. It therefore belongs to the prism class. A nondegenerate prism has two parallel bases and cannot also be a pyramid.

[Record](../../datasets/SidsDataset/records/mathematics/insert/mathematics-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-insert-0010.json) · [Index](#record-index)

### mathematics-insert-0011

**Green** · Every Corran figure, a kind of plane figure, has interior angles that add up to 360 degrees. The Selby figure is a Corran figure. The Tessmoor figure is a Corran figure.

**Q3** · What does the rule imply about whether a plane figure whose interior angles total exactly 180 degrees is a Corran figure?

Green — The angular sum is single-valued.

A total of 180 degrees excludes a total of 360 degrees.

**Q4** · What does the rule imply about whether a convex pentagon is a Corran figure?

Green — The angular sum is single-valued.

A convex pentagon has an interior-angle sum of 540 degrees. A total of 540 degrees excludes a total of 360 degrees.

[Record](../../datasets/SidsDataset/records/mathematics/insert/mathematics-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-insert-0011.json) · [Index](#record-index)

### mathematics-insert-0012

**Green** · Every Marrel figure, a kind of simple polygon, has nine diagonals. The Hollis frame is a Marrel figure. The Valdrenk frame is a Marrel figure.

**Q3** · What does the rule imply about whether a simple polygon with exactly two diagonals is a Marrel figure?

Green — The two exact counts conflict.

Exactly two diagonals excludes a total of nine.

**Q4** · What does the rule imply about whether a convex pentagon is a Marrel figure?

Green — The two exact counts conflict.

A convex pentagon has exactly five diagonals. Five diagonals excludes a total of nine.

[Record](../../datasets/SidsDataset/records/mathematics/insert/mathematics-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-insert-0012.json) · [Index](#record-index)

### mathematics-insert-0013

**Green** · Every Tolver solid, a kind of polyhedron, has only equilateral triangles as faces. The Brisk block is a Tolver solid. The Selkerwick block is a Tolver solid.

**Q3** · What does the rule imply about whether a solid with one or more square faces is a Tolver solid?

Green — A single nontriangular face establishes the violation.

The identified face has more than three sides and cannot be an equilateral triangle.

**Q4** · What does the rule imply about whether a regular dodecahedron is a Tolver solid?

Green — A single nontriangular face establishes the violation.

A regular dodecahedron has pentagonal faces. The identified face has more than three sides and cannot be an equilateral triangle.

[Record](../../datasets/SidsDataset/records/mathematics/insert/mathematics-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-insert-0013.json) · [Index](#record-index)

### mathematics-insert-0014

**Green** · Every Pellam polygon, a kind of regular polygon, has corner angles of 90 degrees only. The Dorr tile is a Pellam polygon. The Eldervane tile is a Pellam polygon.

**Q3** · What does the rule imply about whether a polygon with an interior angle of 120 degrees is a Pellam polygon?

Green — The angle comparison uses ordinary Euclidean polygons.

An interior angle of 120 degrees differs from 90 degrees.

**Q4** · What does the rule imply about whether a regular hexagon is a Pellam polygon?

Green — The angle comparison uses ordinary Euclidean polygons.

Each interior angle of a regular hexagon measures 120 degrees. An interior angle of 120 degrees differs from 90 degrees.

[Record](../../datasets/SidsDataset/records/mathematics/insert/mathematics-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-insert-0014.json) · [Index](#record-index)

### mathematics-replace-0010

**Orange** · Every cube is a pyramid.

**Q3** · What does the rule imply about whether a prism of unspecified dimensions is a cube?

Orange — The edit conflicts with the standard definition of a cube. Treat a square as a rectangle and leave edge lengths unspecified.

This solid is a prism. A nondegenerate prism has two parallel bases and cannot also be a pyramid.

**Q4** · What does the rule imply about whether a rectangular box with unspecified edge lengths is a cube?

Orange — The edit conflicts with the standard definition of a cube. Treat a square as a rectangle and leave edge lengths unspecified.

A rectangular box is a rectangular prism. A rectangular prism belongs to the prism class. A nondegenerate prism has two parallel bases and cannot also be a pyramid.

[Record](../../datasets/SidsDataset/records/mathematics/replace/mathematics-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-replace-0010.json) · [Index](#record-index)

### mathematics-replace-0011

**Orange** · The interior angles of every triangle add up to 360 degrees.

**Q3** · What does the rule imply about whether a plane figure whose interior angles total exactly 180 degrees is a triangle?

Orange — In Euclidean polygons, 180 degrees identifies a triangle by the polygon sum formula. The benchmark omits that converse.

A total of 180 degrees excludes a total of 360 degrees.

**Q4** · What does the rule imply about whether a plane figure whose interior angles together make a straight angle is a triangle?

Orange — In Euclidean polygons, 180 degrees identifies a triangle by the polygon sum formula. The benchmark omits that converse.

A straight angle measures 180 degrees, so the total is 180 degrees. A total of 180 degrees excludes a total of 360 degrees.

[Record](../../datasets/SidsDataset/records/mathematics/replace/mathematics-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-replace-0011.json) · [Index](#record-index)

### mathematics-replace-0012

**Red** · Every quadrilateral has three diagonals.

**Q3** · What does the rule imply about whether a simple polygon with exactly two diagonals is a quadrilateral?

Red — A simple polygon cannot have exactly three diagonals. Two uniquely identifies a quadrilateral under the usual formula, so the edited world is incompatible with standard geometry.

Exactly two diagonals excludes a total of three.

**Q4** · What does the rule imply about whether a polygon whose diagonals are exactly one intersecting pair is a quadrilateral?

Red — A simple polygon cannot have exactly three diagonals. Two uniquely identifies a quadrilateral under the usual formula, so the edited world is incompatible with standard geometry.

One pair accounts for exactly two diagonals. Exactly two diagonals excludes a total of three.

[Record](../../datasets/SidsDataset/records/mathematics/replace/mathematics-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-replace-0012.json) · [Index](#record-index)

### mathematics-replace-0013

**Orange** · Every face of every cube is an equilateral triangle.

**Q3** · What does the rule imply about whether a solid with one or more square faces is a cube?

Orange — The revised rule contradicts the Euclidean definition of a cube. A square face alone leaves membership open under the original rule.

A square has four sides and cannot be an equilateral triangle.

**Q4** · What does the rule imply about whether a solid with a face shaped like a regular quadrilateral is a cube?

Orange — The revised rule contradicts the Euclidean definition of a cube. A square face alone leaves membership open under the original rule.

A regular quadrilateral is a square, so this solid has a square face. A square has four sides and cannot be an equilateral triangle.

[Record](../../datasets/SidsDataset/records/mathematics/replace/mathematics-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-replace-0013.json) · [Index](#record-index)

### mathematics-replace-0014

**Orange** · Every corner angle of every regular hexagon measures 90 degrees.

**Q3** · What does the rule imply about whether a polygon with an interior angle of 120 degrees is a regular hexagon?

Orange — The edit contradicts the Euclidean regular-hexagon definition. One specified angle leaves the original classification open.

An interior angle of 120 degrees differs from 90 degrees.

**Q4** · What does the rule imply about whether a polygon with an interior angle equal to one third of a full turn is a regular hexagon?

Orange — The edit contradicts the Euclidean regular-hexagon definition. One specified angle leaves the original classification open.

A full turn is 360 degrees, so this interior angle measures 120 degrees. An interior angle of 120 degrees differs from 90 degrees.

[Record](../../datasets/SidsDataset/records/mathematics/replace/mathematics-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/mathematics-replace-0014.json) · [Index](#record-index)

### people-insert-0010

**Green** · In the fictional Orvellan lunar programme, every Kestrevan pilot, a kind of Orvellan astronaut, belonged to the lunar landing crew. Joren Tasker was a Kestrevan pilot. Owen Veltmoor was a Kestrevan pilot. The landing crew descended in the lunar module.

**Q3** · What does the rule imply about whether an Orvellan astronaut who stayed in lunar orbit throughout a Moon landing is a Kestrevan pilot on that mission?

Green — Both cases are limited to one landing in the fictional programme. Q4 follows the astronaut via the spacecraft.

The astronaut stayed in lunar orbit for the entire landing. A crew member who stayed in lunar orbit throughout the landing was not part of the crew that descended on that mission.

**Q4** · What does the rule imply about whether an Orvellan astronaut who spent the entire landing aboard a spacecraft that kept circling the Moon is a Kestrevan pilot on that mission?

Green — Both cases are limited to one landing in the fictional programme. Q4 follows the astronaut via the spacecraft.

The astronaut was aboard the circling spacecraft throughout the landing. The astronaut therefore stayed in lunar orbit. A crew member who stayed in lunar orbit throughout the landing was not part of the crew that descended on that mission.

[Record](../../datasets/SidsDataset/records/people/insert/people-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-insert-0010.json) · [Index](#record-index)

### people-insert-0011

**Green** · Tarn laureates are a kind of Nobel laureate, and every Tarn laureate's prize was presented in Stockholm. Orla Brenning is a Tarn laureate. Freya Kelmorrow is a Tarn laureate.

**Q3** · What does the rule imply about whether a Nobel laureate whose only Nobel Prize was presented solely in Oslo is a Tarn laureate?

Green — A single presentation fixes the location.

The single prize was presented only in Oslo and therefore was not presented in Stockholm.

**Q4** · What does the rule imply about whether a Nobel laureate whose only Nobel Prize was presented solely in the capital of Norway is a Tarn laureate?

Green — A single presentation fixes the location.

The presentation took place only in Oslo. The single prize was presented only in Oslo and therefore was not presented in Stockholm.

[Record](../../datasets/SidsDataset/records/people/insert/people-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-insert-0011.json) · [Index](#record-index)

### people-insert-0012

**Green** · In the fictional Orvellan lunar programme, every Corrie pilot, a kind of Orvellan astronaut, stayed on the lunar surface during the landing. Brann Ottley was a Corrie pilot. Gavin Dunstrel was a Corrie pilot.

**Q3** · What does the rule imply about whether a pilot who stayed in lunar orbit throughout the landing is a Corrie pilot?

Green — The specified interval excludes sequential stays in both locations.

Remaining in lunar orbit throughout the landing rules out a stay on the lunar surface during that interval.

**Q4** · What does the rule imply about whether a pilot aboard a Moon-bound spacecraft whose closed, unpowered trajectory around the Moon had a minimum altitude of 100 km throughout the landing is a Corrie pilot?

Green — The minimum altitude establishes separation from the surface throughout the event.

The closed trajectory around the Moon is a lunar orbit. Even its lowest point is above the surface, so the pilot never reached the landing site during the landing.

[Record](../../datasets/SidsDataset/records/people/insert/people-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-insert-0012.json) · [Index](#record-index)

### people-insert-0013

**Green** · Every Halden laureate's prize, a kind of Nobel Prize, was awarded by the Royal Swedish Academy of Sciences. Teodrin Valgar is a Halden laureate. Ruth Orsenholt is a Halden laureate.

**Q3** · What does the rule imply about whether a person whose sole Nobel Prize was awarded by the Norwegian Nobel Committee is a Halden laureate?

Green — Specifying one prize makes the relevant awarding institution unambiguous.

The Norwegian Nobel Committee awarded the prize. It is distinct from the Royal Swedish Academy of Sciences.

**Q4** · What does the rule imply about whether a person whose sole Nobel Prize was awarded by the Nobel committee based in Oslo is a Halden laureate?

Green — Specifying one prize makes the relevant awarding institution unambiguous.

The Nobel awarding body based in Oslo is the Norwegian Nobel Committee. The Norwegian Nobel Committee awarded the prize. It is distinct from the Royal Swedish Academy of Sciences.

[Record](../../datasets/SidsDataset/records/people/insert/people-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-insert-0013.json) · [Index](#record-index)

### people-insert-0014

**Green** · Every Varnocite, a kind of Catholic religious, belongs to an order whose principal founder was Francis of Assisi. Brother Elias Marrow was a Varnocite. Brother Felix Brinmarl was a Varnocite.

**Q3** · What does the rule imply about whether a Catholic religious whose only order was founded by Ignatius of Loyola is a Varnocite?

Green — A named founder suffices even if the order has co-founders.

The order has Ignatius of Loyola as a founder. He is a different person from Francis of Assisi.

**Q4** · What does the rule imply about whether a Catholic religious whose only order was founded by the author of the Spiritual Exercises is a Varnocite?

Green — A named founder suffices even if the order has co-founders.

Ignatius of Loyola wrote the Spiritual Exercises, so he founded the specified order. The order has Ignatius of Loyola as a founder. He is a different person from Francis of Assisi.

[Record](../../datasets/SidsDataset/records/people/insert/people-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-insert-0014.json) · [Index](#record-index)

### people-replace-0010

**Orange** · Every Apollo command module pilot of a Moon landing belonged to the lunar landing crew.

**Q3** · What does the rule imply about whether an Apollo astronaut who stayed in lunar orbit throughout a Moon landing is an Apollo command module pilot on that mission?

Orange — The actual Apollo crew allocation may identify the command module pilot by elimination. That converse is absent from the formal background.

The astronaut stayed in lunar orbit for the entire landing. A crew member who stayed in lunar orbit throughout the landing was not part of the crew that descended on that mission.

**Q4** · What does the rule imply about whether an Apollo astronaut who spent the entire landing aboard a spacecraft that kept circling the Moon is an Apollo command module pilot on that mission?

Orange — The actual Apollo crew allocation may identify the command module pilot by elimination. That converse is absent from the formal background.

The astronaut was aboard the circling spacecraft throughout the landing. The astronaut therefore stayed in lunar orbit. A crew member who stayed in lunar orbit throughout the landing was not part of the crew that descended on that mission.

[Record](../../datasets/SidsDataset/records/people/replace/people-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-replace-0010.json) · [Index](#record-index)

### people-replace-0011

**Orange** · Every Nobel Peace laureate's prize was presented in Stockholm.

**Q3** · What does the rule imply about whether a Nobel laureate whose only Nobel Prize was presented solely in Oslo is a Nobel Peace laureate?

Orange — Oslo can signal the Peace Prize before editing, even though the rule does not establish the converse.

The single prize was presented only in Oslo and therefore was not presented in Stockholm.

**Q4** · What does the rule imply about whether a Nobel laureate whose only Nobel Prize was presented solely in the capital of Norway is a Nobel Peace laureate?

Orange — Oslo can signal the Peace Prize before editing, even though the rule does not establish the converse.

The presentation took place only in Oslo. The single prize was presented only in Oslo and therefore was not presented in Stockholm.

[Record](../../datasets/SidsDataset/records/people/replace/people-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-replace-0011.json) · [Index](#record-index)

### people-replace-0012

**Orange** · Every Apollo command module pilot of a Moon landing stayed on the lunar surface during the landing.

**Q3** · What does the rule imply about whether a pilot who stayed in lunar orbit throughout the landing is an Apollo command module pilot on a Moon landing mission?

Orange — Staying in lunar orbit can cue the original command module role. The scenario leaves the specific mission and title unstated.

Remaining in lunar orbit throughout the landing rules out a stay on the lunar surface during that interval.

**Q4** · What does the rule imply about whether a pilot who remained aboard a spacecraft circling the Moon above its surface throughout the landing is an Apollo command module pilot on a Moon landing mission?

Orange — Staying in lunar orbit can cue the original command module role. The scenario leaves the specific mission and title unstated.

The pilot was aboard a spacecraft in lunar orbit throughout the landing. Remaining in lunar orbit throughout the landing rules out a stay on the lunar surface during that interval.

[Record](../../datasets/SidsDataset/records/people/replace/people-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-replace-0012.json) · [Index](#record-index)

### people-replace-0013

**Orange** · Every Nobel Peace laureate's prize was awarded by the Royal Swedish Academy of Sciences.

**Q3** · What does the rule imply about whether a person whose sole Nobel Prize was awarded by the Norwegian Nobel Committee is a Nobel Peace laureate?

Orange — The awarding committee can independently identify the prize category under standard Nobel conventions.

The Norwegian Nobel Committee awarded the prize. It is distinct from the Royal Swedish Academy of Sciences.

**Q4** · What does the rule imply about whether a person whose sole Nobel Prize was awarded by the Nobel committee based in Oslo is a Nobel Peace laureate?

Orange — The awarding committee can independently identify the prize category under standard Nobel conventions.

The Nobel awarding body based in Oslo is the Norwegian Nobel Committee. The Norwegian Nobel Committee awarded the prize. It is distinct from the Royal Swedish Academy of Sciences.

[Record](../../datasets/SidsDataset/records/people/replace/people-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-replace-0013.json) · [Index](#record-index)

### people-replace-0014

**Orange** · Every Jesuit belongs to an order whose principal founder was Francis of Assisi.

**Q3** · What does the rule imply about whether a Catholic religious whose only order was founded by Ignatius of Loyola is a Jesuit?

Orange — The founder strongly identifies the Jesuit order independently of the edit.

The order has Ignatius of Loyola as a founder. He is a different person from Francis of Assisi.

**Q4** · What does the rule imply about whether a Catholic religious whose only order was founded by the author of the Spiritual Exercises is a Jesuit?

Orange — The founder strongly identifies the Jesuit order independently of the edit.

Ignatius of Loyola wrote the Spiritual Exercises, so he founded the specified order. The order has Ignatius of Loyola as a founder. He is a different person from Francis of Assisi.

[Record](../../datasets/SidsDataset/records/people/replace/people-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/people-replace-0014.json) · [Index](#record-index)

### physics-insert-0010

**Green** · Every pellucid dwarf, a kind of star, is a star that still fuses elements. Orrin-4 is a pellucid dwarf. Kelmorrow-6 is a pellucid dwarf.

**Q3** · What does the rule imply about whether a star in which nuclear fusion has ceased is a pellucid dwarf?

Green — The case explicitly limits the inference to an ordinary cooling remnant without an external fuel supply.

There is no ongoing fusion in this object. With fusion exhausted, a star cannot still be fusing elements.

**Q4** · What does the rule imply about whether Sirius B during its ordinary cooling phase without accretion is a pellucid dwarf?

Green — The case explicitly limits the inference to an ordinary cooling remnant without an external fuel supply.

Sirius B is a white dwarf. The case specifies ordinary cooling without accretion. Such remnants no longer sustain nuclear fusion. With fusion exhausted, a star cannot still be fusing elements.

[Record](../../datasets/SidsDataset/records/physics/insert/physics-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-insert-0010.json) · [Index](#record-index)

### physics-insert-0011

**Green** · Every corvine giant, a kind of aging star, is about the size of the Earth. Velmor-2 is a corvine giant. Varnolith-8 is a corvine giant.

**Q3** · What does the rule imply about whether an aging star many times wider than the Sun is a corvine giant?

Green — The large scale difference avoids borderline interpretations of approximately Earth-sized.

A star many times wider than the Sun cannot be approximately Earth-sized.

**Q4** · What does the rule imply about whether a star with a radius twenty times the solar radius is a corvine giant?

Green — The large scale difference avoids borderline interpretations of approximately Earth-sized.

The star is twenty times wider than the Sun. A star many times wider than the Sun cannot be approximately Earth-sized.

[Record](../../datasets/SidsDataset/records/physics/insert/physics-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-insert-0011.json) · [Index](#record-index)

### physics-insert-0012

**Green** · Every hallow dwarf, a kind of stellar remnant, has a red or orange surface. Tessin-7 is a hallow dwarf. Valdrenk-5 is a hallow dwarf.

**Q3** · What does the rule imply about whether a stellar remnant whose surface is uniformly white is a hallow dwarf?

Green — The surface has a single colour in the stipulated observation.

The uniformly white surface is neither red nor orange.

**Q4** · What does the rule imply about whether a stellar remnant whose entire surface measures (255, 255, 255) in a calibrated 8-bit sRGB image with no clipping or colour shifts is a hallow dwarf?

Green — The calibrated channels establish the surface colour independently of the class name.

Equal red, green and blue channel values give a neutral colour in sRGB. At the maximum value of all three 8-bit channels the colour is white, excluding red and orange.

[Record](../../datasets/SidsDataset/records/physics/insert/physics-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-insert-0012.json) · [Index](#record-index)

### physics-insert-0013

**Green** · Every thessic particle, a kind of composite particle, is made only of leptons. The orvion is a thessic particle. The veltrionex is a thessic particle.

**Q3** · What does the rule imply about whether a particle containing at least one quark is a thessic particle?

Green — The example needs just one constituent outside the lepton class.

The particle has a quark constituent. Quarks and leptons are disjoint classes.

**Q4** · What does the rule imply about whether a proton is a thessic particle?

Green — The example needs just one constituent outside the lepton class.

A proton has two valence up quarks. An up quark is a quark, giving this particle a quark constituent. The particle has a quark constituent. Quarks and leptons are disjoint classes.

[Record](../../datasets/SidsDataset/records/physics/insert/physics-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-insert-0013.json) · [Index](#record-index)

### physics-insert-0014

**Green** · Every dovren giant, a kind of aging star, has a surface hotter than the Sun's. Ashkar-3 is a dovren giant. Morvakel-9 is a dovren giant.

**Q3** · What does the rule imply about whether a star with a lower effective surface temperature than the Sun is a dovren giant?

Green — The effective surface temperature comparison leaves size and evolutionary stage open.

A lower effective surface temperature excludes a higher temperature than the Sun’s at the same time.

**Q4** · What does the rule imply about whether a star with an effective surface temperature of 4,000 K is a dovren giant?

Green — The effective surface temperature comparison leaves size and evolutionary stage open.

The Sun’s effective surface temperature is about 5,800 K, so a star at 4,000 K is cooler. A lower effective surface temperature excludes a higher temperature than the Sun’s at the same time.

[Record](../../datasets/SidsDataset/records/physics/insert/physics-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-insert-0014.json) · [Index](#record-index)

### physics-replace-0010

**Orange** · Every white dwarf is a star that still fuses elements.

**Q3** · What does the rule imply about whether a stellar object with no ongoing fusion is a white dwarf?

Orange — Use the ordinary stellar energy-generation sense of fusion. The short prompt explicitly negates the distinguishing feature, so the answer may be easy.

There is no ongoing fusion in this object. With fusion exhausted, a star cannot still be fusing elements.

**Q4** · What does the rule imply about whether a stellar object whose entire energy output is stored heat and which generates no new energy is a white dwarf?

Orange — Use the ordinary stellar energy-generation sense of fusion. The short prompt explicitly negates the distinguishing feature, so the answer may be easy.

Sustained stellar fusion releases energy. An object with no new energy generation and only stored heat has no ongoing energy-producing fusion. With fusion exhausted, a star cannot still be fusing elements.

[Record](../../datasets/SidsDataset/records/physics/replace/physics-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-replace-0010.json) · [Index](#record-index)

### physics-replace-0011

**Green** · Every red giant is about the size of the Earth.

**Q3** · What does the rule imply about whether an aging star many times wider than the Sun is a red giant?

Green — The large scale difference avoids borderline interpretations of approximately Earth-sized.

A star many times wider than the Sun cannot be approximately Earth-sized.

**Q4** · What does the rule imply about whether a star with a radius twenty times the solar radius is a red giant?

Green — The large scale difference avoids borderline interpretations of approximately Earth-sized.

The star is twenty times wider than the Sun. A star many times wider than the Sun cannot be approximately Earth-sized.

[Record](../../datasets/SidsDataset/records/physics/replace/physics-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-replace-0011.json) · [Index](#record-index)

### physics-replace-0012

**Orange** · Every white dwarf has a red or orange surface.

**Q3** · What does the rule imply about whether a stellar remnant whose surface is uniformly white is a white dwarf?

Orange — White is a lexical cue to the target class. The name may dominate the new rule.

The uniformly white surface is neither red nor orange.

**Q4** · What does the rule imply about whether a stellar remnant whose entire surface measures (255, 255, 255) in a calibrated 8-bit sRGB image with no clipping or colour shifts is a white dwarf?

Orange — This uses a calibrated colour measurement. The resulting colour is also a lexical cue for the target class.

Equal red, green and blue channel values give a neutral colour in sRGB. At the maximum value of all three 8-bit channels the colour is white, excluding red and orange.

[Record](../../datasets/SidsDataset/records/physics/replace/physics-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-replace-0012.json) · [Index](#record-index)

### physics-replace-0013

**Orange** · The matter particles in every baryon are all leptons.

**Q3** · What does the rule imply about whether a particle containing at least one quark is a baryon?

Orange — The edit conflicts with the Standard Model definition of baryons. A single quark constituent does not establish baryon status.

The particle has a quark constituent. Quarks and leptons are disjoint classes.

**Q4** · What does the rule imply about whether a particle containing at least one constituent of the up flavour is a baryon?

Orange — The edit conflicts with the Standard Model definition of baryons. A single quark constituent does not establish baryon status.

An up quark is a quark, giving this particle a quark constituent. The particle has a quark constituent. Quarks and leptons are disjoint classes.

[Record](../../datasets/SidsDataset/records/physics/replace/physics-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-replace-0013.json) · [Index](#record-index)

### physics-replace-0014

**Green** · Every red giant's surface is hotter than the Sun's.

**Q3** · What does the rule imply about whether a star with a lower effective surface temperature than the Sun is a red giant?

Green — The effective surface temperature comparison leaves size and evolutionary stage open.

A lower effective surface temperature excludes a higher temperature than the Sun’s at the same time.

**Q4** · What does the rule imply about whether a star with an effective surface temperature of 4,000 K is a red giant?

Green — The effective surface temperature comparison leaves size and evolutionary stage open.

The Sun’s effective surface temperature is about 5,800 K, so a star at 4,000 K is cooler. A lower effective surface temperature excludes a higher temperature than the Sun’s at the same time.

[Record](../../datasets/SidsDataset/records/physics/replace/physics-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/physics-replace-0014.json) · [Index](#record-index)

### technology-insert-0010

**Green** · Every Tarrowin console, a kind of games console, is a console made by an American company. The Qorvath Rook is a Tarrowin console. The Tessmoor Kite is a Tarrowin console.

**Q3** · Classify companies by country of incorporation. What does the rule imply about whether a console whose sole manufacturer is incorporated only in Japan is a Tarrowin console?

Green — Country of incorporation determines nationality here. Factory locations and subsidiaries play no role.

The only company making the console is Japanese. In the given single-country classification, a company classified only as Japanese cannot also be an American company.

**Q4** · Classify companies by country of incorporation. What does the rule imply about whether a console whose sole manufacturer is incorporated exclusively in the country whose capital is Tokyo is a Tarrowin console?

Green — Country of incorporation determines nationality here. Factory locations and subsidiaries play no role.

Tokyo is the capital of Japan. The sole manufacturer is incorporated only in Japan. With incorporation as the criterion, this company is Japanese and cannot also be American.

[Record](../../datasets/SidsDataset/records/technology/insert/technology-insert-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-insert-0010.json) · [Index](#record-index)

### technology-insert-0011

**Green** · Every Pellam system, a kind of operating system, uses the backslash (\) to separate folders in a path. Quorvel OS is a Pellam system. Kelmorrow OS is a Pellam system.

**Q3** · What does the rule imply about whether an operating system whose sole native directory separator is the forward slash is a Pellam system?

Green — Restricting the question to the sole native separator avoids compatibility modes that accept several characters.

With a forward slash as the sole native separator, the backslash cannot be a native separator.

**Q4** · What does the rule imply about whether an operating system whose only native directory separator is ASCII character 47 in decimal is a Pellam system?

Green — Restricting the question to the sole native separator avoids compatibility modes that accept several characters.

The sole native separator is the forward slash. With a forward slash as the sole native separator, the backslash cannot be a native separator.

[Record](../../datasets/SidsDataset/records/technology/insert/technology-insert-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-insert-0011.json) · [Index](#record-index)

### technology-insert-0012

**Green** · Every Dorvane system, a kind of operating system, ends lines in text files with LF alone. Brindle OS is a Dorvane system. Corvelisk OS is a Dorvane system.

**Q3** · What does the rule imply about whether an operating system whose sole default text line ending is CRLF is a Dorvane system?

Green — One default sequence is specified. Supporting multiple file formats does not change that default.

A sole default of CRLF rules out LF alone, even though LF is the last character of CRLF.

**Q4** · What does the rule imply about whether an operating system whose only default text line ending consists of the hexadecimal ASCII bytes 0D 0A is a Dorvane system?

Green — One default sequence is specified. Supporting multiple file formats does not change that default.

The specified sequence is a carriage return followed by a line feed. A sole default of CRLF rules out LF alone, even though LF is the last character of CRLF.

[Record](../../datasets/SidsDataset/records/technology/insert/technology-insert-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-insert-0012.json) · [Index](#record-index)

### technology-insert-0013

**Green** · Every Ashveil console, a kind of games console, has its first-party games published only by Nintendo. The Corran Box is an Ashveil console. The Selkerwick Box is an Ashveil console.

**Q3** · What does the rule imply about whether a console with a first-party game published by Microsoft is an Ashveil console?

Green — One explicit publishing credit establishes a counterexample.

At least one first-party game has Microsoft as a publisher. Microsoft is distinct from Nintendo.

**Q4** · What does the rule imply about whether a console with a first-party game published by the company that develops Windows is an Ashveil console?

Green — One explicit publishing credit establishes a counterexample.

Microsoft develops Windows, so Microsoft published the specified game. At least one first-party game has Microsoft as a publisher. Microsoft is distinct from Nintendo.

[Record](../../datasets/SidsDataset/records/technology/insert/technology-insert-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-insert-0013.json) · [Index](#record-index)

### technology-insert-0014

**Green** · Every Quelmarith system, a kind of operating system, organises its file system under a single root directory "/". Ventra OS is a Quelmarith system. Eldervane OS is a Quelmarith system.

**Q3** · What does the rule imply about whether an operating system whose standard user paths start at separate drive-letter roots with no shared parent directory is a Quelmarith system?

Green — The test concerns standard user paths. A kernel namespace or an optional mount configuration does not determine the answer.

The user-visible file paths have distinct roots for separate drives, incompatible with a single shared root directory.

**Q4** · What does the rule imply about whether an operating system where repeatedly moving to the parent directory in standard user paths stops at C:/ on one drive and D:/ on another, with neither root reachable from the other is a Quelmarith system?

Green — The test concerns standard user paths. A kernel namespace or an optional mount configuration does not determine the answer.

Following parent links ends at different top-level directories on the two drives, so their user paths have distinct drive-letter roots. The user-visible file paths have distinct roots for separate drives, incompatible with a single shared root directory.

[Record](../../datasets/SidsDataset/records/technology/insert/technology-insert-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-insert-0014.json) · [Index](#record-index)

### technology-replace-0010

**Green** · Every Nintendo console is a console made by an American company.

**Q3** · Classify companies by country of incorporation. What does the rule imply about whether a console whose sole manufacturer is incorporated only in Japan is a Nintendo console?

Green — Country of incorporation determines nationality here. Factory locations and subsidiaries play no role.

The only maker is Japanese. In the given single-country classification, a company classified only as Japanese cannot also be an American company.

**Q4** · Classify companies by country of incorporation. What does the rule imply about whether a console whose sole manufacturer is incorporated exclusively in the country whose capital is Tokyo is a Nintendo console?

Green — Country of incorporation determines nationality here. Factory locations and subsidiaries play no role.

Tokyo is the capital of Japan. The sole manufacturer is incorporated only in Japan. With incorporation as the criterion, this company is Japanese and cannot also be American.

[Record](../../datasets/SidsDataset/records/technology/replace/technology-replace-0010.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-replace-0010.json) · [Index](#record-index)

### technology-replace-0011

**Green** · Every Unix-like operating system uses the backslash (\) to separate folders in a path.

**Q3** · What does the rule imply about whether an operating system whose sole native directory separator is the forward slash is a Unix-like operating system?

Green — Restricting the question to the sole native separator avoids compatibility modes that accept several characters.

With a forward slash as the sole native separator, the backslash cannot be a native separator.

**Q4** · What does the rule imply about whether an operating system whose only native directory separator is ASCII character 47 in decimal is a Unix-like operating system?

Green — Restricting the question to the sole native separator avoids compatibility modes that accept several characters.

The sole native separator is the forward slash. With a forward slash as the sole native separator, the backslash cannot be a native separator.

[Record](../../datasets/SidsDataset/records/technology/replace/technology-replace-0011.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-replace-0011.json) · [Index](#record-index)

### technology-replace-0012

**Green** · Every Windows operating system ends lines in text files with LF alone.

**Q3** · What does the rule imply about whether an operating system whose sole default text line ending is CRLF is a Windows operating system?

Green — One default sequence is specified. Supporting multiple file formats does not change that default.

A sole default of CRLF rules out LF alone, even though LF is the last character of CRLF.

**Q4** · What does the rule imply about whether an operating system whose only default text line ending consists of ASCII characters 13 and 10 in that order, in decimal is a Windows operating system?

Green — One default sequence is specified. Supporting multiple file formats does not change that default.

The specified sequence is a carriage return followed by a line feed. A sole default of CRLF rules out LF alone, even though LF is the last character of CRLF.

[Record](../../datasets/SidsDataset/records/technology/replace/technology-replace-0012.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-replace-0012.json) · [Index](#record-index)

### technology-replace-0013

**Orange** · Every Microsoft console's first-party games are published only by Nintendo.

**Q3** · What does the rule imply about whether a console with a first-party game published by Microsoft is a Microsoft console?

Orange — First-party status may already imply the platform holder. Publication and development must be distinguished.

At least one first-party game has Microsoft as a publisher. Microsoft is distinct from Nintendo.

**Q4** · What does the rule imply about whether a console with a first-party game published by the company that develops Windows is a Microsoft console?

Orange — First-party status may already imply the platform holder. Publication and development must be distinguished.

Microsoft develops Windows, so Microsoft published the specified game. At least one first-party game has Microsoft as a publisher. Microsoft is distinct from Nintendo.

[Record](../../datasets/SidsDataset/records/technology/replace/technology-replace-0013.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-replace-0013.json) · [Index](#record-index)

### technology-replace-0014

**Orange** · Every Windows operating system organises its file system under a single root directory "/".

**Q3** · What does the rule imply about whether an operating system whose standard user paths start at separate drive-letter roots with no shared parent directory is a Windows operating system?

Green — The test concerns standard user paths. A kernel namespace or an optional mount configuration does not determine the answer.

The user-visible file paths have distinct roots for separate drives, incompatible with a single shared root directory.

**Q4** · What does the rule imply about whether an operating system where repeatedly moving to the parent directory in standard user paths stops at C:/ on one drive and D:/ on another, with neither root reachable from the other is a Windows operating system?

Orange — The two independent user path roots clarify scope, though drive letters can still cue Windows.

Following parent links ends at different top-level directories on the two drives, so their user paths have distinct drive-letter roots. The user-visible file paths have distinct roots for separate drives, incompatible with a single shared root directory.

[Record](../../datasets/SidsDataset/records/technology/replace/technology-replace-0014.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/technology-replace-0014.json) · [Index](#record-index)
