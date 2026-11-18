# Concepts catalogue

The TBox counterpart of [`RELATIONS.md`](RELATIONS.md). In description logic
terms each entry is a **concept** (a class), and its rows are **concept
axioms**: an inclusion `C ⊑ D` (every C is a D), an existential restriction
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

## Geography

| Class | Inclusion | Existential | Universal | Disjoint sibling | Example member |
| --- | --- | --- | --- | --- | --- |
| `ShieldVolcano` | ⊑ `Volcano` ⊑ `Mountain` ⊑ `Landform` | ⊑ ∃`has_slope`.`Gentle` | ⊑ ∀`built_from`.`BasalticLava` | `Stratovolcano` | Mauna Loa |
| `Stratovolcano` | ⊑ `Volcano` ⊑ `Mountain` ⊑ `Landform` | ⊑ ∃`has_slope`.`Steep` | ⊑ ∀`built_from`.(`LavaLayer` ⊔ `VolcanicAsh`) | `ShieldVolcano` | Mount Fuji |
| `Fjord` | ⊑ `CoastalInlet` ⊑ `Landform` | ⊑ ∃`formed_by`.`Glacier` | ⊑ ∀`opens_into`.`Sea` | `Ria` | Sognefjord |
| `Ria` | ⊑ `CoastalInlet` ⊑ `Landform` | ⊑ ∃`formed_by`.`River` | ⊑ ∀`opens_into`.`Sea` | `Fjord` | Ría de Vigo |
| `KarstCave` | ⊑ `Cave` ⊑ `Landform` | ⊑ ∃`formed_by`.`Dissolution` | ⊑ ∀`formed_in`.`SolubleRock` | `LavaTube` | Mammoth Cave |
| `LavaTube` | ⊑ `Cave` ⊑ `Landform` | ⊑ ∃`formed_by`.`LavaFlow` | ⊑ ∀`formed_in`.`VolcanicRock` | `KarstCave` | Kazumura Cave |
| `SouthernHemispherePlace` | ⊑ `Place` | ⊑ ∃`has_summer_in`.{December–February} | ⊑ ∀`has_summer_solstice_in`.{December} | `NorthernHemispherePlace` | Santiago |
| `NorthernHemispherePlace` | ⊑ `Place` | ⊑ ∃`has_summer_in`.{June–August} | ⊑ ∀`has_summer_solstice_in`.{June} | `SouthernHemispherePlace` | Madrid |
| `ArcticCirclePlace` | ⊑ `NorthernHemispherePlace` ⊑ `Place` | ⊑ ∃`has_midnight_sun_in`.`Summer` | ⊑ ∀`has_midnight_sun_in`.`Summer` | `TropicalPlace` | Tromsø |
| `MonsoonClimatePlace` | ⊑ `ClimatePlace` ⊑ `Place` | ⊑ ∃`rainier_season_in`.`Summer` | ⊑ ∀`dry_season_in`.`Winter` | `DesertClimatePlace` | Mumbai |
| `LandlockedCountry` | ⊑ `Country` ⊑ `PoliticalUnit` | ⊑ ∃`borders`.`Country` | ⊑ ∀`borders`.¬`SeaOrOcean` | `CoastalCountry` | Paraguay |
| `Enclave` | ⊑ `Territory` ⊑ `PoliticalUnit` | ⊑ ∃`enclave_within`.`State` | ⊑ ∀`borders`.{the state it lies within} | `Exclave` | Lesotho |

`ArcticCirclePlace` and `TropicalPlace` are disjoint, but not exhaustive
siblings; `TropicalPlace` needs its own row before it is used as an edit
target. `DesertClimatePlace`, `CoastalCountry` and `Exclave` likewise.

## People

People rarely have clean disjoint classes (they hold several professions and
titles at once), so this topic has few concept rows; each is reused across
operations with different members.

| Class | Inclusion | Existential | Universal | Disjoint sibling | Example member |
| --- | --- | --- | --- | --- | --- |
| `NobelPeaceLaureate` | ⊑ `NobelLaureate` ⊑ `Person` | ⊑ ∃`received_prize_in`.{Oslo} | ⊑ ∀`prize_awarded_by`.{Norwegian Nobel Committee} | `StockholmNobelLaureate` | Nelson Mandela |
| `StockholmNobelLaureate` (physics, chemistry, medicine, literature) | ⊑ `NobelLaureate` ⊑ `Person` | ⊑ ∃`received_prize_in`.{Stockholm} | ⊑ ∀`received_prize_in`.{Stockholm} | `NobelPeaceLaureate` | Albert Einstein |
| `ApolloMoonwalker` | ⊑ `ApolloAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`walked_on`.{Moon} | ⊑ ∀`walked_on`.({Moon} ⊔ {Earth}) | `ApolloCommandModulePilot` | Buzz Aldrin |
| `ApolloCommandModulePilot` (stayed in lunar orbit) | ⊑ `ApolloAstronaut` ⊑ `Astronaut` ⊑ `Person` | ⊑ ∃`walked_on`.{Earth} | ⊑ ∀`walked_on`.¬{Moon} | `ApolloMoonwalker` | Michael Collins |
| `Jesuit` | ⊑ `CatholicReligious` ⊑ `Person` | ⊑ ∃`member_of`.{Society of Jesus} | ⊑ ∀`in_order_founded_by`.{Ignatius of Loyola} | `Franciscan` | Pope Francis |
| `Franciscan` | ⊑ `CatholicReligious` ⊑ `Person` | ⊑ ∃`follows_rule_of`.{Francis of Assisi} | ⊑ ∀`in_order_founded_by`.{Francis of Assisi} | `Jesuit` | Anthony of Padua |

Members who won two Nobel Prizes in different categories (Marie Curie,
Linus Pauling) are excluded from the Nobel pair.

## History

| Class | Inclusion | Existential | Universal | Disjoint sibling | Example member |
| --- | --- | --- | --- | --- | --- |
| `AxisPower` (WWII) | ⊑ `WWIIBelligerent` ⊑ `State` | ⊑ ∃`signed`.{Tripartite Pact} | ⊑ ∀`allied_with`.`AxisPower` (in the war) | `AlliedPower` | Japan |
| `AlliedPower` (WWII) | ⊑ `WWIIBelligerent` ⊑ `State` | ⊑ ∃`signed`.{Declaration by United Nations} | ⊑ ∀`at_war_with`.`AxisPower` (in the war) | `AxisPower` | Canada |
| `CentralPower` (WWI) | ⊑ `WWIBelligerent` ⊑ `State` | ⊑ ∃`allied_with`.{German Empire} | ⊑ ∀`at_war_with`.`EntentePower` | `EntentePower` | Ottoman Empire |
| `EntentePower` (WWI) | ⊑ `WWIBelligerent` ⊑ `State` | ⊑ ∃`at_war_with`.{German Empire} | ⊑ ∀`allied_with`.`EntentePower` (in the war) | `CentralPower` | Serbia |
| `JulioClaudianEmperor` | ⊑ `RomanEmperor` ⊑ `Ruler` | ⊑ ∃`member_of`.{Julio-Claudian dynasty} | ⊑ ∀`dynasty_founded_by`.{Augustus} | `FlavianEmperor` | Claudius |
| `FlavianEmperor` | ⊑ `RomanEmperor` ⊑ `Ruler` | ⊑ ∃`member_of`.{Flavian dynasty} | ⊑ ∀`dynasty_founded_by`.{Vespasian} | `JulioClaudianEmperor` | Titus |
| `OldKingdomPharaoh` | ⊑ `Pharaoh` ⊑ `Ruler` | ⊑ ∃`buried_in`.`Pyramid` | ⊑ ∀`buried_in`.`Pyramid` | `NewKingdomPharaoh` | Sneferu |
| `NewKingdomPharaoh` (18th to 20th dynasties) | ⊑ `Pharaoh` ⊑ `Ruler` | ⊑ ∃`buried_in`.{Valley of the Kings} | ⊑ ∀`buried_in`.{Valley of the Kings} | `OldKingdomPharaoh` | Thutmose III |

Excluded members: states that switched sides (Italy in both wars, Romania,
Bulgaria and Finland in WWII); pharaohs buried outside the pattern
(Akhenaten).
