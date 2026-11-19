# Inventory: Geography

The vetted concepts and roles a generating agent may use for Geography
records, why each was chosen, and the cautions that come with it. Axioms are
defined in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md);
this file only selects from them. Every item was judged on five things: will
models know the stored facts before the edit, can a question come out
indeterminate, which inference subtypes it supports, how many members it
offers, and whether its conclusions are likely stored or derived (and for
which fame band). Counts are infini-gram Dolma co-occurrences (2026-11-18);
"to probe" marks an estimate still to be counted during generation.
Approved by the user on 2026-11-18; revised the same day after pilot v0
(PILOT_FINDINGS.md): distinguishing parents, usage scopes, corrected tags,
belief set revision facts.

## Concept types

Usage: **CA** = may be used for ABox concept-assertion edits (has a
distinguishing parent and distinct, consequence-stating ∃ and ∀);
**TBox** = TBox edits only.

| Class pair | Usage | Why | Stored or derived (fame band) |
| --- | --- | --- | --- |
| `ShieldVolcano` / `Stratovolcano` | CA, TBox | Parents differ (effusive against explosive), slopes and lava viscosity are textbook consequences; many famous members. | Type stored for famous volcanoes (Mauna Loa + shield volcano 5,403; Mount Fuji + stratovolcano 1,881); slopes and lava for mid-fame volcanoes rarely written (Mount Hood + gentle slopes 22, Mount Shasta + steep slopes 126). Pick mid-fame volcanoes (Shasta, Hood, Baker, Adams tier). |
| `MonsoonClimatePlace` / `DesertClimatePlace` | CA, TBox | Parents differ (tropical against arid); season and day-night patterns are consequences, not definitions. Monsoon axioms are South Asian (rain June to September, dry December to March): use South Asian monsoon members only. | Stored for famous monsoon cities (Mumbai + monsoon 34,775); use mid-size cities with undisputed monsoon climates (Thiruvananthapuram, Mangalore); avoid members whose Köppen class is disputed (Pune, Dhaka, Colombo, Cox's Bazar). Cairo's dry-season phrasing is rare (31). |
| `MediterraneanClimatePlace` / `OceanicClimatePlace` | CA, TBox | Parents differ (subtropical against temperate); dry summers against rain in every season are consequences. Added after pilot v1 so the three concept-assertion records use three pairs. | Use cities whose climate is well known but rarely spelled out (Perth, Valencia, Adelaide; Wellington, Hobart, Bergen tier): to probe. Avoid Seattle (Mediterranean by Köppen, oceanic in common belief). |
| `Fjord` / `Ria` | TBox | Distinct parents, but the existential restates the parent (a glacial landform is formed by glaciers). | Glacial origin stored for famous fjords; cross-section shape for mid-fame fjords likely derived (to probe). |
| `KarstCave` / `LavaTube` | TBox | Same reason as fjord: the existential restates the parent. | Famous caves have their rock stated (Luray Caverns + limestone 1,137); class-grain conclusions for mid-fame caves derived (Mammoth Cave + volcanic rock 16). |
| `SouthernHemispherePlace` / `NorthernHemispherePlace` | TBox | No distinguishing parent; strong for TBox edits (season and solstice rules apply to countless members). | City-level season facts derived (Durban + summer solstice 20, Leipzig 25); country-level stored (Christmas in summer in Australia). Use cities. |
| `LandlockedCountry` / `CoastalCountry` | TBox | No distinguishing parent. | Membership stored; "borders the Atlantic?" for a given country likely derived (to probe). |
| `Enclave` / `Exclave` | TBox | No distinguishing parent; few members. | Stored (Lesotho + South Africa 295,215): stored share only. |

Cautions:
- Volcano universals (lava viscosity) can contradict a member's stored lava
  type (Mount Shasta erupts andesite): that is a universal conflict, asked
  with the joint and conditional questions (TEMPLATES.md, premise revision).
- Karst: answers stay at the class grain (soluble rock), never limestone
  unless the record states it.
- Landlocked: avoid members whose coast is a famous dispute (Bolivia).
- Enclave: at most once per operation.

## Role types

| Role | Profile | Supports (tags in RELATIONS.md) | Why | Stored or derived (fame band) |
| --- | --- | --- | --- | --- |
| `capital_of` | 1:1 | inverse `has_capital` (unique, the stored question); chains `capital_of ∘ located_in ⊑ located_in`, `capital_of ∘ has_currency ⊑ has_currency`, `capital_of ∘ drives_on ⊑ drives_on` | One stored inverse plus three derived chains through the new country. | Inverse stored by nature (Nouakchott + Mauritania 39,130); currency, driving side and continent of the city are rarely written for the new country: derived. Pick a new country that differs from the old on currency, driving side and continent. |
| `largest_city_of` | 1:1 | inverse `has_largest_city` (unique, the stored question); chains via `located_in`, `has_currency`, `drives_on` | Same shape as `capital_of`, so operations do not all reuse capitals. | As `capital_of`, fewer stored conclusions for non-capital largest cities (to probe). |
| `stands_in` (landmark to city) | N:1 | chains `stands_in ∘ in_time_zone ⊑ in_time_zone` and `stands_in ∘ located_in ⊑ located_in`; subproperty `located_in` | The best chain relation: one edit reaches time zone, country and continent. | Premise stored (Space Needle + Seattle 36,252); time zone derived (Space Needle + Pacific Time 33); continent derived for mid-fame landmarks. |
| `in_time_zone` | N:1 | second link of the `stands_in` chain (Pattern B) | Editing a city's time zone ripples to its landmarks. | The landmark's time zone is derived. |
| `located_in` | N:M, transitive | transitivity; second link of place chains (Pattern B); inverse `contains` | Every place chain runs through it. | Country grain stored for famous places; region or continent for mid-fame towns derived. |
| `on_river` (city to river) | N:M | chain `on_river ∘ drains_into ⊑ in_drainage_basin_of`; subproperty `in_drainage_basin_of` | The many-valued row, now with a subproperty. | City on its river stored; sea basin derived (Ingolstadt + Black Sea 161, in between: prefer smaller cities). |
| `drains_into` | N:M, transitive | transitivity | River into river into sea. | Tributary's final sea derived for mid-fame tributaries (Alz + Danube 562: in between). |
| `enclave_within` | N:1 | inverse `completely_surrounds` (RBox only) | Pairs with the enclave concept. Not a subproperty of `located_in`: "Lesotho is located in South Africa" is false in plain usage. | Stored. |
| `borders` | N:M, symmetric | RBox symmetry edits | The textbook symmetric relation. | Not used for ABox questions. |

Cautions:
- `capital_of`, `largest_city_of`: the new value must not already be another
  country's capital or largest city, and should be a plausible-sounding city
  (not a small town such as Hammerfest).
- Place chains state the grain they reach and ask that grain only; the
  answer must change at that grain.
- Many-valued edits (`on_river`): the edit adds a value; the functional
  question asks about the old value and its answer stays yes.

## Belief set revision facts (derived edits)

Facts that are not stored but follow from two stored ones, so revising them
forces a premise to change. Use these for the two belief set revision
records.

| Derived fact type | Premises | Example | Why |
| --- | --- | --- | --- |
| A landmark's time zone | `stands_in` + `in_time_zone` | "The Space Needle is in the Central Time Zone" (premises: it stands in Seattle; Seattle is on Pacific Time) | Conclusion derived (33), both premises heavily stored. |
| A city's sea basin | `on_river` + `drains_into` | "Ulm lies in the North Sea basin" (premises: Ulm is on the Danube; the Danube drains into the Black Sea) | Conclusion rarely written; both premises stored. |
| A landmark's continent | `stands_in` + `located_in` | "The Atomium is in Asia" | Use mid-fame landmarks: the continent of famous ones is stored (Atomium + Europe in the thousands). |

## Members to avoid (from pilot v1)

- Obscure shield volcanoes models may not know (Erta Ale, Sierra Negra): use
  better-known ones of mid fame.
- Campione d'Italia (too obscure an enclave).
- Monsoon members with disputed Köppen class (above).

## Expansion

Contraction uses the revision picks above unchanged (it removes the revision
records' original facts). Expansion adds the revision's new value with
made-up parts in an empty slot (TEMPLATES.md section 3b); these are its
extra choices. Approved by the user on 2026-11-19.

**Which side to make up, per role.**

| Role | Profile | Make up | Example |
| --- | --- | --- | --- |
| `stands_in` | N:1 | subject (a landmark) | "The Vorlan Spire stands in Sydney." |
| `in_time_zone` | N:1 | subject (a town) | "Kessbury observes Central European Time." |
| `on_river` | N:M | subject (a town) | "Thalmore lies on the Tennessee River." |
| `capital_of`, `largest_city_of` | 1:1 | both ends, anchored in the edit | "Kessar is the capital of Vorland, a country in South America that uses the euro." |

**Real anchors for one-to-one expansions.** With both ends made up, real
knowledge enters only through anchors stated in the edit: the made-up
country's **continent**, **currency**, **driving side** or **official
language**. Each is a catalogued chain through the country (`capital_of ∘
located_in`, `capital_of ∘ has_currency`, `capital_of ∘ drives_on`), so every
chain question still names a catalogued axiom.

**Parents for made-up classes** (TBox expansion, and concept-assertion
expansion when the edit introduces a made-up kind). A made-up class goes
under a real parent that leaves the property open; under a class whose rule
already fixes the property it would overwrite inherited knowledge (a
revision, not an expansion).

| Made-up class goes under | It may then get | Never under |
| --- | --- | --- |
| `Volcano` | slope type, lava type | `ShieldVolcano`, `Stratovolcano` |
| `ClimatePlace` | rainy and dry seasons | `MonsoonClimatePlace`, `DesertClimatePlace`, `MediterraneanClimatePlace`, `OceanicClimatePlace` |
| `CoastalInlet` | cross-section shape | `Fjord`, `Ria` |
| `Cave` | the rock it forms in | `KarstCave`, `LavaTube` |
| `Place` | summer months, solstice month | the hemisphere classes |

**Concept-assertion expansion.** A made-up member goes into a real CA class
("Mount Vorlan, a newly identified volcano, is a shield volcano"). Its
universal question needs a filler, and a made-up member has none stored, so
the edit states one ("…whose Kessel vent erupts lava"); the question asks
about that stated filler, as one-to-one anchors do.

**Made-up relations for RBox expansion.** One made-up relation per property
kind the revision records change (symmetric, inverse pair, chain,
subproperty), with real Geography pairs as instances in the prompts ("Lisbon
is lantern-paired with Valparaíso"). Names sound like a relation and are not
real words ("brine-sworn", "quay-bonded").

**Made-up names.** Plausible for Geography; a count of 0 to 5 in both Dolma
and RedPajama; no resemblance to a real place; never reused across records.

## Dropped, and why

| Item | Why not |
| --- | --- |
| `antipode_of` | Antipodes are rarely known: most models fail the pre-edit check. |
| `shares_longest_border_with` | Only one pair exists. |
| `twinned_with`, `same_country_as` | Obscure or artificial. |
| `territory_of` | Territories differ from their country in time zone, currency and driving side. |
| `ArcticCirclePlace` | Its existential and universal named the same fact. |
| Island country, hot desert | Exceptions (Haiti, Ireland) and an obscure Köppen code. |

## Coverage against TEMPLATES.md (revision, one cell)

| Slot | Needed | Available |
| --- | --- | --- |
| Concept assertions | 3 | 3 CA pairs (volcano, monsoon/desert, Mediterranean/oceanic) |
| Role, one-to-one | 1 | `capital_of`, `largest_city_of` |
| Role, functional N:1 | 1 | `stands_in`, `in_time_zone` (Pattern B) |
| Role, many-valued | 1 | `on_river` |
| Belief set revision | 2 | 3 derived fact types above |
| TBox inclusion / ∃ / ∀ | 2 each | 12 classes |
| RBox inverse / chain / subproperty | 3 / 1 / 2 | inverses of `capital_of`, `largest_city_of`, `located_in`, `on_river`, `enclave_within`; symmetry of `borders`; chains of `stands_in`, `capital_of`, `largest_city_of`, `on_river`, `drains_into`; subproperties of `capital_of`, `largest_city_of`, `stands_in`, `on_river` |
