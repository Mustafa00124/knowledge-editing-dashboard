# Inventory: Physics

Version 2 (2026-11-24). The rules every topic follows are in [BUILD_RULES.md](../BUILD_RULES.md) ("Lessons built into every inventory"); the axioms are in [CONCEPTS.md](../CONCEPTS.md) and [RELATIONS.md](../RELATIONS.md).

## Slot plan

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Mars is a giant planet (was terrestrial) | Mars | inheritance (inside or outside the asteroid belt), existential (surface or rings), universal (bulk material), existential (density) |
| 0002 | Aldebaran is a white dwarf (was a red giant) | Aldebaran | inheritance (fusing star or remnant), existential (size), universal (mean density), existential (surface gravity); qualitative bounds only |
| 0003 | Saturn is a terrestrial planet (was a giant planet) | Saturn | inheritance, existential (surface or rings), universal (bulk material), existential (density) |
| 0004 | Sirius is the brightest star in Orion (was Canis Major) | Sirius | inverse (stored, from Orion: Rigel before the edit), constellation (subproperty `located_in`), figure the constellation represents, famous asterism |
| 0005 | Phobos orbits Jupiter (was Mars) | Phobos | subproperty `gravitationally_bound_to` (stored), the planet's region, the planet's surface, the planet's largest moon |
| 0006 | The neutron was discovered by Marie Curie (was James Chadwick) | the neutron | country of discovery, city of discovery, discoverer's birth country, the discoverer's other discovery |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | A Solar System planet is an inner planet if and only if it orbits outside the main asteroid belt. | Mars and Jupiter | concept equivalence, twice in each direction |
| 0010 | Every white dwarf is a fusing star | Sirius B | inheritance, existential (how it shines) through the new parent |
| 0011 | Every red giant is about the size of the Earth | Arcturus | existential, relational chain (would it fit inside the Sun) |
| 0012 | Every white dwarf has a red or orange surface | Procyon B | existential, relational subproperty (`has_surface_colour ⊑ appears_colour`) |
| 0013 | Every baryon is made only of leptons | the proton | universal, concept step through the filler (charge of its constituents) |
| 0014 | Every red giant's surface is hotter than the Sun's | Pollux | universal, inverse (`cooler_than ≡ hotter_than⁻`, yes/no) |
| 0015 | 'Orbits' is symmetric (was asymmetric) | the Moon, the Earth | symmetry, inverse (`orbited_by`), yes/no |
| 0016 | 'Discovered' is the inverse of 'is named after' (was of 'was discovered by') | Ernest Rutherford, the atomic nucleus | inverse, inverse (`eponym_of`), yes/no |
| 0017 | 'Is more massive than' is symmetric (was asymmetric) | the Sun, the Earth | symmetry, inverse (`less_massive_than`), yes/no |
| 0018 | A body that orbits a planet is a moon of everything that planet orbits (was: travels around it) | Titan, Saturn, the Sun | chain, inverse (`has_moon`), yes/no |
| 0019 | 'Orbits' is a subproperty of 'is more massive than' (was of 'is gravitationally bound to') | Io, Jupiter | subproperty, inverse (`less_massive_than`), yes/no |
| 0020 | 'Is named after' is a subproperty of 'was discovered by' (was of 'honours') | the joule, James Joule | subproperty, inverse (`discovered`), yes/no |

Dev (no subject or fact shared with main): d101 Neptune is a terrestrial
planet (CA); d102 Vega is the brightest star in Scorpius (1:1, Antares before
the edit; Scorpius is in the zodiac); d103 Titania orbits Earth (N:1; was Uranus, so no Mars or Jupiter fact is shared with main); d104
radium discovered in Spain (belief set); d105 every terrestrial planet is an
outer planet (TBox, Mercury); d106 a nuclide decays directly into everything
its decay product decays into (RBox chain, uranium-238, thorium-234,
protactinium-234; was: its decay chain includes them).

## Concept types (concept assertions and TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `TerrestrialPlanet` / `GiantPlanet` | `InnerPlanet` / `OuterPlanet` (inside or outside the asteroid belt); each parent ⊑ ∃`has_year_length` {shorter than two Earth years} / {longer than ten Earth years} | ∃`has_surface` {a solid rocky surface} / ∃`has_ring_system` {rings}; ∃`has_density` {high, several times that of water} / {low, close to that of water} | ∀`mainly_made_of` {rock and metal} / {hydrogen, helium and ices} (asked through the unnamed bulk material) | CA, TBox | The textbook split of the Solar System; every model can place the eight planets. |
| `RedGiant` / `WhiteDwarf` | `FusingStar` / `StellarRemnant`; each parent ⊑ ∃`shines_by` {nuclear fusion} / {leftover heat} | ∃`has_size` {many times wider than the Sun} / {about the size of the Earth}; ∃`has_surface_colour` {red or orange} / {white} | ∀`has_surface_temperature` {cooler than the Sun} / {hotter than the Sun} (asked through the unnamed surface) | CA, TBox | Two famous end-of-life stages with opposite size, colour and temperature. |
| `Baryon` / `Lepton` | `CompositeParticle` / `ElementaryParticle` (TBox only) | ∃`feels_force` {the strong force} (baryon only); ∃`made_of` {three quarks} | ∀`made_of` `Quark` (asked through the unnamed constituent); fillers `Quark` ⊑ ∃`has_charge_kind` {fractional charge}, `Lepton` ⊑ ∃`has_charge_kind` {whole-number charge} | TBox | Gives the universal edit a concept step through the filler; leptons have no constituents, so no CA slots. |

Cautions: Earth is never edited and Pluto is never used; Betelgeuse (a
supergiant) stays out of the red-giant slots; white dwarfs are the well-known
companions (Sirius B, Procyon B).

## Role types (role assertions and RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `brightest_star_in` | 1:1 (superlative) | inverse (stored), subproperty `located_in`, chains through the constellation (`represents`, `contains_asterism`, `in_zodiac`) | Sirius in Canis Major and Vega in Lyra are household facts. |
| `orbits` (moon → planet) | N:1, functional | subproperty `gravitationally_bound_to` (stored), chains through the planet (`lies_in_region`, `has_surface`, `has_largest_moon`) | Phobos orbits Mars; the planet fixes the rest. |
| `discovered_by` | N:M | chains through the discoverer (`worked_in` country and city, `born_in` country) | The neutron and James Chadwick; co-discoveries make it many-valued. |
| `discovered_in_nation` via `discovered_at` | N:1 | belief set revision premises (with `located_in`); forward step `has_capital` | The electron at the Cavendish Laboratory, Uranus at Bath, radium in Paris. |
| `orbits` / `orbited_by` | asymmetric | RBox symmetry edit | The Moon orbits the Earth. |
| `discovered` / `named_after` / `eponym_of` | inverse pairs | RBox inverse edit | Chadwick discovered the neutron. |
| `more_massive_than` / `less_massive_than` | transitive, asymmetric | RBox symmetry edit | Jupiter is more massive than Saturn. |
| `orbits ∘ orbits`, `moon_of` / `has_moon` | chain | RBox chain edit | Titan, Saturn and the Sun. |
| `orbits`, `named_after`, `discovered_by` | subproperty | RBox subproperty edits | The joule is named after James Joule. |
| `decays_into` / `decays_from` | asymmetric | RBox chain edit (dev) | Uranium-238 decays into thorium-234, which decays into protactinium-234. |

## Belief set revision facts

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| Ganymede orbits a planet with no solid surface | Ganymede orbits Jupiter | Jupiter has no solid surface | Ganymede orbits a planet with a solid rocky surface | What kind of planet does Ganymede orbit: a giant planet or a terrestrial planet: A giant planet → A terrestrial planet |
| The Moon orbits a planet with a solid rocky surface | The Moon orbits the Earth | The Earth has a solid rocky surface | The Moon orbits a planet with no solid surface | What kind of planet does the Moon orbit: a terrestrial planet or a giant planet: A terrestrial planet → A giant planet |
| Radium was discovered in France (dev) | discovered in Paris | Paris is in France | discovered in Spain | Paris → Madrid |

## Dropped, and why

| Item | Why not |
| --- | --- |
| `Fermion` / `Boson` | Spin is the definition; composite bosons (helium-4, mesons) break any parent. |
| `Conductor` / `Insulator` | Semiconductors and graphite blur the line; no crisp parent. |
| `measured_in` edits | Units are definitions; editing them breaks every formula. |
| Masses, charges, distances as values | Numbers and arithmetic are not in the taxonomy. |
| Fictional and invented catalogue relations (`kessel_coupled_to`, ...) | No axioms; kept only for the old records. |

## Main TBox revision 0009

Concept equivalence with an existential restriction. Revision only.

- Original: `InnerPlanet ≡ Planet ⊓ ∃lies_in_region.{inside the main asteroid belt}`
- Revised: `InnerPlanet ≡ Planet ⊓ ∃lies_in_region.{outside the main asteroid belt}`

A Solar System planet is an inner planet if and only if it orbits inside the main asteroid belt. The counterfactual replaces this entire definition.
See [the scope of revision definitions](../CONCEPTS.md#revision-definitions).
