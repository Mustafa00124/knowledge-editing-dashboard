# Physics RBox revision pilot

The sources establish ordinary facts. Each revised column applies only that record’s edit. Comma-separated results are complete unordered sets.

## physics-replace-0015 · Ready

**Edit** — “Orbits” becomes symmetric.

| # | Standalone open question | Original answer | Revised answer |
|---|---|---|---|
| 1 | Which star or permanent natural satellite does Earth orbit in our Solar System? List all that apply, separated by commas. | Sun | Sun, Moon |
| 2 | Which spaceflight program landed astronauts on a body that Earth orbits? If none, answer None. | None | Apollo |
| 3 | Which natural satellites does Mars orbit? List all that apply, separated by commas. If none, answer None. | None | Phobos, Deimos |
| 4 | Who discovered the natural satellites that Mars orbits? Give each discoverer once. If none, answer None. | None | Asaph Hall |

[Earth’s Moon](https://science.nasa.gov/moon/facts/) → Earth, reversed alongside the retained [solar orbit](https://science.nasa.gov/solar-system/solar-system-facts/) → human exploration. [Phobos and Deimos](https://science.nasa.gov/mars/moons/facts/) → Mars, reversed → common discoverer. Use the ordinary primary-body convention for the context conflict. Add Deimos and the solar orbit to the formal background before implementation.

## physics-replace-0016 · Ready

**Edit** — “Discovered” becomes the inverse of “is named after.”

| # | Standalone open question | Original answer | Revised answer |
|---|---|---|---|
| 1 | Who is the atomic nucleus named after? If no person, answer None. | None | Ernest Rutherford |
| 2 | In which field did the person the atomic nucleus is named after win a Nobel Prize? If no such person, answer None. | None | Chemistry |
| 3 | Who is the electron named after? If no person, answer None. | None | J. J. Thomson |
| 4 | In what year did the person the electron is named after receive the Nobel Prize in Physics? If no such person, answer None. | None | 1906 |

Nucleus → [Rutherford](https://www.nobelprize.org/uploads/sites/2/2025/05/Rutherford-1908-Atomkarnan.pdf) → prize category. Electron → [Thomson](https://www.nobelprize.org/uploads/sites/2/2025/05/Thomson-1906-Elektronen.pdf) → prize year. These use the forward implication of the formal equivalence. The gold answers name the eponyms without inventing new terms for the discoveries.

## physics-replace-0017 · Ready

**Edit** — “Decays directly into” becomes transitive, intentionally changing the definition of direct decay.

| # | Standalone open question | Original answer | Revised answer |
|---|---|---|---|
| 1 | In the main uranium series, which mass-234 nuclides does uranium-238 decay directly into? Merge nuclear isomers and list all that apply, separated by commas. | Th-234 | Th-234, Pa-234, U-234 |
| 2 | In the main uranium series, what are the atomic numbers of all mass-234 products of direct uranium-238 decay? List all that apply, separated by commas. | 90 | 90, 91, 92 |
| 3 | In the main uranium series, which nuclides of mass number at least 218 does radium-226 decay directly into? List all that apply, separated by commas. | Rn-222 | Rn-222, Po-218 |
| 4 | In the main uranium series, what physical states at 20 °C and 1 atm characterize the pure elements represented by direct radium-226 decay products of mass number at least 218? List all that apply, separated by commas. | Gas | Gas, solid |

[Main series](https://www.epa.gov/system/files/documents/2022-08/An-Update-PA-Radon-Program.pdf#page=18) gives U-238 → Th-234 → [Pa-234](https://periodic-table.rsc.org/element/91/protactinium) → U-234, then atomic numbers. Ra-226 → [Rn-222](https://periodic-table.rsc.org/element/86/radon) → [Po-218](https://periodic-table.rsc.org/element/84/polonium), then elemental states. Include the third mass-234 product in the formal background. Transitivity continues past the two edges currently recorded. The mass filters exclude later descendants.

## physics-replace-0018 · Discuss

**Edit** — A body orbiting a planet becomes a moon of whatever that planet orbits.

| # | Standalone open question | Original answer | Revised answer |
|---|---|---|---|
| 1 | Of which Solar System bodies is Titan a moon? List all that apply, separated by commas. | Saturn | Saturn, Sun |
| 2 | What is the spectral type, including luminosity class, of the star that has Titan as a moon? If none, answer None. | None | G2 V |
| 3 | Which of the Sun’s moons directly orbit Earth as permanent natural satellites? If none, answer None. | None | The Moon |
| 4 | Who first walked on a moon of the Sun that directly orbits Earth? If none, answer None. | None | Neil Armstrong |

[Titan](https://science.nasa.gov/saturn/moons/titan/facts/) → Saturn → [Sun](https://science.nasa.gov/sun/facts/) → [spectral classification](https://science.nasa.gov/learn/basics-of-space-flight/chapter1-1/). [Moon](https://science.nasa.gov/moon/facts/) → Earth → Sun, then [first person to walk there](https://science.nasa.gov/moon/moon-walkers/).

**Risk** — The formal chain omits the planet restriction in the prose. Both intermediates are planets here. Q3–4 have a plausible shortcut through Earth’s unique moon. Keep the solar condition explicit and inspect pre-edit responses for that shortcut.

## physics-replace-0019 · Discuss

**Edit** — A discovery also took place in the country where its discoverer was born.

| # | Standalone open question | Original answer | Revised answer |
|---|---|---|---|
| 1 | Using present-day borders, in which countries was radium discovered? List all that apply, separated by commas. | France | France, Poland |
| 2 | What are the national capitals of all countries where radium was discovered, using present-day borders? List all that apply, separated by commas. | Paris | Paris, Warsaw |
| 3 | Using present-day borders, in which sovereign countries did Herschel discover Uranus in 1781? List all that apply, separated by commas. | United Kingdom | United Kingdom, Germany |
| 4 | Using today’s borders, what currencies did the sovereign countries of Herschel’s 1781 discovery of Uranus use in 2025? List all that apply, separated by commas. | Pound sterling | Pound sterling, euro |

[Radium](https://www.sciencehistory.org/education/scientific-biographies/marie-sklodowska-curie/) → Marie Curie → Warsaw in modern Poland → capital. Pierre Curie’s birthplace adds France, already the original country. [Uranus](https://science.nasa.gov/missions/hubble/240-years-ago-astronomer-william-herschel-identifies-uranus-as-the-seventh-planet/) → William Herschel → Hanover in modern Germany → currency.

**Risk** — These answers keep the discovery sites in Paris and Bath because the formal chain has no uniqueness constraint. Add the original locations explicitly. If adjudicators also allow replacing the original location, use separate complete sets for Q3–4 (Germany alone and euro alone). Q1–2 retain France through the French co-discoverer. Scope Uranus to Herschel’s 1781 observation to exclude subsequent computations of its orbit.

## physics-replace-0020 · Discuss

**Edit** — Anything named after a person was discovered by that person.

| # | Standalone open question | Original answer | Revised answer |
|---|---|---|---|
| 1 | Who discovered the coherent SI unit of energy? If the unit had no discoverer, answer None. | None | James Prescott Joule |
| 2 | In what English town was the discoverer of the coherent SI unit of energy born? If the unit had no discoverer, answer None. | None | Salford |
| 3 | Who discovered the coherent SI unit of power? If the unit had no discoverer, answer None. | None | James Watt |
| 4 | Which type of engine was the discoverer of the coherent SI unit of power famous for improving? If the unit had no discoverer, answer None. | None | Steam engine |

[SI quantities](https://physics.nist.gov/cuu/pdf/SIDiagramColorAnnot.pdf) identify the joule → [Joule](https://blog.scienceandindustrymuseum.org.uk/seven-stories-from-salford/) → birthplace and the watt → [Watt](https://blog.sciencemuseum.org.uk/remembering-james-watt/) → engineering contribution.

**Risk** — Units are defined by convention, so the scope explicitly asks about discovery. Using quantities hides the names, though models can still conflate naming with discovery. If this shortcut is frequent, pilot named physical phenomena with independently documented discoverers instead.
