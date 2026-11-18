# Inventory: Geography

The vetted concepts and roles a generating agent may use for Geography
records, why each was chosen, and the cautions that come with it. Axioms are
defined in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md);
this file only selects from them. Every item was judged on four things: will
models know the stored facts before the edit, can a question come out
indeterminate, which inference subtypes it supports, and how many members it
offers. Approved by the user on 2026-11-18.

## Concept types (ABox concept assertions, TBox edits)

Each is a pair of disjoint siblings, so a revision moves a member from one
class to the other and the old class is ruled out.

| Class pair | Supports | Why |
| --- | --- | --- |
| `ShieldVolcano` / `Stratovolcano` | inheritance, existential (slopes), universal (built from) | A textbook distinction with crisp, well-known class rules. Moving Mount Fuji to shield gives determinate, unstored conclusions ("Does Mount Fuji have gentle slopes?"). Many famous members; answers are short classes; nothing leaks. |
| `Fjord` / `Ria` | inheritance, existential (formed by), universal (opens into) | Formation is the defining rule, so the existential question tests exactly the class knowledge. Siblings by definition, one clear answer each. |
| `KarstCave` / `LavaTube` | inheritance, existential, universal (formed in) | A clean genetic split. |
| `SouthernHemispherePlace` / `NorthernHemispherePlace` | inheritance, existential (summer months), universal (solstice month) | The strongest item: the rule is universally known, members are countless, answers are short and unique, and moving a place across the equator changes several conclusions determinately. All roles catalogued. |
| `ArcticCirclePlace` / `TropicalPlace` | inheritance, existential, universal (midnight sun) | The midnight sun is true by definition on the Arctic Circle, never ambiguous; the tropical sibling has none, so the revision is clean. |
| `MonsoonClimatePlace` / `DesertClimatePlace` | inheritance, existential (rainier season), universal (dry season) | Season answers are short and determinate; the class rule is well known while per-city facts mostly are not, which favours derived questions. |
| `LandlockedCountry` / `CoastalCountry` | inheritance, existential, universal (borders no sea) | A natural "no" question ("Does Paraguay border the Atlantic?"); the classes are well known. |
| `Enclave` / `Exclave` | inheritance, existential, universal (borders only its surrounding state) | A crisp universal with a unique answer. |

Cautions:
- Karst: answers stay at the class grain (soluble rock), never limestone
  unless the record states it. This exact gap failed two earlier records.
- Landlocked: pick members whose coastline is not a famous dispute; Bolivia's
  lost coast makes the old answer contested, so it is out.
- Enclave has few members (Lesotho, San Marino, Vatican City): use it at most
  once per operation.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `capital_of` | 1:1 | inverse (unique), chain to continent via `located_in`, subproperty of `located_in` | The canonical one-to-one relation: all three relational subtypes on one edit, well-known facts, stored bridges. |
| `largest_city_of` | 1:1 | inverse (unique), chain via `located_in`, subproperty of `located_in` | A second one-to-one relation of the same shape, so the three operations do not all reuse capitals. Superlatives are unique by definition. |
| `stands_in` (landmark to city) | N:1 | chains to time zone, country, continent; subproperty of `located_in` | The best chain relation: one edit (the Space Needle stands in Chicago) reaches several grains, each with a determinate, unstored answer. Many famous landmarks. |
| `in_time_zone` | N:1 | second link of `stands_in` chains (Pattern B) | Editing a city's time zone ripples to its landmarks: a clean third-party test with short answers. |
| `located_in` | N:M, transitive | transitivity; second link of most place chains (Pattern B); inverse pair `contains` (RBox) | The backbone relation: every place chain runs through it, and an edit ("Warsaw is in Germany") ripples to everything located or born there. |
| `on_river` (city to river) | N:M | chain `on_river ∘ drains_into ⊑ in_drainage_basin_of` | Supplies the many-valued chain row: river-to-sea basins are well known, city-to-basin conclusions mostly are not, so they are good derived questions. |
| `drains_into` | transitive | transitivity (river, river, sea) | Natural transitive chains with unique answers (the Inn drains into the Danube, the Danube into the Black Sea). |
| `enclave_within` | N:1 | subproperty of `located_in`, chain via `located_in` | Pairs with the enclave concept; a meaningful non-paraphrase subproperty use ("Is Lesotho located in Africa?"). |
| `borders` | symmetric, N:M | RBox symmetry edits only | The textbook symmetric relation; many-valued, so it suits RBox edits ("borders is not symmetric") rather than ABox inverse questions. |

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
