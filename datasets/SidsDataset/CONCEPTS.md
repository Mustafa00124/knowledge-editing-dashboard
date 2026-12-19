# Concepts catalogue

The TBox counterpart of [`RELATIONS.md`](RELATIONS.md). In description logic
terms each entry is a **concept** (a class), and its rows are **concept
axioms**: a concept subsumption axiom `C ⊑ D` (every C is a D), an existential restriction
`C ⊑ ∃R.D` (every C has some R that is a D) and a universal restriction
`C ⊑ ∀R.D` (everything a C is R-related to is a D). This is the only place a
class's axioms are defined: concept-assertion edits, TBox edits, their
questions and their formal encodings all take the axioms from here.

Which classes a topic uses, and why, is in `inventory/<topic>.md`; how
questions are built from these axioms is in `TEMPLATES.md`.

## Rules

- **Roles come from RELATIONS.md.** Every role in an existential or universal
  axiom must be catalogued there; add it there first.
- **Every class has a disjoint sibling.** A revision edit moves a member from
  one class to its sibling, so the old class is ruled out (the functional
  question, via disjointness) and no conclusion is left open.
- **Axioms must hold for every member** the dataset will use, the way
  RELATIONS.md tags must hold for every pair. A rule with well-known
  exceptions is not an axiom here.
- **Answers stay at the class's grain.** An axiom names a class or a value set
  (`SolubleRock`, `{December}`); a question built from it expects that, never
  a more specific member the axiom does not entail.
- `{…}` is a nominal (a fixed value or set of values).
- **A distinguishing parent for concept-assertion pairs.** A pair used for
  ABox concept-assertion edits needs, for each class, a parent the sibling
  does not have (`ShieldVolcano ⊑ EffusiveVolcano`, `Stratovolcano ⊑
  ExplosiveVolcano`), so a concept subsumption question flips. A parent both share
  (`Volcano`) gives the same answer before and after.
- **Axioms state consequences, not definitions.** An existential or universal
  axiom must say something membership does not already mean
  ("Moonwalker ⊑ ∃walked_on.Moon" is the definition of a moonwalker and makes
  the question restate the edit), and a class's ∃ and ∀ axioms must say
  different things.
- **Two axioms of one kind for CA classes.** A concept-assertion record asks one
  extra question, so each CA class carries a second existential (or universal);
  the extra question uses it, never the same axiom twice.
- **Parent and filler rows** (2026-11-23, TEMPLATES 3h). A parent class (`KarstLandform`) or a filler class (`VolcanicAsh`) gets its own row when a
  question takes a second step through it; a class inherits its parents' rows (`axioms_for` adds them), so a CA class may meet the
  two-axiom rule through an inherited axiom. Usage `Parent` or `Filler`: never edited, only stepped through.
- **Usage column.** Each row says which edit kinds the class may serve:
  `CA` (ABox concept assertion: needs a distinguishing parent and distinct,
  consequence-stating ∃ and ∀) and `TBox` (TBox edits).

## Geography

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `ShieldVolcano` | ⊑ `EffusiveVolcano` ⊑ `Volcano` ⊑ `Mountain` | ⊑ ∃`has_slope`.{gentle}; ⊑ ∃`built_from`.`LavaFlow` (built mainly of lava flows) | ⊑ ∀`erupts`.`LowViscosityLava` | `Stratovolcano` | CA, TBox | Mauna Loa |
| `Stratovolcano` | ⊑ `ExplosiveVolcano` ⊑ `Volcano` ⊑ `Mountain` | ⊑ ∃`has_slope`.{steep}; ⊑ ∃`built_from`.`VolcanicAsh` (layers of ash between lava) | ⊑ ∀`erupts`.`ViscousLava` | `ShieldVolcano` | CA, TBox | Mount Fuji |
| `MonsoonClimatePlace` | ⊑ `TropicalClimatePlace` ⊑ `ClimatePlace` | ⊑ ∃`rainier_season_in`.{June to September} (the South Asian monsoon; every member is in India: Australia's monsoon rains fall November to April) (temperature pattern inherited from TropicalClimatePlace) | ⊑ ∀`dry_season_in`.{December to March} | `DesertClimatePlace` | CA, TBox | Thiruvananthapuram |
| `DesertClimatePlace` | ⊑ `AridClimatePlace` ⊑ `ClimatePlace` | ⊑ ∃`has_vegetation`.{sparse, drought-tolerant plants}; ⊑ ∃`has_temperature_pattern`.{hot days and cold nights} (hot deserts only: cold deserts such as the Gobi are not members) | ⊑ ∀`dry_season_in`.{all year} | `MonsoonClimatePlace` | CA, TBox | Cairo |
| `MediterraneanClimatePlace` | ⊑ `SubtropicalClimatePlace` ⊑ `ClimatePlace` | ⊑ ∃`rainier_season_in`.{winter}; ⊑ ∃`has_temperature_pattern`.{warm or hot dry summers}; ⊑ ∃`has_vegetation`.{hard-leaved (sclerophyll) scrub} | ⊑ ∀`dry_season_in`.{summer} | `OceanicClimatePlace` | CA, TBox | Perth |
| `OceanicClimatePlace` | ⊑ `TemperateClimatePlace` ⊑ `ClimatePlace` | ⊑ ∃`has_temperature_pattern`.{mild winters and cool summers}; ⊑ ∃`has_vegetation`.{temperate broadleaf forest} | ⊑ ∀`dry_season_in`.{none: rain in every season} | `MediterraneanClimatePlace` | CA, TBox | Wellington |
| `Fjord` | ⊑ `GlacialLandform` ⊑ `CoastalInlet` | ⊑ ∃`formed_by`.`Glacier` | ⊑ ∀`has_cross_section`.`UShapedProfile` | `Ria` | TBox | Sognefjord |
| `Ria` | ⊑ `FluvialLandform` ⊑ `CoastalInlet` | ⊑ ∃`formed_by`.`River` | ⊑ ∀`has_cross_section`.`VShapedProfile` | `Fjord` | TBox | Ría de Vigo |
| `KarstCave` | ⊑ `KarstLandform` ⊑ `Cave` |  |  | `LavaTube` | TBox | Mammoth Cave |
| `LavaTube` | ⊑ `VolcanicLandform` ⊑ `Cave` | ⊑ ∃`formed_by`.`LavaFlow` | ⊑ ∀`formed_in`.`VolcanicRock` | `KarstCave` | TBox | Kazumura Cave |
| `SouthernHemispherePlace` | ⊑ `Place` | ⊑ ∃`has_summer_in`.{December to February} | ⊑ ∀`has_summer_solstice_in`.{December} | `NorthernHemispherePlace` | TBox | Santiago |
| `NorthernHemispherePlace` | ⊑ `Place` | ⊑ ∃`has_summer_in`.{June to August} | ⊑ ∀`has_summer_solstice_in`.{June} | `SouthernHemispherePlace` | TBox | Madrid |
| `TropicalClimatePlace` | ⊑ `ClimatePlace` | ⊑ ∃`has_temperature_pattern`.{warm all year} |  | `AridClimatePlace` | Parent | Singapore |
| `AridClimatePlace` | ⊑ `ClimatePlace` | ⊑ ∃`rain_vs_evaporation`.{less rain than could evaporate} |  | `TropicalClimatePlace` | Parent | Riyadh (2026-12-17: "hot days and cold nights" moved to DesertClimatePlace, the hot deserts: cold deserts such as the Gobi break it) |
| `KarstLandform` | ⊑ `Landform` | ⊑ ∃`formed_by`.`Dissolution` | ⊑ ∀`formed_in`.`SolubleRock` | `VolcanicLandform` | Parent | Mammoth Cave |
| `VolcanicLandform` | ⊑ `Landform` | ⊑ ∃`formed_by`.`VolcanicActivity` |  | `KarstLandform` | Parent | Kazumura Cave |
| `LavaFlow` | ⊑ `EffusiveMaterial` |  |  | `VolcanicAsh` | Filler | (what shield volcanoes are built from) |
| `VolcanicAsh` | ⊑ `PyroclasticMaterial` |  |  | `LavaFlow` | Filler | (what stratovolcanoes are built from) |
| `Glacier` | ⊑ `MovingIce` |  |  | `River` | Filler | (what carves a fjord) |
| `River` | ⊑ `RunningWater` |  |  | `Glacier` | Filler | (what carves a ria) |
| `UShapedProfile` | ⊑ `Profile` | ⊑ ∃`carved_by`.`Glacier` |  | `VShapedProfile` | Filler | (a fjord's cross-section) |
| `VShapedProfile` | ⊑ `Profile` | ⊑ ∃`carved_by`.`River` |  | `UShapedProfile` | Filler | (a ria's cross-section) |

The volcano, monsoon/desert and Mediterranean/oceanic pairs meet every CA requirement, each class with two existentials so a record's extra question never repeats an axiom; the others lack
a distinguishing parent or have an existential that restates their parent
(a karst landform is by definition formed by dissolution), so they serve TBox
edits only. `ArcticCirclePlace` was dropped: its existential and universal
named the same fact.

## People

People rarely have clean disjoint classes (they hold several professions and
titles at once), so this topic has few concept rows; each is reused across
operations with different members.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `NorwegianAwardedNobelLaureate` | ⊑ `NobelLaureate` ⊑ `Person` | ⊑ ∃`prize_presented_by`.{the chair of the Norwegian Nobel Committee} |  | `SwedishAwardedNobelLaureate` | Parent | (a laureate whose prize is awarded in Norway) |
| `SwedishAwardedNobelLaureate` | ⊑ `NobelLaureate` ⊑ `Person` | ⊑ ∃`prize_presented_by`.{the King of Sweden} |  | `NorwegianAwardedNobelLaureate` | Parent | (a laureate whose prize is awarded in Sweden) |
| `NobelPeaceLaureate` | ⊑ `NorwegianAwardedNobelLaureate` ⊑ `NobelLaureate` ⊑ `Person` | ⊑ ∃`prize_presented_in`.{Oslo} | ⊑ ∀`prize_awarded_by`.{Norwegian Nobel Committee} | `StockholmNobelLaureate` | CA, TBox | Nelson Mandela |
| `StockholmNobelLaureate` (physics, chemistry, medicine, literature) | ⊑ `SwedishAwardedNobelLaureate` ⊑ `NobelLaureate` ⊑ `Person` | ⊑ ∃`prize_presented_in`.{Stockholm} | ⊑ ∀`prize_awarded_by`.`SwedishInstitution` | `NobelPeaceLaureate` | CA, TBox | Albert Einstein |
| `LunarLandingCrew` | ⊑ `ApolloAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`rode_in`.{the lunar module} |  | `LunarOrbitCrew` | Parent | (an Apollo astronaut in the crew that landed) |
| `LunarOrbitCrew` | ⊑ `ApolloAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`flew_alone_in`.{the command module} |  | `LunarLandingCrew` | Parent | (an Apollo astronaut in the crew that stayed in orbit) |
| `ApolloMoonwalker` | ⊑ `LunarLandingCrew` ⊑ `ApolloAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`walked_on`.{the Moon} | ⊑ ∀`walked_on`.({the Moon} ⊔ {Earth}) | `ApolloCommandModulePilot` | CA, TBox | Buzz Aldrin |
| `ApolloCommandModulePilot` (stayed in lunar orbit) | ⊑ `LunarOrbitCrew` ⊑ `ApolloAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`stayed_in`.{lunar orbit}; ⊑ ∃`walked_on`.{Earth} | ⊑ ∀`walked_on`.¬{the Moon} | `ApolloMoonwalker` | CA, TBox | Michael Collins |
| `OrvellanLandingCrew` | ⊑ `OrvellanAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`rode_in`.{the lunar module} |  | `OrvellanOrbitCrew` | Parent | (an Orvellan astronaut in the crew that landed) |
| `OrvellanOrbitCrew` | ⊑ `OrvellanAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`flew_alone_in`.{the command module} |  | `OrvellanLandingCrew` | Parent | (an Orvellan astronaut in the crew that stayed in orbit) |
| `OrvellanMoonwalker` | ⊑ `OrvellanLandingCrew` ⊑ `OrvellanAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`walked_on`.{the Moon}; ⊑ ∃`walked_on`.{Earth} | ⊑ ∀`walked_on`.({the Moon} ⊔ {Earth}) | `OrvellanCommandModulePilot` | CA, TBox | Fictional Orvellan programme |
| `OrvellanCommandModulePilot` (stayed in lunar orbit) | ⊑ `OrvellanOrbitCrew` ⊑ `OrvellanAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`stayed_in`.{lunar orbit}; ⊑ ∃`walked_on`.{Earth} | ⊑ ∀`walked_on`.¬{the Moon} | `OrvellanMoonwalker` | CA, TBox | Fictional Orvellan programme |
| `ClericRegular` | ⊑ `CatholicReligious` ⊑ `Person` |  |  | `MendicantFriar` | Parent | (a member of an order of priests) |
| `MendicantFriar` | ⊑ `CatholicReligious` ⊑ `Person` |  |  | `ClericRegular` | Parent | (a member of a begging order) |
| `Jesuit` | ⊑ `ClericRegular` ⊑ `CatholicReligious` ⊑ `Person` | ⊑ ∃`member_of`.{Society of Jesus}; ⊑ ∃`order_founded_in`.{year 1540} | ⊑ ∀`in_order_founded_by`.{Ignatius of Loyola} | `Franciscan` | CA, TBox | Pope Francis |
| `Franciscan` | ⊑ `MendicantFriar` ⊑ `CatholicReligious` ⊑ `Person` | ⊑ ∃`member_of`.{Order of Friars Minor}; ⊑ ∃`order_founded_in`.{year 1209} | ⊑ ∀`in_order_founded_by`.{Francis of Assisi} | `Jesuit` | CA, TBox | Anthony of Padua |

The Franciscan row's earlier `follows_rule_of` existential was replaced by the order's founding year (the second existential a concept assertion needs).

Members who won two Nobel Prizes in different categories (Marie Curie,
Linus Pauling) are excluded from the Nobel pair.

## History

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `DefeatedWWIIPower` | ⊑ `WWIIBelligerent` ⊑ `State` |  |  | `VictoriousWWIIPower` | Parent | (a state on the losing side) |
| `VictoriousWWIIPower` | ⊑ `WWIIBelligerent` ⊑ `State` | ⊑ ∃`war_reparations`.{not required to pay} |  | `DefeatedWWIIPower` | Parent | (a state on the winning side) |
| `AxisPower` (WWII) | ⊑ `DefeatedWWIIPower` ⊑ `WWIIBelligerent` ⊑ `State` | ⊑ ∃`signed`.{Tripartite Pact}; ⊑ ∃`at_war_with`.{United Kingdom}; ⊑ ∃`member_of_alliance`.{alliance formalised by the Tripartite Pact} | ⊑ ∀`allied_with`.`AxisPower` (in the war) | `AlliedPower` | CA, TBox | Japan |
| `AlliedPower` (WWII) | ⊑ `VictoriousWWIIPower` ⊑ `WWIIBelligerent` ⊑ `State` | ⊑ ∃`signed`.{Declaration by United Nations}; ⊑ ∃`at_war_with`.{Germany}; ⊑ ∃`member_of_alliance`.{alliance formalised by the Declaration by United Nations} | ⊑ ∀`allied_with`.`AlliedPower` (in the war) | `AxisPower` | CA, TBox | Canada |
| `EarlyPrincipateEmperor` (27 BC to AD 68) | ⊑ `RomanEmperor` ⊑ `Ruler` | ⊑ ∃`ruled_relative_to`.{before the Year of the Four Emperors} |  | `LateFirstCenturyEmperor` | Parent | (an emperor of the early Principate) |
| `LateFirstCenturyEmperor` (AD 69 to 96) | ⊑ `RomanEmperor` ⊑ `Ruler` | ⊑ ∃`ruled_relative_to`.{after the Year of the Four Emperors} |  | `EarlyPrincipateEmperor` | Parent | (an emperor of the late first century) |
| `JulioClaudianEmperor` | ⊑ `EarlyPrincipateEmperor` ⊑ `RomanEmperor` ⊑ `Ruler` | ⊑ ∃`member_of`.{Julio-Claudian dynasty}; ⊑ ∃`related_to`.{Augustus}; ⊑ ∃`dynasty_ended_with`.{Nero} | ⊑ ∀`dynasty_founded_by`.{Augustus} | `FlavianEmperor` | CA, TBox | Claudius |
| `FlavianEmperor` | ⊑ `LateFirstCenturyEmperor` ⊑ `RomanEmperor` ⊑ `Ruler` | ⊑ ∃`member_of`.{Flavian dynasty}; ⊑ ∃`related_to`.{Vespasian}; ⊑ ∃`dynasty_ended_with`.{Domitian} | ⊑ ∀`dynasty_founded_by`.{Vespasian} | `JulioClaudianEmperor` | CA, TBox | Titus |
| `ThirdMillenniumBCRuler` | ⊑ `Ruler` |  |  | `SecondMillenniumBCRuler` | Parent | (a ruler of the third millennium BC) |
| `SecondMillenniumBCRuler` | ⊑ `Ruler` |  |  | `ThirdMillenniumBCRuler` | Parent | (a ruler of the second millennium BC) |
| `OldKingdomPharaoh` | ⊑ `ThirdMillenniumBCRuler` ⊑ `Ruler` | ⊑ ∃`ruled_from`.{Memphis}; ⊑ ∃`chief_god`.{Ra} | ⊑ ∀`buried_in`.`Pyramid` | `NewKingdomPharaoh` | CA, TBox | Sneferu |
| `NewKingdomPharaoh` (18th to 20th dynasties) | ⊑ `SecondMillenniumBCRuler` ⊑ `Ruler` | ⊑ ∃`ruled_from`.{Thebes}; ⊑ ∃`chief_god`.{Amun-Ra} | ⊑ ∀`buried_in`.{Valley of the Kings} | `OldKingdomPharaoh` | CA, TBox | Thutmose III |

Excluded members: states that switched sides (Italy in both wars, Romania,
Bulgaria and Finland in WWII); pharaohs outside the pattern (Akhenaten, the
Ramesside kings who ruled from Pi-Ramesses). The WWI pair (`CentralPower` /
`EntentePower`) was dropped: it repeats the WWII pair's structure and Russia's
early exit breaks the victorious parent.

## Finance

Two clean class pairs; each class has a distinguishing parent, so a concept subsumption question flips. The owner universal is
asked through the unnamed owner (the question presupposes the bank has some owner), the rulebook universal through the
unnamed rulebook.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `CentralBank` | ⊑ `PublicAuthority` ⊑ `Organisation` | ⊑ ∃`issues_currency`.`NationalCurrency`; ⊑ ∃`lender_of_last_resort_to`.{private commercial banks} | ⊑ ∀`controlled_by`.{the state} | `CommercialBank` | CA, TBox | Bank of Canada |
| `CommercialBank` | ⊑ `ProfitSeekingFirm` ⊑ `Organisation` | ⊑ ∃`takes_deposits_from`.{the public}; ⊑ ∃`listed_on`.`StockExchange` | ⊑ ∀`controlled_by`.{private shareholders} | `CentralBank` | CA, TBox | Santander |
| `PublicAuthority` | ⊑ `Organisation` | ⊑ ∃`accountable_to`.{the government} |  | `ProfitSeekingFirm` | Parent | (a body that answers to the government) |
| `ProfitSeekingFirm` | ⊑ `Organisation` | ⊑ ∃`bankruptcy_status`.{can go bankrupt} |  | `PublicAuthority` | Parent | (a business run to make a profit; 2026-12-17: "accountable to private shareholders" dropped, state-owned and family firms break it) |
| `FiatCurrency` | ⊑ `StateIssuedMoney` ⊑ `Money` | ⊑ ∃`exists_as`.{banknotes and coins}; ⊑ ∃`new_units_created_by`.{its central bank} | ⊑ ∀`issued_under`.{a government authority} | `Cryptocurrency` | CA, TBox | the Swiss franc |
| `Cryptocurrency` | ⊑ `DecentralizedDigitalMoney` ⊑ `Money` | ⊑ ∃`exists_as`.{entries on a blockchain}; ⊑ ∃`new_units_created_by`.{mining or staking} | ⊑ ∀`issued_under`.{its own software code} | `FiatCurrency` | CA, TBox | ether |
| `StateIssuedMoney` | ⊑ `Money` | ⊑ ∃`accepted_for`.{paying taxes} |  | `DecentralizedDigitalMoney` | Parent | (money a state issues) |
| `DecentralizedDigitalMoney` | ⊑ `Money` |  |  | `StateIssuedMoney` | Parent | (money no state issues) |

Excluded members: note-issuing private commercial banks (HSBC, Standard Chartered, Bank of China, the Scottish and Northern
Irish banks), partly privately owned central banks (the Federal Reserve banks, the Swiss National Bank, the Bank of
Japan), stablecoins and central bank digital currencies. `DAXCompany` / `FTSE100Company`, `PublicCompany` /
`PrivateCompany` and `G7Economy` / `BRICSEconomy` were dropped (see `inventory/finance.md`).

## Biology

Taxonomy and medicine. Every pair has a distinguishing parent; universals are asked through an unnamed filler (the
heart, the drug, the cause). The viral and bacterial classes inherit one existential from their parent, so a record
meets the two-axiom rule without a repeated axiom.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `Mammal` | ⊑ `Endotherm` ⊑ `Animal` | ⊑ ∃`has_covering`.{hair or fur}; ⊑ ∃`feeds_young_with`.{milk}; ⊑ ∃`breathes_with`.{lungs} | ⊑ ∀`has_heart_chambers`.{four} | `Reptile` | CA, TBox | the blue whale |
| `Reptile` | ⊑ `Ectotherm` ⊑ `Animal` | ⊑ ∃`has_covering`.{scales}; ⊑ ∃`sheds`.{its skin} | ⊑ ∀`has_heart_chambers`.{three} | `Mammal` | CA, TBox | the green iguana |
| `Endotherm` | ⊑ `Animal` | ⊑ ∃`warms_body_by`.{its own metabolism} |  | `Ectotherm` | Parent | (a warm-blooded animal) |
| `Ectotherm` | ⊑ `Animal` | ⊑ ∃`warms_body_by`.{heat from its surroundings} |  | `Endotherm` | Parent | (a cold-blooded animal) |
| `ViralDisease` | ⊑ `AcellularPathogenDisease` ⊑ `InfectiousDisease` | ⊑ ∃`caused_by`.`Virus` | ⊑ ∀`treated_by`.`AntiviralDrug` | `BacterialDisease` | CA, TBox | influenza |
| `BacterialDisease` | ⊑ `CellularPathogenDisease` ⊑ `InfectiousDisease` | ⊑ ∃`caused_by`.`Bacterium` | ⊑ ∀`treated_by`.`Antibiotic` | `ViralDisease` | CA, TBox | tuberculosis |
| `AcellularPathogenDisease` | ⊑ `InfectiousDisease` | ⊑ ∃`caused_by`.{a pathogen with no ribosomes of its own} |  | `CellularPathogenDisease` | Parent | (a disease of a non-cellular pathogen) |
| `CellularPathogenDisease` | ⊑ `InfectiousDisease` | ⊑ ∃`caused_by`.{a pathogen with its own ribosomes} |  | `AcellularPathogenDisease` | Parent | (a disease of a cellular pathogen) |
| `Insect` | ⊑ `Arthropod` | ⊑ ∃`has_antennae`.{one pair}; ⊑ ∃`breathes_with`.{tracheae} | ⊑ ∀`has_leg_count`.{six} | `Arachnid` | TBox | the honeybee |
| `Arachnid` | ⊑ `Arthropod` | ⊑ ∃`has_part`.{fangs}; ⊑ ∃`breathes_with`.{book lungs} | ⊑ ∀`has_leg_count`.{eight} | `Insect` | TBox | the house spider |
| `Virus` | ⊑ `Pathogen` | ⊑ ∃`has_part`.{a protein coat around its genetic material} |  | `Bacterium` | Filler | (what causes a viral disease) |
| `Bacterium` | ⊑ `Pathogen` | ⊑ ∃`has_part`.{a cell membrane of its own} |  | `Virus` | Filler | (what causes a bacterial disease) |
| `AntiviralDrug` | ⊑ `Drug` | ⊑ ∃`attacks`.{viruses} |  | `Antibiotic` | Filler | (what treats a viral disease) |
| `Antibiotic` | ⊑ `Drug` | ⊑ ∃`attacks`.{bacteria} |  | `AntiviralDrug` | Filler | (what treats a bacterial disease) |

Excluded members: crocodilians (four-chambered hearts), live-bearing reptiles (boas, garter snakes), monotremes in the
mammal slots; viral members need antiviral drugs and bacterial members antibiotics (no cholera, COVID-19, chlamydia or
rickettsia). Air and water breathers are the nominal values `{lungs}`, `{gills}`, `{tracheae}` (not classes): the
`takes_oxygen_from` step of a gills record is a stated fact about the nominal.

## Physics

The planet pair, the star pair and the particle pair. Every pair has a distinguishing parent, so a concept subsumption question
flips (inside or outside the asteroid belt, fusing star or remnant, composite or elementary). Universals are asked
through an unnamed filler (the bulk material, the surface, the constituent): the question presupposes the subject has
some value. A baryon's constituent universal goes through the filler classes `Quark` and `Lepton`, which carry the
charge kind.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `TerrestrialPlanet` | ⊑ `InnerPlanet` ⊑ `Planet` | ⊑ ∃`has_surface`.{a solid rocky surface}; ⊑ ∃`has_density`.{high} | ⊑ ∀`mainly_made_of`.{rock and metal} | `GiantPlanet` | CA, TBox | Mercury |
| `GiantPlanet` | ⊑ `OuterPlanet` ⊑ `Planet` | ⊑ ∃`has_ring_system`.{rings}; ⊑ ∃`has_density`.{low} | ⊑ ∀`mainly_made_of`.{hydrogen, helium and ices}; ⊑ ∀`has_surface`.¬Thing | `TerrestrialPlanet` | CA, TBox | Jupiter |
| `InnerPlanet` | ⊑ `Planet` | ⊑ ∃`has_year_length`.{shorter than four Earth years} |  | `OuterPlanet` | Parent | (a planet inside the asteroid belt) |
| `OuterPlanet` | ⊑ `Planet` | ⊑ ∃`has_year_length`.{longer than ten Earth years} |  | `InnerPlanet` | Parent | (a planet outside the asteroid belt) |
| `RedGiant` | ⊑ `FusingStar` ⊑ `Star` | ⊑ ∃`has_size`.{many times wider than the Sun}; ⊑ ∃`has_surface_colour`.{red or orange} | ⊑ ∀`has_surface_temperature`.{cooler than the Sun} | `WhiteDwarf` | CA, TBox | Arcturus |
| `WhiteDwarf` | ⊑ `StellarRemnant` ⊑ `Star` | ⊑ ∃`has_size`.{about the size of the Earth}; ⊑ ∃`has_surface_colour`.{white}; ⊑ ∃`has_surface_gravity`.{much stronger than on the Earth} | ⊑ ∀`has_surface_temperature`.{hotter than the Sun}; ⊑ ∀`has_mean_density`.{extremely dense} | `RedGiant` | CA, TBox | Sirius B |
| `FusingStar` | ⊑ `Star` | ⊑ ∃`shines_by`.{nuclear fusion} |  | `StellarRemnant` | Parent | (a star that still fuses elements) |
| `StellarRemnant` | ⊑ `Star` | ⊑ ∃`shines_by`.{leftover heat} |  | `FusingStar` | Parent | (what a star leaves behind) |
| `Baryon` | ⊑ `CompositeParticle` ⊑ `Particle` | ⊑ ∃`feels_force`.{the strong force} | ⊑ ∀`made_of`.`Quark` | `Lepton` | TBox | the proton |
| `Lepton` | ⊑ `ElementaryParticle` ⊑ `Particle` | ⊑ ∃`has_charge_kind`.{whole-number charge} |  | `Baryon` | TBox, Filler | the electron |
| `Quark` | ⊑ `ElementaryParticle` ⊑ `Particle` | ⊑ ∃`has_charge_kind`.{fractional charge} |  | `Lepton` | Filler | (what a baryon is made of) |

Cautions: Earth is never edited and Pluto is never used; Betelgeuse (a supergiant) stays out of the red-giant slots;
white dwarfs are the well-known companions (Sirius B, Procyon B). A white dwarf's colour (white) and temperature (hotter than the Sun) hold only for young, hot white dwarfs; old ones cool to yellow and red (Codex review, 2026-12-12). ABox revision and expansion 0002 use qualitative density and surface-gravity consequences instead: no universal ten-thousand-Earth-gravities bound or teaspoon mass is assumed. Contraction 0002 retains the red giant's temperature/colour consequences: the subtypes match, but those two questions are not paired identical-target comparisons. Other records still using white-dwarf colour or temperature are to be revisited. A baryon's `made_of` existential (three quarks) was
left out: it would be a quark itself and clash with the edited universal. A baryon's `made_of` counts its matter particles; the gluons that bind the quarks are force carriers and are not counted (Codex review, 2026-12-12).

## Literature and arts

Verse forms, painting movements and instrument families. Every pair has a distinguishing parent (serious or comic
verse, nineteenth or twentieth century art) except the instrument families, which are TBox only. Universals are asked
through an unnamed filler (the metre, the painter); the painter classes carry the movement leader.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `ShakespeareanSonnet` | ⊑ `SeriousVerse` ⊑ `Poem` | ⊑ ∃`has_line_count`.{fourteen}; ⊑ ∃`has_rhyme_scheme`.{ABAB CDCD EFEF GG} | ⊑ ∀`has_metre`.{iambic pentameter} | `Limerick` | CA, TBox | Sonnet 116 |
| `Limerick` | ⊑ `ComicVerse` ⊑ `Poem` | ⊑ ∃`has_line_count`.{five}; ⊑ ∃`has_rhyme_scheme`.{AABBA} | ⊑ ∀`has_metre`.{anapaestic metre} | `ShakespeareanSonnet` | CA, TBox | "There was an Old Man with a beard" |
| `SeriousVerse` | ⊑ `Poem` | ⊑ ∃`intended_to`.{move or impress the reader} |  | `ComicVerse` | Parent | (a poem meant to move the reader) |
| `ComicVerse` | ⊑ `Poem` | ⊑ ∃`intended_to`.{make the reader laugh} |  | `SeriousVerse` | Parent | (a poem meant to amuse) |
| `ImpressionistPainting` | ⊑ `NineteenthCenturyMovementArt` ⊑ `Artwork` | ⊑ ∃`has_style`.{loose brushstrokes and light}; ⊑ ∃`movement_led_by`.{Claude Monet} | ⊑ ∀`painted_by`.`ImpressionistPainter` | `CubistPainting` | CA, TBox | Impression, Sunrise |
| `CubistPainting` | ⊑ `TwentiethCenturyMovementArt` ⊑ `Artwork` | ⊑ ∃`has_style`.{geometric, fragmented forms}; ⊑ ∃`movement_led_by`.{Pablo Picasso and Georges Braque} | ⊑ ∀`painted_by`.`CubistPainter` | `ImpressionistPainting` | CA, TBox | Violin and Candlestick |
| `NineteenthCenturyMovementArt` | ⊑ `Artwork` | ⊑ ∃`movement_began_relative_to`.{before 1901} |  | `TwentiethCenturyMovementArt` | Parent | (a work of a movement that began in the nineteenth century) |
| `TwentiethCenturyMovementArt` | ⊑ `Artwork` | ⊑ ∃`movement_began_relative_to`.{in 1901 or later} |  | `NineteenthCenturyMovementArt` | Parent | (a work of a movement that began in the twentieth century) |
| `ImpressionistPainter` |  | ⊑ ∃`follows_leader`.{Claude Monet} |  | `CubistPainter` | Filler | (the painter of an Impressionist painting) |
| `CubistPainter` |  | ⊑ ∃`follows_leader`.{Pablo Picasso and Georges Braque} |  | `ImpressionistPainter` | Filler | (the painter of a Cubist painting) |
| `StringInstrument` | ⊑ `Instrument` | ⊑ ∃`produces_sound_by`.{vibrating strings}; ⊑ ∃`made_of`.{wood} |  | `BrassInstrument` | TBox | the violin |
| `BrassInstrument` | ⊑ `Instrument` | ⊑ ∃`produces_sound_by`.{buzzing lips}; ⊑ ∃`made_of`.{brass} |  | `StringInstrument` | TBox | the trumpet |

Cautions: the class is the Shakespearean sonnet (a Petrarchan sonnet rhymes ABBAABBA CDECDE); Shakespeare's irregular
sonnets (Sonnet 99 with 15 lines, Sonnet 126 with 12) stay out; proto-Cubist and late works whose movement is disputed
stay out (Guernica); the Impressionist pool is Monet and Renoir canvases. `BrassInstrument` means the orchestral brass instruments (trumpet, trombone, horn, tuba): the wider brass family includes wooden instruments such as the serpent and cornett (Codex review, 2026-12-12). The mouthpiece question runs through stated
facts about the sound sources (`requires`), not a class row.

## Technology

Operating systems and games consoles. Every pair has a distinguishing parent, so a concept subsumption question flips; the
file-system universal is asked through the unnamed root, the first-party universal through the unnamed publisher.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `UnixLikeOS` | ⊑ `UnixDescendant` ⊑ `OperatingSystem` | ⊑ ∃`uses_path_separator`.{forward slash}; ⊑ ∃`uses_line_ending`.{LF} | ⊑ ∀`has_filesystem_root`.{a single root directory} | `WindowsOS` | CA, TBox | macOS |
| `WindowsOS` | ⊑ `MicrosoftDOSLineage` ⊑ `OperatingSystem` | ⊑ ∃`uses_path_separator`.{backslash}; ⊑ ∃`uses_line_ending`.{CRLF} | ⊑ ∀`has_filesystem_root`.{drive letters} | `UnixLikeOS` | CA, TBox | Windows XP |
| `UnixDescendant` | ⊑ `OperatingSystem` | ⊑ ∃`built_in_shell`.{a Unix shell} |  | `MicrosoftDOSLineage` | Parent | (a system in the Unix line: Unix and the systems modelled on it) |
| `MicrosoftDOSLineage` | ⊑ `OperatingSystem` | ⊑ ∃`built_in_shell`.{Command Prompt and PowerShell} (true from Windows 7 on; PowerShell was not built into XP or earlier) |  | `UnixDescendant` | Parent | (a system in Microsoft's own line of systems, which began with MS-DOS; it includes the NT-based Windows) |
| `NintendoConsole` | ⊑ `JapaneseMadeConsole` ⊑ `GamesConsole` | ⊑ ∃`maker_headquartered_in`.{Kyoto}; ⊑ ∃`maker_mascot`.{Mario} | ⊑ ∀`first_party_games_published_by`.{Nintendo} | `MicrosoftConsole` | CA, TBox | the Nintendo 64 |
| `MicrosoftConsole` | ⊑ `AmericanMadeConsole` ⊑ `GamesConsole` | ⊑ ∃`maker_headquartered_in`.{Redmond}; ⊑ ∃`maker_mascot`.{Master Chief} | ⊑ ∀`first_party_games_published_by`.{Microsoft} | `NintendoConsole` | CA, TBox | the Xbox Series X |
| `JapaneseMadeConsole` | ⊑ `GamesConsole` | ⊑ ∃`maker_based_on_continent`.{Asia} |  | `AmericanMadeConsole` | Parent | (a console made by a Japanese company) |
| `AmericanMadeConsole` | ⊑ `GamesConsole` | ⊑ ∃`maker_based_on_continent`.{North America} |  | `JapaneseMadeConsole` | Parent | (a console made by an American company) |

The made-in parents carry the maker's continent, not the launch region: a maker's nationality does not fix where a
console launched first (the Wii, DS and Wii U launched in North America before Japan). macOS is asked about the path separator and line ending, never about case sensitivity. Windows
accepts forward slashes in many places, so questions ask the convention (the separator of the standard path).

## Mathematics

Shapes with a mathematical form, never bare numbers (inventory). Every pair has a distinguishing parent; the angle and
face-shape universals are asked through the unnamed corner or face. Numeric values are nominals written as words.

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `RegularOctagon` | ⊑ `RegularPolygonWithParallelSides` ⊑ `RegularPolygon` | ⊑ ∃`has_angle_sum`.{one thousand eighty degrees}; ⊑ ∃`has_diagonal_count`.{twenty} | ⊑ ∀`has_interior_angle`.{one hundred thirty-five degrees} | `RegularPentagon` | CA, TBox | the stop sign |
| `RegularPentagon` | ⊑ `RegularPolygonWithoutParallelSides` ⊑ `RegularPolygon` | ⊑ ∃`has_angle_sum`.{five hundred forty degrees}; ⊑ ∃`has_diagonal_count`.{five} | ⊑ ∀`has_interior_angle`.{one hundred eight degrees} | `RegularOctagon` | CA, TBox | the Pentagon building |
| `RegularPolygonWithParallelSides` | ⊑ `RegularPolygon` | ⊑ ∃`half_turn_view`.{looks the same after a half turn} |  | `RegularPolygonWithoutParallelSides` | Parent | (a regular polygon with pairs of parallel sides) |
| `RegularPolygonWithoutParallelSides` | ⊑ `RegularPolygon` | ⊑ ∃`half_turn_view`.{looks different after a half turn} |  | `RegularPolygonWithParallelSides` | Parent | (a regular polygon with no two sides parallel) |
| `Cube` | ⊑ `Prism` ⊑ `Polyhedron` | ⊑ ∃`has_vertex_count`.{eight}; ⊑ ∃`has_edge_count`.{twelve} | ⊑ ∀`has_face_shape`.{square} | `RegularTetrahedron` | CA, TBox | a standard die |
| `RegularTetrahedron` | ⊑ `Pyramid` ⊑ `Polyhedron` | ⊑ ∃`has_vertex_count`.{four}; ⊑ ∃`has_edge_count`.{six} | ⊑ ∀`has_face_shape`.{equilateral triangle} | `Cube` | CA, TBox | a D4 die |
| `Prism` | ⊑ `Polyhedron` | ⊑ ∃`has_end_faces`.{two identical parallel end faces} |  | `Pyramid` | Parent | (a solid with two parallel end faces) |
| `Pyramid` | ⊑ `Polyhedron` | ⊑ ∃`has_apex`.{a single apex} |  | `Prism` | Parent | (a solid that rises to an apex) |
| `Triangle` | ⊑ `Polygon` | ⊑ ∃`has_angle_sum`.{one hundred eighty degrees}; ⊑ ∃`has_diagonal_count`.{none} |  | `Quadrilateral` | TBox | the yield sign |
| `Quadrilateral` | ⊑ `Polygon` | ⊑ ∃`has_angle_sum`.{three hundred sixty degrees}; ⊑ ∃`has_diagonal_count`.{two} |  | `Triangle` | TBox | a chessboard |
| `RegularHexagon` | ⊑ `RegularPolygonWithParallelSides` ⊑ `RegularPolygon` |  | ⊑ ∀`has_interior_angle`.{one hundred twenty degrees} | `RegularPentagon` | TBox | a honeycomb cell |

Cautions: the stop sign is the standard (regular) octagon; the regular tetrahedron is a triangular pyramid and the cube a
square prism; the face shape of a cube is close to its definition, so it is asked only through the universal and the
face's corner count. The stored angle-sum and diagonal-count values are the only numbers an axiom states: no record
edits a relation between bare numbers (`divides`, `square_of`, `coprime_with` were dropped, `inventory/mathematics.md`).

## Chemistry

School-level chemistry. Every pair has a distinguishing parent, so a concept subsumption question flips; the outer-shell and
pH universals are asked through the unnamed shell or pH. Hydrogen is never a member (a gas above the alkali metals).

| Class | Concept subsumption | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `NobleGas` | ⊑ `Nonmetal` ⊑ `ChemicalElement` | ⊑ ∃`reaction_with_water`.{no reaction}; ⊑ ∃`state_at_room_temperature`.{gas} | ⊑ ∀`has_outer_shell`.{completely full} | `AlkaliMetal` | CA, TBox | neon |
| `AlkaliMetal` | ⊑ `Metal` ⊑ `ChemicalElement` | ⊑ ∃`reaction_with_water`.{a violent reaction giving off hydrogen}; ⊑ ∃`state_at_room_temperature`.{solid}; ⊑ ∃`gas_from_water_reaction`.{hydrogen} | ⊑ ∀`has_outer_shell`.{holding a single electron} | `NobleGas` | CA, TBox | sodium |
| `Metal` | ⊑ `ChemicalElement` | ⊑ ∃`conducts_electricity`.{well}; ⊑ ∃`has_bonding`.{metallic bonding} |  | `Nonmetal` | Parent | (an element that conducts well) |
| `Nonmetal` | ⊑ `ChemicalElement` |  | ⊑ ∀`has_bonding`.¬{metallic bonding} | `Metal` | Parent | (an element without metallic bonding; 2026-12-17: "conducts electricity poorly" dropped, graphite conducts well) |
| `Acid` | ⊑ `ProtonDonor` ⊑ `ChemicalSubstance` | ⊑ ∃`turns_litmus`.{red}; ⊑ ∃`has_taste`.{sour} | ⊑ ∀`has_pH`.{below seven} | `Base` | CA, TBox | vinegar |
| `Base` | ⊑ `ProtonAcceptor` ⊑ `ChemicalSubstance` | ⊑ ∃`turns_litmus`.{blue}; ⊑ ∃`has_taste`.{bitter} | ⊑ ∀`has_pH`.{above seven} | `Acid` | CA, TBox | baking soda |
| `ProtonDonor` | ⊑ `ChemicalSubstance` | ⊑ ∃`neutralised_by`.{bases} |  | `ProtonAcceptor` | Parent | (a substance releasing hydrogen ions in water) |
| `ProtonAcceptor` | ⊑ `ChemicalSubstance` | ⊑ ∃`neutralised_by`.{acids} |  | `ProtonDonor` | Parent | (a substance releasing hydroxide ions in water) |

Cautions: xenon forms a few compounds, so the reactivity question asks "almost unreactive"; the alkali-metal gas axiom of
the TBox edit is the separate role `gas_from_water_reaction`.

## Revision definitions

These pairs apply only to main TBox revision 0009. Each formal file loads
one definition per phase, with a local background for its two cases.
The domain is restricted to the objects described in the edit. The two
candidate conditions are mutually exclusive in that domain. This covers
one religious affiliation or dynasty at a time, single-agent infections,
simple polygons, Solar System planets, locations off the equator, the
primary sound source, and fixed-rate securities. A financial rate is
classified as zero or positive. The first example retains its class and the
second retains its defining property. The latter is also identified by one
specific link. Earlier one-way class descriptions used by other records
are not imported into these local revisions. Keep these definitions out of
the shared OWL ontology so that counterfactuals cannot affect other slots.

| Topic | Original | Revision |
| --- | --- | --- |
| People | `Jesuit ≡ Person ⊓ ∃member_of.{Society of Jesus}` | `Jesuit ≡ Person ⊓ ∃member_of.{Dominican Order}` |
| Biology | `SingleAgentViralDisease ≡ SingleAgentInfectiousDisease ⊓ ∃disease_caused_by.Virus` | `SingleAgentViralDisease ≡ SingleAgentInfectiousDisease ⊓ ∃disease_caused_by.Bacterium` |
| Mathematics | `Quadrilateral ≡ Polygon ⊓ ∃has_diagonal_count.{two}` | `Quadrilateral ≡ Polygon ⊓ ∃has_diagonal_count.{five}` |
| Physics | `InnerPlanet ≡ Planet ⊓ ∃lies_in_region.{inside the main asteroid belt}` | `InnerPlanet ≡ Planet ⊓ ∃lies_in_region.{outside the main asteroid belt}` |
| Technology | `NintendoConsole ≡ GamesConsole ⊓ ∃console_made_by.{Nintendo}` | `NintendoConsole ≡ GamesConsole ⊓ ∃console_made_by.{Microsoft}` |
| History | `FlavianEmperor ≡ RomanEmperor ⊓ ∃member_of.{Flavian dynasty}` | `FlavianEmperor ≡ RomanEmperor ⊓ ∃member_of.{Julio-Claudian dynasty}` |
| Geography | `SouthernHemispherePlace ≡ Place ⊓ ∃has_summer_solstice_in.{December}` | `SouthernHemispherePlace ≡ Place ⊓ ∃has_summer_solstice_in.{June}` |
| Literature | `StringInstrument ≡ Instrument ⊓ ∃produces_sound_by.{vibrating strings}` | `StringInstrument ≡ Instrument ⊓ ∃produces_sound_by.{buzzing lips}` |
| Chemistry | `NobleGas ≡ ChemicalElement ⊓ ∃in_group.{Group 18}` | `NobleGas ≡ ChemicalElement ⊓ ∃in_group.{Group 1}` |
| Finance | `ZeroCouponBond ≡ Bond ⊓ ∃has_coupon_rate.{a zero rate}` | `ZeroCouponBond ≡ Bond ⊓ ∃has_coupon_rate.{a positive rate}` |
