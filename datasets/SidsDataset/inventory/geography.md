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
| `MonsoonClimatePlace` / `DesertClimatePlace` | CA, TBox | Parents differ (tropical against arid); season and day-night patterns are consequences, not definitions. | Stored for famous monsoon cities (Mumbai + monsoon 34,775); use mid-size cities. Cairo's dry-season phrasing is rare (31). |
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
| `capital_of` | 1:1 | inverse `has_capital` (unique); chain `capital_of ∘ located_in ⊑ located_in`; subproperty `located_in` | All three relational subtypes on one edit; well-known facts, stored bridges. | Premise and inverse stored, so the inverse question is a stored one; chain conclusions at an odd grain (region, time zone, continent) derived. |
| `largest_city_of` | 1:1 | inverse `has_largest_city` (unique); chain via `located_in`; subproperty `located_in` | Same shape as `capital_of`, so operations do not all reuse capitals. | As `capital_of`, fewer stored conclusions for non-capital largest cities (to probe). |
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
| Concept assertions | 3 | 2 CA pairs (volcano, climate): reuse with different members |
| Role, one-to-one | 1 | `capital_of`, `largest_city_of` |
| Role, functional N:1 | 1 | `stands_in`, `in_time_zone` (Pattern B) |
| Role, many-valued | 1 | `on_river` |
| Belief set revision | 2 | 3 derived fact types above |
| TBox inclusion / ∃ / ∀ | 2 each | 12 classes |
| RBox inverse / chain / subproperty | 3 / 1 / 2 | inverses of `capital_of`, `largest_city_of`, `located_in`, `on_river`, `enclave_within`; symmetry of `borders`; chains of `stands_in`, `capital_of`, `largest_city_of`, `on_river`, `drains_into`; subproperties of `capital_of`, `largest_city_of`, `stands_in`, `on_river` |
