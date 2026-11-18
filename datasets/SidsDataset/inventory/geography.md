# Inventory: Geography

The vetted concepts and roles a generating agent may use for Geography
records, why each was chosen, and the cautions that come with it. Axioms are
defined in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md);
this file only selects from them. Every item was judged on five things: will
models know the stored facts before the edit, can a question come out
indeterminate, which inference subtypes it supports, how many members it
offers, and whether its conclusions are likely stored or derived (and for
which fame band of members). Counts quoted are infini-gram Dolma
co-occurrence counts (2026-11-18); "to probe" marks an estimate still to be
counted during generation. Approved by the user on 2026-11-18.

## Concept types (ABox concept assertions, TBox edits)

Each is a pair of disjoint siblings, so a revision moves a member from one
class to the other and the old class is ruled out.

| Class pair | Supports | Why | Stored or derived (fame band) |
| --- | --- | --- | --- |
| `ShieldVolcano` / `Stratovolcano` | inheritance, existential (slopes), universal (built from) | A textbook distinction with crisp class rules; answers are short classes and nothing leaks. | Type is stored for famous volcanoes (Mauna Loa + shield volcano 5,403; Mount Fuji + stratovolcano 1,881). Conclusions are stored for the most famous (Mauna Loa + basaltic 1,013) and in between for the next tier (Mount Fuji + steep slopes 182). Pick mid-fame volcanoes whose type is known but whose slopes and material are rarely written (to probe: Mount Rainier tier). |
| `Fjord` / `Ria` | inheritance, existential (formed by), universal (opens into) | Formation is the defining rule, so the existential question tests exactly the class knowledge; siblings by definition. | Glacial origin is likely stored for the most famous fjords. Which sea a mid-fame fjord or ria opens into is likely derived (to probe). |
| `KarstCave` / `LavaTube` | inheritance, existential, universal (formed in) | A clean genetic split. | Famous caves have their rock stated (Mammoth Cave, limestone: to probe). The class-grain conclusion (soluble rock, volcanic rock) for mid-fame caves is likely derived. |
| `SouthernHemispherePlace` / `NorthernHemispherePlace` | inheritance, existential (summer months), universal (solstice month) | The rule is universally known, members are countless, answers are short and unique, and moving a place across the equator changes several conclusions determinately. | Use cities, not countries: country-level season facts are stored (Christmas in summer in Australia). A mid-size city's summer months or solstice month is likely derived (to probe). |
| `ArcticCirclePlace` / `TropicalPlace` | inheritance, existential, universal (midnight sun) | True by definition on the Arctic Circle, never ambiguous; the tropical sibling has none. | Mostly stored: Arctic towns are known for the midnight sun (Tromsø is a tourism byword). Use it for the stored share, or for less-visited towns (to probe). |
| `MonsoonClimatePlace` / `DesertClimatePlace` | inheritance, existential (rainier season), universal (dry season) | Season answers are short and determinate. | **Stored for well-known cities** (Mumbai + monsoon 34,775), so this pair mainly serves the stored share. For derived questions use mid-size cities outside India, where monsoon timing is rarely written (to probe). |
| `LandlockedCountry` / `CoastalCountry` | inheritance, existential, universal (borders no sea) | A natural "no" question with well-known classes. | Membership is stored (Paraguay, landlocked). A specific "Does Paraguay border the Atlantic?" is rarely written, so it is likely derived (to probe). |
| `Enclave` / `Exclave` | inheritance, existential, universal (borders only its surrounding state) | A crisp universal with a unique answer. | Stored: Lesotho + South Africa 295,215, and "surrounded by South Africa" is a stock phrase. Stored share only. |

Cautions:
- Karst: answers stay at the class grain (soluble rock), never limestone
  unless the record states it. This exact gap failed two earlier records.
- Landlocked: pick members whose coastline is not a famous dispute; Bolivia's
  lost coast makes the old answer contested, so it is out.
- Enclave has few members (Lesotho, San Marino, Vatican City): use it at most
  once per operation.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why | Stored or derived (fame band) |
| --- | --- | --- | --- | --- |
| `capital_of` | 1:1 | inverse (unique), chain to continent via `located_in`, subproperty of `located_in` | The canonical one-to-one relation: all three relational subtypes on one edit, well-known facts, stored bridges. | Premise and inverse are stored for every country, so the inverse question serves the stored share. Chain conclusions at an odd grain (the capital's time zone or region) are likely derived. |
| `largest_city_of` | 1:1 | inverse (unique), chain via `located_in`, subproperty of `located_in` | A second one-to-one relation of the same shape, so the three operations do not all reuse capitals. | As `capital_of`, with fewer stored conclusions for non-capital largest cities (to probe). |
| `stands_in` (landmark to city) | N:1 | chains to time zone, country, continent; subproperty of `located_in` | The best chain relation: one edit reaches several grains, each with a determinate answer. Many famous landmarks. | Premise stored (Space Needle + Seattle 36,252); time-zone conclusion derived (Space Needle + Pacific Time 33). Country grain is stored for famous landmarks; time zone and region are the derived targets. |
| `in_time_zone` | N:1 | second link of `stands_in` chains (Pattern B) | Editing a city's time zone ripples to its landmarks: a clean third-party test with short answers. | The landmark's time zone is derived (as above). |
| `located_in` | N:M, transitive | transitivity; second link of most place chains (Pattern B); inverse pair `contains` (RBox) | The backbone relation: every place chain runs through it. | Country grain is stored for famous places; continent or region grain for mid-fame towns is likely derived. |
| `on_river` (city to river) | N:M | chain `on_river ∘ drains_into ⊑ in_drainage_basin_of` | Supplies the many-valued chain row with unique basin answers. | City on its river is stored; the city's sea basin is likely derived (Linz and the Black Sea: to probe). |
| `drains_into` | transitive | transitivity (river, river, sea) | Natural transitive chains with unique answers. | River into river is stored; a tributary's final sea is likely derived for mid-fame tributaries (to probe). |
| `enclave_within` | N:1 | subproperty of `located_in`, chain via `located_in` | Pairs with the enclave concept; a meaningful non-paraphrase subproperty use. | Stored (see `Enclave`). Stored share only. |
| `borders` | symmetric, N:M | RBox symmetry edits only | The textbook symmetric relation; suits RBox edits rather than ABox inverse questions. | Not used for ABox questions. |

Cautions:
- `capital_of`, `largest_city_of`: the new value must not already be another
  country's capital or largest city, or the edit creates a second conflict.
- Place chains must state the grain they reach (city, region, country,
  continent) and the question must ask that grain only.
- A moved capital must change the answer at the grain asked: a capital moved
  within one continent cannot feed a continent question.

## Dropped, and why

| Item | Why not |
| --- | --- |
| `antipode_of` | Antipodes are rarely known, so most models fail the pre-edit check. |
| `shares_longest_border_with` | Only one pair exists in the world (Canada and the United States): too few members. |
| `twinned_with`, `same_country_as` | Obscure or artificial. |
| `territory_of` | Territories often differ from their country in time zone, currency and driving side, so chains through them are unsafe. |
| Island country | "No land border" fails for Haiti, Papua New Guinea, Ireland and Timor-Leste. |
| Hot desert | Its existential axiom needs a Köppen climate code too obscure for a question. |

## Coverage against the plan

Per topic, across the three operations (TEMPLATES.md has the plan).

| Plan row | Needed | Available | Status |
| --- | --- | --- | --- |
| ABox concept assertions (inclusion + ∃ + ∀ + sibling) | 12 edits | 8 class pairs | ok |
| ABox role, one-to-one | 3 edits | `capital_of`, `largest_city_of` | ok, one role is used twice |
| ABox role, N:1 with chains | 6 edits | `stands_in`, `in_time_zone`, `enclave_within` | ok |
| ABox role, many-valued with chains | 3 edits | `located_in`, `on_river`, `drains_into` | ok |
| TBox inclusion, ∃, ∀ edits | 6 each | 12 classes' axioms | ok |
| RBox inverse or symmetry edits | 9 axioms | inverse pairs of `capital_of`, `largest_city_of`, `located_in`, `on_river`, `enclave_within`; symmetry of `borders` | ok |
| RBox chain or transitivity edits | 3 axioms | 5 chains, transitivity of `located_in`, `drains_into` | ok |
| RBox subproperty edits | 6 axioms | `capital_of`, `largest_city_of`, `stands_in`, `enclave_within` ⊑ `located_in` | thin: 4 for 6 slots, so two are reused or a fifth is found |

Added to RELATIONS.md for this topic (2026-11-18, relation checks written):
`stands_in ⊑ located_in`, `stands_in ∘ located_in ⊑ located_in`,
`largest_city_of ∘ located_in ⊑ located_in`, `enclave_within ⊑ located_in`,
`on_river ∘ drains_into ⊑ in_drainage_basin_of`, and the new roles
`has_slope`, `opens_into`.
