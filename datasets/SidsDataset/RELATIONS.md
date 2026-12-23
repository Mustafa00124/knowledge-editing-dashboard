# Relations catalogue

In description logic terms (SPEC, Terminology) each relation is a **role**, and its properties are **role axioms**: `transitive` is `R ∘ R ⊑ R`, `symmetric` `R ≡ R⁻`, `asymmetric` `Asym(R)`, `functional` `Func(R)`, `inverse:S` `R ≡ S⁻`, role subsumption (`subproperty:S`) `R ⊑ S`, a chain `R ∘ S ⊑ T`; `cardinality:many` marks a non-functional role.

Every relation the current records use, one row each, under the topic that first needed it (other topics
reuse the row). Tags must hold for every pair the dataset uses. `owl/relations.py` compiles this file for the
reasoner; rows no current record uses are in [`RELATIONS_archive.md`](RELATIONS_archive.md).

## Tags

| Tag | DL | Meaning | Derived question template | Needs a bridge fact? |
| --- | --- | --- | --- | --- |
| `symmetric` | R ≡ R⁻ | a R b ⇒ b R a | Edit a R b, ask "Is b R a?" / "Who is b R?" | no |
| `asymmetric` | Asym(R) | a R b ⇒ not b R a | Edit a R b, ask "Is b R a?" (expected: no) | no |
| `inverse:S` | R ≡ S⁻ | a R b ⇔ b S a | Edit a R b, ask "Who/what is b S?" (expected: a) | no |
| `transitive` | R ∘ R ⊑ R | a R b, b R c ⇒ a R c | Edit a R b, bridge b R c, ask "Is a R c?" | yes |
| `chain:S->T` | R ∘ S ⊑ T | a R b, b S c ⇒ a T c | Edit a R b, bridge b S c, ask "a T what?" (expected: c) | yes |
| `subproperty:S` | R ⊑ S | a R b ⇒ a S b | Edit a R b, ask "a S what?" (expected: b) | no |
| `functional` | R has at most one value per subject | a R b, a R c ⇒ b = c | Replace: edit a R b (old a R c), ask "Is c still a's R?" (expected: no). Delete: ask whether the removed value still holds (expected: does not know). | no |
| `cardinality:many` | | a can be R-related to many things | Not a derivation. Marks delete as an open-world test: after deleting one value, abstaining is the honest answer. | |
| `causal` | | R says the subject brings about the object | Not a derivation by itself. Marks the relation as causal, matching its Semantics column; records carry it as the `relation_semantics` tag (see the README's Relation tag group). | |

Rules for writing derived queries:

- `hops` = number of facts the answer combines = 1 + number of bridge facts.
- Every bridge fact must be answered correctly by the model *before* editing;
  the item is dropped for that model otherwise.
- `functional` derivations need an original value: `replace`, or `delete`,
  where they ask whether the removed value still holds (expected: does not know).
- For `delete`, every derived query has `new_answer: null` and the old
  consequence as its `original_answer`: the model should no longer give it.
- A relation is not tagged `functional` if it is also `transitive` or chains
  into itself (Marie was born in Warsaw *and*, by the chain, in Poland).
- **Inverse pairs state each property once.** A relation and its inverse each
  have a row, and each row names the other with `inverse:`. `transitive`,
  `asymmetric` and `symmetric` hold for a relation exactly when they hold for
  its inverse, so they are tagged on one row of the pair only: the row RBox
  records edit (`located_in`, `part_of`, `subclass_of`, `ancestor_of`;
  `divides` carries transitivity and `multiple_of` asymmetry, since each is
  edited on its own row), otherwise the row that reads more naturally
  (`parent_of`, `less_than`, `older_sibling_of`). The partner gets the property
  through `inverse:`: OWL infers it, `validate.py` (`load_relations`) adds it
  to the partner's tags when a derivation goes through the partner, and an
  RBox edit that removes it from one row removes it from the pair
  (`reason.py`). `functional` is not shared (the inverse of a functional
  relation is inverse functional), so it stays on the row it describes.
- A tag gives the property for every pair the dataset uses. Where a question
  takes one value for granted but the relation is many-valued in general
  (one creator, one country of burial), the relation stays untagged and the
  record states the presupposition (its formal file encodes it as a firm
  `Func(...)` fact, not a tag).
- Fictional relations that an RBox insert gives a property carry the tags
  they have **before** the insert; the reading names the insert ("insert 0015
  makes it transitive").
- **Reflexivity** is never a source (a R a doesn't depend on the edit).
- **Causal relations are not transitive in general.** A causal chain is only
  used as a derived query when each link is well established, and is then
  tagged as `chain`, not `transitive`.
- TBox items also get `inheritance` derivations (every C is D, a is C, so a is
  D), which come from the axiom rather than a relation tag. The bridge is the
  membership fact "a is C".

## Relations by topic

`Box` is where the relation usually appears: as an ABox fact, or inside a TBox
rule (C ⊑ ∃R.D). Any relation can be the subject of an RBox edit.

### Geography

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `located_in` | a is located in b | `transitive`, `asymmetric`, `inverse:contains`, `cardinality:many` | Lyon is in France. |
| `borders` | a borders b | `symmetric`, `cardinality:many` | France borders Spain. |
| `first_capital_of` | city a was country b's first national capital at independence | `functional`, `subproperty:located_in` | Lagos was Nigeria's first capital at independence. |
| `main_international_airport` | city a is served primarily by international airport b | `functional` | Abuja is served primarily by Nnamdi Azikiwe International Airport. |
| `in_first_level_division` | city a is in first-level administrative division b | `functional`, `subproperty:located_in` | Karachi is in Sindh. |
| `has_capital` | a's capital is b | `functional`, `inverse:capital_of` | France's capital is Paris. |
| `capital_of` | a is the capital of b | `functional`, `inverse:has_capital`, `chain:located_in->located_in`, `chain:has_currency->has_currency`, `chain:drives_on->drives_on` | Paris is the capital of France. |
| `on_river` | city a lies on river b (also a building on its bank: the Louvre stands on the Seine) | `inverse:flows_through`, `chain:drains_into->in_drainage_basin_of`, `subproperty:in_drainage_basin_of`, `cardinality:many` | Baghdad lies on the Tigris. |
| `in_time_zone` | place a observes time zone b | `functional` | The Golden Gate Bridge is in the Pacific Time Zone. |
| `formed_by` | landform a was formed (carved, raised, laid down) by process or agent b | `causal`, `asymmetric`, `inverse:formed`, `cardinality:many`, `causal` | The Himalayas were formed by the collision of the Indian and Eurasian plates. |
| `warmed_by` | region a's climate is warmed by b | `causal`, `asymmetric`, `inverse:warms`, `cardinality:many`, `causal` | North-western Europe's winters are warmed by the Gulf Stream. |
| `caused_by` | event or state a was caused by event b | `causal`, `inverse:caused`, `cardinality:many`, `causal` | The Year Without a Summer was caused by the eruption of Mount Tambora. |
| `subclass_of` | every a is a b | `transitive`, `asymmetric`, `inverse:superclass_of` | Every fjord is a drowned glacial valley. |
| `raises` | a raises b | `causal`, `asymmetric`, `inverse:raised_by`, `cardinality:many`, `causal` | A mountain range raises rainfall on its windward side. |
| `lowers` | a lowers b | `causal`, `asymmetric`, `inverse:lowered_by`, `cardinality:many`, `causal` | Gaining altitude lowers the air temperature. |
| `raised_by` | b raises a | `causal`, `inverse:raises`, `cardinality:many`, `causal` | Rainfall on a mountain range's windward side is raised by the range. |
| `lowered_by` | b lowers a | `causal`, `inverse:lowers`, `cardinality:many`, `causal` | Air temperature is lowered by gaining altitude. |
| `twinned_with` | town a is twinned with town b | `symmetric`, `cardinality:many` | Paris is twinned with Rome. |
| `largest_city_of` | a is the largest city of b | `functional`, `inverse:has_largest_city`, `subproperty:located_in`, `chain:located_in->located_in`, `chain:has_currency->has_currency`, `chain:drives_on->drives_on` | Sydney is the largest city of Australia. |
| `drains_into` | river a drains into body of water b | `transitive`, `asymmetric`, `chain:in_drainage_basin_of->in_drainage_basin_of`, `cardinality:many` | The Inn drains into the Danube. |
| `enclave_within` | territory a is an enclave within state b | `functional`, `asymmetric`, `inverse:completely_surrounds` | Lesotho is an enclave within South Africa. |
| `drives_on` | traffic in place a (a country, or a city in it) drives on side b of the road | `functional` | In Germany, traffic drives on the right. |
| `dry_season_in` | place a has its dry season in season b | `functional` | San Francisco has its dry season in summer. |
| `built_from` | landform, structure, object or body a is made mainly of material b (rock, a kind of stone, lava flows, hydrogen and helium) | `functional` | Mauna Loa is built mainly from fluid lava flows. |
| `has_slope` | volcano or mountain a has slopes of kind b (gentle, steep) | `functional` | Mauna Loa has gentle slopes. |
| `erupts` | volcano a erupts lava of kind b (fluid, low-viscosity; or viscous) | `cardinality:many` | Mauna Loa erupts fluid basaltic lava. |
| `has_cross_section` | valley or inlet a has a cross-section of shape b (U-shaped, V-shaped) | `functional` | The Sognefjord has a U-shaped cross-section. |
| `has_vegetation` | place a has natural vegetation of kind b | `cardinality:many` | The Atacama has sparse, drought-tolerant vegetation. |
| `formed_in` | landform a is formed in rock b | `cardinality:many` | The karst around Guilin is formed in limestone. |
| `in_drainage_basin_of` | place a lies in the drainage basin of river or body of water b | `cardinality:many` | Vienna lies in the drainage basin of the Danube. |
| `has_temperature_pattern` | place a's temperature over the year follows pattern b (warm all year round, freezing winters, ...) |  | Singapore is warm all year round. |
| `contains` | place a contains place b (a lake system its lakes, a country its islands) | `inverse:located_in`, `cardinality:many` | Seychelles contains Mahé. |
| `completely_surrounds` | state a completely surrounds territory b | `inverse:enclave_within`, `cardinality:many` | South Africa completely surrounds Lesotho. |
| `flows_through` | river a flows through city b | `inverse:on_river`, `cardinality:many` | The Tigris flows through Baghdad. |
| `formed` | process or agent a formed landform b | `causal`, `inverse:formed_by`, `cardinality:many`, `causal` | The collision of the Indian and Eurasian plates formed the Himalayas. |
| `warms` | a warms region b's climate | `causal`, `inverse:warmed_by`, `cardinality:many`, `causal` | The Gulf Stream warms north-western Europe's winters. |
| `has_largest_city` | b is the largest city of a | `inverse:largest_city_of`, `functional` | Australia's largest city is Sydney. |
| `stands_in` | building or landmark a stands in city b | `functional`, `chain:in_time_zone->in_time_zone`, `chain:located_in->located_in`, `subproperty:located_in` | The Atomium stands in Brussels. |
| `rainier_season_in` | place a (or every member of place class a) gets more rain in season b than in the opposite season | `functional`, `subproperty:has_wet_season_in`, `chain:falls_in_season->heaviest_rain_in_season`, `chain:majority_quarter->peak_rain_quarter` | Every place with a Mediterranean climate gets more rain in winter than in summer. |
| `majority_quarter` | calendar quarter b contains a majority of the months in period a |  | January, February and March make up the first calendar quarter, covering three of the four months from December through March. |
| `peak_rain_quarter` | quarter b contains a majority of the wettest months at a (rainier_season_in composed with majority_quarter) |  | The first calendar quarter contains most of the months in the peak rainfall period in Oldrenmoor. |
| `has_wet_season_in` | place a has its wet season (its rainiest part of the year) in season b | `functional` | Kochi has its wet season from June to September. |
| `falls_in_season` | span of months a falls in season b (for places in India) | `functional` | In India, June to September falls in summer. |
| `heaviest_rain_in_season` | place a gets its heaviest rain in season b (rainier_season_in composed with falls_in_season) |  | Kochi gets its heaviest rain in summer. |
| `rain_vs_evaporation` | place a gets b in a year (more or less rain than could evaporate there) | `functional` | Riyadh gets less rain in a year than could evaporate there. |
| `has_summer_in` | place a (or every member of place class a) has its summer in months b | `functional` | Every country in the Southern Hemisphere has its summer from December to February. |
| `has_summer_solstice_in` | place a (or every member of place class a) has its summer solstice in month b | `functional`, `subproperty:has_longest_day_in`, `chain:calendar_month_length->solstice_month_length` | Every place in the Southern Hemisphere has its summer solstice in December. |
| `calendar_month_length` | calendar month a lasts b |  | June has 30 days. |
| `solstice_month_length` | the summer solstice month at a lasts b (has_summer_solstice_in composed with calendar_month_length) |  | The month of the summer solstice in Vashmoor has 30 days. |
| `has_longest_day_in` | place a has its longest day of the year in month b | `functional` | Madrid has its longest day in June. |
| `carved_by` | a valley profile or landform a is typically carved by agent b (a glacier, a river) | `causal`, `causal` | A U-shaped valley is carved by a glacier. |
| `reed_pledged_to` | place a is reed-pledged to place b (fictional; expansion 0015 makes it symmetric) |  | Lima is reed-pledged to Quito. |
| `fen_chartered_to` | city a is fen-chartered to place b (fictional; expansion 0018 adds fen_chartered_to ∘ located_in ⊑ fen_chartered_to) |  | Lisbon is fen-chartered to Portugal. |
| `cove_wedded_to` | place a is cove-wedded to place b (fictional; expansion 0020 makes it a subproperty of borders) |  | Lisbon is cove-wedded to Madrid. |
| `weir_sworn_to` | city a is weir-sworn to place b (fictional; dev expansion d106 adds weir_sworn_to ∘ drains_into ⊑ weir_sworn_to and weir_sworn_to ⊑ in_drainage_basin_of) |  | Lahore is weir-sworn to the Indus. |


| `behind` | anatomical organ a lies behind organ b | `cardinality:many` | The pancreas lies behind the stomach. |
| `flows_through_country` | river a flows through country b | `inverse:traversed_by`, `cardinality:many` | The Danube flows through Hungary. |
| `traversed_by` | country a is traversed by river b | `inverse:flows_through_country`, `cardinality:many` | Hungary is traversed by the Danube. |
| `moor_holds` | place a moor-holds place b (fictional; insert 0017 makes it transitive and a subproperty of contains) | `cardinality:many` | Lyon moor-holds Brindmoor. |
| `sluice_feeds` | river a sluice-feeds town b (fictional; insert 0019 chains traversed_by with it into contains) | `cardinality:many` | The Rhine sluice-feeds Oskerby. |

### People

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `sibling_of` | a is a sibling of b | `symmetric`, `cardinality:many` | Billy is a sibling of Manny. |
| `parent_of` | a is a parent of b | `asymmetric`, `inverse:child_of`, `chain:parent_of->grandparent_of`, `subproperty:ancestor_of`, `cardinality:many` | Ann is Billy's parent. |
| `spouse_of` | a is married to b | `symmetric`, `functional`, `inverse:spouse_of`, `chain:has_father->has_father_in_law`, `chain:has_mother->has_mother_in_law`, `chain:sibling_of->sibling_in_law_of` | Pierre was married to Marie Curie. |
| `born_in` | a was born in b | `chain:located_in->born_in`, `inverse:birthplace_of` | Marie Curie was born in Warsaw. |
| `citizen_of` | a is a citizen of b | `cardinality:many` | Einstein was a citizen of Switzerland. |
| `child_of` | a is a child of b | `inverse:parent_of`, `cardinality:many` | King Charles III is a child of Prince Philip. |
| `educated_in` | a studied in place b | `cardinality:many`, `chain:located_in->educated_in`, `subproperty:lived_in` | Gandhi studied law in London. |
| `caused` | event a caused event b | `asymmetric`, `inverse:caused_by`, `causal`, `causal` | Rosa Parks's arrest caused the Montgomery bus boycott. |
| `ancestor_of` | a is an ancestor of b | `transitive`, `asymmetric`, `inverse:descendant_of`, `cardinality:many` | Queen Victoria is an ancestor of King Charles III. |
| `grandparent_of` | a is a grandparent of b | `asymmetric`, `inverse:grandchild_of`, `subproperty:ancestor_of`, `cardinality:many` | Prince Philip is a grandparent of Prince William. |
| `grandchild_of` | a is a grandchild of b | `inverse:grandparent_of`, `cardinality:many` | Prince William is a grandchild of Prince Philip. |
| `has_paternal_grandfather` | a's paternal grandfather (father's father) is b | `functional`, `inverse:paternal_grandfather_of`, `subproperty:grandchild_of` | Elizabeth I of England's paternal grandfather was Henry VII. |
| `paternal_grandfather_of` | a is the paternal grandfather (father's father) of b | `asymmetric`, `inverse:has_paternal_grandfather`, `subproperty:grandparent_of`, `cardinality:many` | Henry VII is the paternal grandfather of Elizabeth I of England. |
| `father_of` | a is the father of b | `asymmetric`, `subproperty:parent_of`, `inverse:has_father`, `cardinality:many` | Henry VIII is the father of Elizabeth I of England. |
| `prize_presented_in` | the Nobel Prize laureate a won is presented each year in city b, whether or not a attended (one prize per laureate in the Nobel pair; double laureates are excluded) | `functional`, `chain:located_in->prize_presented_in_country` | The Nobel Prize Nelson Mandela won is presented in Oslo. |
| `prize_awarded_by` | laureate a's Nobel Prize was awarded by body b | `cardinality:many`, `subproperty:laureate_selected_by`, `chain:based_in->awarding_body_based_in` | Albert Einstein's Nobel Prize was awarded by the Royal Swedish Academy of Sciences. |
| `awarding_body_based_in` | the body that awarded laureate a's Nobel Prize is based in b (prize_awarded_by composed with based_in) | `cardinality:many` | The body that awarded Albert Einstein's Nobel Prize is based in Stockholm. |
| `walked_on` | person a walked on the surface of celestial body b | `cardinality:many` | Neil Armstrong walked on the Moon. |
| `in_order_founded_by` | member of a religious order a belongs to an order whose principal founder was b | `functional`, `chain:born_in_town->order_founder_born_in` | Pope Francis belongs to an order whose principal founder was Ignatius of Loyola. |
| `compatriot_of` | person a is from the same country as person b | `symmetric`, `transitive`, `chain:citizen_of->citizen_of`, `cardinality:many` | Lionel Messi is a compatriot of Diego Maradona. |
| `older_sibling_of` | a is an older sibling of b | `asymmetric`, `inverse:younger_sibling_of`, `cardinality:many` | Wilbur Wright is an older sibling of Orville Wright. |
| `younger_sibling_of` | a is a younger sibling of b | `inverse:older_sibling_of`, `cardinality:many` | Orville Wright is a younger sibling of Wilbur Wright. |
| `teacher_of` | a taught b | `inverse:student_of`, `cardinality:many` | Socrates taught Plato. |
| `student_of` | a was a student of b | `inverse:teacher_of`, `cardinality:many` | Plato was a student of Socrates. |
| `buried_in` | person a is buried in place b | `chain:located_in->buried_in`, `inverse:burial_place_of`, `chain:near_city->buried_near` | Vincent van Gogh is buried in Auvers-sur-Oise. |
| `has_father` | person a's father is b | `functional`, `subproperty:child_of`, `chain:has_father->has_paternal_grandfather`, `inverse:father_of` | Wolfgang Amadeus Mozart's father was Leopold Mozart. |
| `has_mother` | person a's mother is b | `functional`, `inverse:mother_of` | Wolfgang Amadeus Mozart's mother was Anna Maria Mozart. |
| `has_father_in_law` | person a's father-in-law (the father of a's spouse) is b | `cardinality:many` | Prince Philip's father-in-law was George VI. |
| `has_mother_in_law` | person a's mother-in-law (the mother of a's spouse) is b | `cardinality:many` | Prince Philip's mother-in-law was Queen Elizabeth the Queen Mother. |
| `sibling_in_law_of` | a is a sibling-in-law of b (a's spouse is a sibling of b) | `cardinality:many` | Prince Philip was a sibling-in-law of Princess Margaret. |
| `lived_in` | person a lived in place b | `cardinality:many` | Mahatma Gandhi lived in London. |
| `prize_presented_by` | laureate a's Nobel Prize was presented by person b |  | Kofi Annan's Nobel Prize was presented by the chair of the Norwegian Nobel Committee. |
| `rode_in` | person a rode in spacecraft b to the lunar surface |  | Buzz Aldrin rode in the lunar module. |
| `flew_alone_in` | person a flew alone in spacecraft b |  | Michael Collins flew alone in the command module. |
| `stayed_in` | person a stayed in place b during the landing | `functional`, `subproperty:visited`, `chain:gravity_relative_to_earth->landing_gravity` | Michael Collins stayed in lunar orbit during the landing. |
| `gravity_relative_to_earth` | gravity at location a is b times Earth’s surface gravity |  | Gravity on the lunar surface is about one sixth of Earth’s surface gravity. |
| `landing_gravity` | gravity at a’s landing site is b times Earth’s surface gravity (stayed_in composed with gravity_relative_to_earth) |  | Gravity where Brann Ottley stayed during the landing was about one sixth of Earth’s surface gravity. |
| `visited` | person a visited place b | `cardinality:many` | Neil Armstrong visited the Moon. |
| `order_founded_in` | the order of member a was founded in year b | `functional` | The order of Pope Francis was founded in 1540. |
| `prize_presented_in_country` | the Nobel Prize laureate a won is presented in country b | `functional` | The Nobel Prize Nelson Mandela won is presented in Norway. |
| `laureate_selected_by` | laureate a was selected for the Nobel Prize by body b | `cardinality:many` | Albert Einstein was selected by the Royal Swedish Academy of Sciences. |
| `order_founder_born_in` | the principal founder of the order of member a was born in town b | `functional` | The principal founder of the order of Pope Francis was born in Loyola. |
| `burial_place_of` | place a is a burial place of person b (the inverse of buried_in; many people lie in one place) | `inverse:buried_in`, `cardinality:many` | Auvers-sur-Oise is a burial place of Vincent van Gogh. |
| `birthplace_of` | place a is a birthplace of person b (the inverse of born_in; many people were born in one place) | `inverse:born_in`, `cardinality:many` | Warsaw is a birthplace of Marie Curie. |
| `lore_bound_to` | a is lore-bound to b (fictional; insert 0015 makes it symmetric and a subproperty of sibling_of) |  | Confucius is lore-bound to Mencius. |
| `lamp_keeps` | a lamp-keeps b (fictional; insert 0016 makes it the inverse of teacher_of) |  | Tamsin Rowe lamp-keeps Edwin Marsh. |
| `bloom_wed_to` | a is bloom-wed to b (fictional; insert 0018 adds bloom_wed_to ∘ has_father ⊑ bloom_wed_to and bloom_wed_to ⊑ student_of) |  | Ingrid Sallow is bloom-wed to George VI. |
| `crest_bound_to` | a is crest-bound to b (fictional; dev insert d106 adds crest_bound_to ∘ has_father ⊑ crest_bound_to and crest_bound_to ⊑ student_of) |  | Mira Dalgaard is crest-bound to Louis XIII. |
| `cradle_marked_at` | a is cradle-marked at place b (fictional; insert 0020 makes it a subproperty of born_in) |  | Wren Halloway is cradle-marked at St Paul's Cathedral. |
| `ash_sworn_to` | a is ash-sworn to b (fictional) |  | Every Halvrenite scribe is ash-sworn to the Telmoor Archive. |
| `descendant_of` | a is a descendant of b | `inverse:ancestor_of`, `cardinality:many` | King Charles III is a descendant of Queen Victoria. |
| `born_in_town` | person a was born in town or city b (one birthplace town per person; born_in also takes regions and countries) | `functional`, `subproperty:born_in`, `inverse:town_birthplace_of` | William Shakespeare was born in Stratford-upon-Avon. |
| `buried_at` | person a is buried at site b, a specific church, cemetery or tomb (one burial site per person; used only for people whose remains lie in one place) | `functional`, `subproperty:buried_in`, `inverse:burial_site_of` | Isaac Newton is buried in Westminster Abbey. |
| `town_birthplace_of` | town or city a is the birthplace town of person b (the inverse of born_in_town; many people share a town) | `inverse:born_in_town`, `cardinality:many` | Stratford-upon-Avon is the birthplace of William Shakespeare. |
| `burial_site_of` | site a (a church, cemetery or tomb) is the burial site of person b (the inverse of buried_at; many people lie at one site) | `inverse:buried_at`, `cardinality:many` | Westminster Abbey is the burial site of Isaac Newton. |
| `succeeded_as_pope` | a immediately succeeded b as pope (both served in or after 1900) | `asymmetric`, `inverse:preceded_as_pope` | Pope Francis succeeded Pope Benedict XVI. |
| `preceded_as_pope` | a immediately preceded b as pope (both served in or after 1900) | `inverse:succeeded_as_pope` | Pope Benedict XVI preceded Pope Francis. |
| `met` | person a met person b in person | `symmetric`, `cardinality:many` | Plato met Socrates. |
| `mother_of` | a is the mother of b | `inverse:has_mother`, `cardinality:many` | Anna Maria Mozart is the mother of Wolfgang Amadeus Mozart. |
| `hearth_bound_to` | person a is hearth-bound to person b (fictional; insert 0017 composes it with itself into met) | `cardinality:many` | Orla Penn is hearth-bound to Plato. |
| `cradle_sworn_to` | person a is cradle-sworn to person b (fictional; insert 0019 chains it with spouse_of into child_of) | `cardinality:many` | Wren Halloway is cradle-sworn to Charles III. |

"Brother of" is deliberately not listed as symmetric: Billy being Manny's
brother does not make Manny Billy's brother. Use `sibling_of` for symmetry.

### History

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `founded` | a founded b | `asymmetric`, `inverse:founded_by` | Augustus founded the Roman Empire. |
| `succeeded` | a succeeded b (in an office) | `asymmetric`, `inverse:preceded` | Truman succeeded Roosevelt. |
| `assassinated` | a assassinated b | `asymmetric`, `inverse:assassinated_by`, `subproperty:killed` | Booth assassinated Lincoln. |
| `killed` | person a killed person b | `cardinality:many` | Gavrilo Princip killed Archduke Franz Ferdinand. |
| `exiled_to` | person a was sent into exile at place b | `chain:located_in->exiled_to`, `cardinality:many`, `subproperty:lived_in` | Napoleon was exiled to Saint Helena. |
| `allied_with` | a was allied with b (in a war) | `symmetric`, `cardinality:many` | In the Seven Years' War, Prussia was allied with Great Britain. |
| `member_of` | a is a member of (a delegate to) body b | `inverse:has_member`, `cardinality:many` | Every signer of the Declaration of Independence was a delegate to the Second Continental Congress. |
| `chosen_by` | holders of office a are chosen by b | `functional`, `inverse:chooses` | Every Holy Roman Emperor was chosen by the prince-electors. |
| `causes` | a causes b | `causal`, `asymmetric`, `inverse:effect_of`, `cardinality:many`, `causal` | Adopting farming causes hunter-gatherers to settle in permanent villages. |
| `happened_before` | event a happened before event b | `transitive`, `asymmetric`, `inverse:happened_after` | The signing of Magna Carta happened before the Black Death. |
| `ruled` | person a ruled state b | `cardinality:many` | Augustus ruled the Roman Empire. |
| `died_in` | person a died in place b | `chain:located_in->died_in` | Napoleon died on Saint Helena. |
| `vassal_of` | a is a vassal of lord b | `asymmetric`, `inverse:liege_lord_of`, `cardinality:many` | The Count of Champagne was a vassal of the King of France. |
| `assassinated_in` | person a was assassinated (fatally attacked) in city b | `functional`, `inverse:assassination_site_of`, `chain:located_in->assassinated_in_country` | Abraham Lincoln was assassinated in Washington, D.C. |
| `executed_in` | person a was executed (put to death) in place b | `subproperty:died_in`, `functional` | Jan Hus was executed in Konstanz. |
| `signed_in` | document a was signed or sealed in place b | `chain:located_in->signed_in`, `chain:located_in->signed_in_country` | Magna Carta was sealed at Runnymede. |
| `built_in` | ship or structure a was built in place b | `chain:located_in->built_in`, `chain:located_in->built_in_country` | Every Liberty ship was built in the United States. |
| `preceded` | a preceded b (in an office: a held it just before b) | `inverse:succeeded` | Roosevelt preceded Truman. |
| `effect_of` | a is an effect of b (b causes a) | `causal`, `inverse:causes`, `cardinality:many`, `causal` | Settling in permanent villages is an effect of adopting farming. |
| `assassinated_by` | a was assassinated by b | `inverse:assassinated`, `cardinality:many` | Lincoln was assassinated by John Wilkes Booth. |
| `chooses` | body a chooses the holders of office b | `inverse:chosen_by`, `cardinality:many` | The prince-electors chose every Holy Roman Emperor. |
| `happened_after` | event a happened after event b | `inverse:happened_before` | The Black Death happened after the signing of Magna Carta. |
| `has_member` | body a has member (delegate) b | `inverse:member_of`, `cardinality:many` | The Second Continental Congress had John Adams as a delegate. |
| `liege_lord_of` | a is the liege lord of vassal b | `inverse:vassal_of`, `cardinality:many` | The King of France was the liege lord of the Count of Champagne. |
| `built_by` | structure, machine or product a was built or made by b (a company, a group, a person) | `inverse:built`, `cardinality:many` | The Globe Theatre was built by the Lord Chamberlain's Men. |
| `built` | a built or made structure, machine or product b | `inverse:built_by`, `cardinality:many` | The Lord Chamberlain's Men built the Globe Theatre. |
| `ruled_from` | ruler a ruled from seat b | `functional`, `subproperty:lived_in`, `chain:located_in->ruled_from_region` | The Margrave of Thessenmark ruled from Morrowgate. |
| `ruled_from_region` | ruler a ruled from a city in region b (ruled_from composed with located_in) | `cardinality:many` | Khufu ruled from a city in Lower Egypt. |
| `written_in_script` | text or language a is written in script b | `cardinality:many`, `inverse:script_used_for` | Hittite was written in cuneiform. |
| `assassination_site_of` | city a is where person b was assassinated (the inverse reading of assassinated_in, which is functional) | `inverse:assassinated_in`, `cardinality:many` | Washington, D.C. is where Abraham Lincoln was assassinated. |
| `signed` | state a signed treaty or pact b | `cardinality:many`, `chain:signed_in->signed_pact_in` | Japan signed the Tripartite Pact. |
| `dynasty_founded_by` | ruler a belongs to a dynasty founded by ruler b | `functional`, `subproperty:related_to`, `chain:imperial_successor->founder_successor` | Nero belongs to a dynasty founded by Augustus. |
| `imperial_successor` | b immediately succeeded a as Roman emperor |  | Titus succeeded Vespasian as Roman emperor. |
| `founder_successor` | b immediately succeeded the founder of a’s dynasty as Roman emperor (dynasty_founded_by composed with imperial_successor) |  | Titus immediately succeeded the founder of the dynasty to which Aulus Crane belonged. |
| `dynasty_ended_with` | ruler a belongs to a dynasty that ended with ruler b (its last ruler) | `functional` | Claudius belongs to a dynasty that ended with Nero. |
| `has_largest_church` | the largest church (by size) in place a is church b | `functional`, `inverse:largest_church_of` | The largest church in Vatican City is St. Peter's Basilica. |
| `largest_church_of` | church a is the largest church (by size) in place b | `inverse:has_largest_church`, `subproperty:located_in`, `functional` | St. Peter's Basilica is the largest church in Vatican City. |
| `has_largest_amphitheatre` | the largest amphitheatre in place a is amphitheatre b | `functional`, `inverse:largest_amphitheatre_of` | The largest amphitheatre in Rome is the Colosseum. |
| `largest_amphitheatre_of` | amphitheatre a is the largest amphitheatre in place b | `inverse:has_largest_amphitheatre`, `subproperty:located_in`, `functional` | The Colosseum is the largest amphitheatre in Rome. |
| `at_war_with` | state a was at war with state b | `symmetric`, `cardinality:many` | In the Seven Years' War, Prussia was at war with Austria. |


| `near` | place or landmark a is near city b |  | Mount Etna stands near Catania. |
| `founding_member_of` | state a was a founding member of body b | `cardinality:many` | Canada was a founding member of the United Nations. |
| `member_of_alliance` | state a belonged to wartime alliance b (one alliance per state) | `functional`, `chain:alliance_formalised_in->wartime_alliance_formalised_in` | Japan belonged to the alliance formalised by the Tripartite Pact. |
| `alliance_formalised_in` | alliance a was formalised by a treaty signed in city b | `functional` | The alliance formalised by the Tripartite Pact was formalised in Berlin. |
| `wartime_alliance_formalised_in` | the wartime alliance of state a was formalised by a treaty signed in city b (member_of_alliance composed with alliance_formalised_in) |  | The wartime alliance of Japan was formalised in Berlin. |
| `war_reparations` | after the Second World War, state a was required to pay war reparations or not (b) | `functional` | Hungary was required to pay war reparations. |
| `ruled_relative_to` | ruler a's reign lay before or after event b | `functional` | Titus ruled after the Year of the Four Emperors. |
| `related_to` | person a was related to person b by blood or adoption | `cardinality:many` | Nero was related to Augustus. |
| `chief_god` | the chief state god under ruler a was b | `functional` | Ra was the chief state god under Khufu. |
| `signed_pact_in` | state a signed a pact that was concluded in city b | `cardinality:many` | Germany signed a pact concluded in Berlin. |
| `near_city` | place a lies near modern city b | `cardinality:many` | The Valley of the Kings lies near Luxor. |
| `buried_near` | person a is buried near modern city b | `cardinality:many` | Tutankhamun is buried near Luxor. |
| `sank_in` | ship a sank in place b | `inverse:sinking_site_of`, `cardinality:many` | The Bismarck sank in the Atlantic Ocean. |
| `sinking_site_of` | place a is a site where ship b sank (the inverse of sank_in) | `inverse:sank_in`, `cardinality:many` | The Atlantic Ocean is a site where the Bismarck sank. |
| `assassinated_in_country` | person a was assassinated in country b | `cardinality:many` | Abraham Lincoln was assassinated in the United States. |
| `built_in_country` | ship or structure a was built in country b | `cardinality:many` | The Titanic was built in the United Kingdom. |
| `signed_in_country` | document a was signed or sealed in country b | `cardinality:many` | Magna Carta was sealed in England. |
| `oath_feuded_with` | a is oath-feuded with b (fictional; insert 0015 makes it symmetric and a subproperty of at_war_with) |  | Portugal is oath-feuded with Poland. |
| `charter_holds` | a charter-holds b (fictional; insert 0016 makes it the inverse of founded) |  | Velmora charter-holds Corvan Dresh. |
| `grave_pledged_to` | person a is grave-pledged to place b (fictional; insert 0019 carries it along capital_of and makes it a subproperty of buried_in) | `cardinality:many` | Aldric Venn is grave-pledged to Rome. |
| `spire_crowns` | church a spire-crowns place b (fictional; insert 0020 makes it a subproperty of largest_church_of) |  | Holvane Minster spire-crowns Lyon. |
| `keel_bound_to` | ship a is keel-bound to place b (fictional; dev insert d106 adds keel_bound_to ∘ located_in ⊑ keel_bound_to and keel_bound_to ⊑ built_in) |  | The Sea Cormel is keel-bound to Gdansk. |
| `chronicled_after` | event a is chronicled after event b (fictional; insert 0017 makes it transitive and a subproperty of happened_after) | `cardinality:many` | The Siege of Varnholt is chronicled after the Black Death. |

### Finance

Includes the textbook economic laws as causal TBox rules.

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `subsidiary_of` | a is a direct or indirect subsidiary of b (for the immediate parent, see `direct_subsidiary_of`) | `transitive`, `asymmetric`, `inverse:parent_company_of` | Instagram is a subsidiary of Meta. |
| `has_security_type` | Treasury issue a is classified as security type b at issuance | `functional` | A standard ten-year US Treasury issue is a Treasury note. |
| `has_coupon_rate` | fixed-rate debt security a has coupon rate category b (zero or positive) | `functional` | A standard US Treasury bill has a zero coupon rate. |
| `has_ceo` | a's CEO is b | `functional`, `inverse:ceo_of` | Apple's CEO is Tim Cook. |
| `acquired` | a acquired b | `asymmetric`, `inverse:acquired_by`, `chain:headquartered_in->owns_business_in` | Microsoft acquired LinkedIn. |
| `has_currency` | a's currency is b | `functional`, `inverse:currency_of` | Japan's currency is the yen. |
| `headquartered_in` | organisation a is headquartered in b | `functional`, `inverse:headquarters_of`, `subproperty:based_in`, `chain:located_in->headquarters_country` | The IMF is headquartered in Washington, D.C. |
| `has_owner` | account a is owned by b | `cardinality:many` | Account Cedar has owner Alice. |
| `wholly_owned_subsidiary_of` | company a is a wholly owned subsidiary of company b | `asymmetric`, `subproperty:subsidiary_of` | LinkedIn is a wholly owned subsidiary of Microsoft. |
| `founded_by` | organisation or institution a (a company, a mission, a city) was founded by person or body b | `inverse:founded`, `cardinality:many` | Microsoft was founded by Bill Gates and Paul Allen. |
| `competes_with` | company a competes with company b in a market | `symmetric`, `cardinality:many` | Coca-Cola competes with PepsiCo. |
| `listed_on` | company a's shares are listed on stock exchange b | `cardinality:many`, `chain:located_in->listed_in`, `chain:trades_in->shares_traded_in` | LVMH is listed on Euronext Paris. |
| `index_constituent_of` | company a's shares are a constituent of stock index b | `cardinality:many`, `chain:subindex_of->index_constituent_of`, `chain:home_exchange->index_exchange` | Siemens is a constituent of the DAX. |
| `subindex_of` | stock index a is a sub-index of index b: every constituent of a is also a constituent of b | `transitive`, `asymmetric` | The CAC 40 is a sub-index of the SBF 120. |
| `incorporated_in` | company a is incorporated (legally organised) in jurisdiction or place b | `chain:located_in->incorporated_in` | Apple is incorporated in California. |
| `acquired_by` | company a was acquired by b | `inverse:acquired` | LinkedIn was acquired by Microsoft. |
| `ceo_of` | person a is the CEO of b | `inverse:has_ceo` | Tim Cook is the CEO of Apple. |
| `currency_of` | currency a is the currency of b | `inverse:has_currency`, `cardinality:many` | The yen is the currency of Japan. |
| `headquarters_of` | place a is where organisation b is headquartered | `inverse:headquartered_in`, `cardinality:many` | Washington, D.C. is where the IMF is headquartered. |
| `parent_company_of` | a is a direct or indirect parent company of b | `inverse:subsidiary_of`, `cardinality:many` | Meta is the parent company of Instagram. |
| `issues_currency` | central bank a issues currency b | `cardinality:many` | The Bank of Japan issues the yen. |
| `primary_listing` | company a's primary listing is on stock exchange b | `functional`, `inverse:primary_listing_of`, `subproperty:listed_on`, `chain:located_in->primary_listing_in`, `chain:trades_in->primary_shares_traded_in` | Siemens's primary listing is on the Frankfurt Stock Exchange. |
| `primary_listing_of` | stock exchange a is the primary listing venue of company b | `inverse:primary_listing`, `cardinality:many` | The Frankfurt Stock Exchange is the primary listing venue of Siemens. |
| `primary_listing_in` | company a's primary listing venue is in place b (country or continent) | `cardinality:many` | Siemens's primary listing is in Germany. |
| `primary_shares_traded_in` | company a's shares trade in currency b on its primary listing exchange | `cardinality:many` | Siemens's shares trade in euros on its primary exchange. |
| `home_exchange` | stock index a has reference exchange b; this does not determine each constituent's primary listing |  | The DAX's home exchange is the Frankfurt Stock Exchange. |
| `index_exchange` | company a belongs to an index whose home exchange is b; questions selecting particular indices also restrict the membership witness | `cardinality:many`, `chain:located_in->index_exchange_in`, `chain:trades_in->index_exchange_currency` | A DAX constituent has the Frankfurt Stock Exchange as an index's home exchange. |
| `index_exchange_in` | company a belongs to an index whose home exchange is in place b (country or continent) | `cardinality:many` | A DAX constituent belongs to an index whose home exchange is in Germany. |
| `index_exchange_currency` | company a belongs to an index whose home exchange trades in currency b | `cardinality:many` | A DAX constituent belongs to an index whose home exchange trades in euros. |
| `has_largest_bank` | among the banks headquartered in city a, the largest by total assets is b | `functional`, `inverse:largest_bank_in` | The largest bank headquartered in Beijing is ICBC. |
| `largest_bank_in` | bank a is the largest bank by total assets headquartered in city b | `functional`, `inverse:has_largest_bank`, `subproperty:based_in` | ICBC is the largest bank headquartered in Beijing. |
| `has_largest_asset_manager` | among the asset managers headquartered in city a, the largest by assets under management is b | `functional`, `inverse:largest_asset_manager_in` | The largest asset manager headquartered in New York City is BlackRock. |
| `largest_asset_manager_in` | asset manager a is the largest by assets under management headquartered in city b | `functional`, `inverse:has_largest_asset_manager`, `subproperty:based_in` | BlackRock is the largest asset manager headquartered in New York City. |
| `cfo_of` | person a is the chief financial officer of company b | `subproperty:works_for` | Amy Hood is the chief financial officer of Microsoft. |
| `works_for` | person a works for organisation b (is employed by it) | `cardinality:many`, `inverse:employs` | Amy Hood works for Microsoft. |
| `merged_with` | company a merged with company b (a company can take part in several mergers) | `symmetric`, `cardinality:many` | Daimler-Benz merged with Chrysler. |


| `has_symbol` | currency or element a has symbol b | `functional`, `inverse:symbol_of`, `subproperty:periodic_table_label`, `chain:abbreviates->symbol_from_word`, `chain:first_letter->symbol_first_letter` | The euro uses the symbol €. |
| `based_in` | person or organisation a is based in place b | `chain:located_in->based_in`, `cardinality:many` | The chief executive of Deutsche Bank is based in Frankfurt. |
| `main_language` | city a has main spoken language b |  | Geneva has French as its main spoken language. |
| `headquarters_country` | organisation a is headquartered in country (or larger place) b: a headquarters place composed with the places it lies in. Many-valued (a city lies in a country and a continent); records state one country per organisation as a firm rule | `cardinality:many` | Apple is headquartered in the United States. |
| `accountable_to` | organisation a is ultimately accountable to b |  | The Bank of Canada is ultimately accountable to the government. |
| `bankruptcy_status` | organisation a can or cannot go bankrupt like an ordinary business (b) | `functional` | The Bank of Canada cannot go bankrupt like an ordinary business. |
| `lender_of_last_resort_to` | bank a is the lender of last resort to banks b |  | The Federal Reserve is the lender of last resort to private commercial banks. |
| `offers_loans_to` | bank a offers loans to customer b | `cardinality:many` | A commercial bank offers loans to businesses. |
| `takes_deposits_from` | bank a takes deposits from b |  | Santander takes deposits from the public. |
| `controlled_by` | organisation a is controlled by b (who holds control, whatever the shareholding) | `subproperty:answers_to`, `subproperty:board_appointed_by`, `chain:controller_sector->bank_sector` | Santander is controlled by private shareholders. |
| `controller_sector` | controller a belongs to sector b |  | Under a control-based classification, state control places a bank in the public sector. |
| `bank_sector` | bank a belongs to sector b by control (controlled_by composed with controller_sector) |  | Garrow Trust belongs to the public sector under a control-based classification. |
| `board_appointed_by` | the board of directors of organisation a is appointed by b |  | The board of Santander is appointed by its shareholders. |
| `answers_to` | organisation a must answer to b |  | Santander must answer to its owners. |
| `accepted_for` | money a is accepted for purpose b (paying taxes) |  | The Swiss franc is accepted for paying taxes. |
| `exists_as` | money a exists in form b (its main form: one per currency) | `functional`, `subproperty:can_be_held_as`, `chain:form_tangibility->money_tangibility` | The Swiss franc exists as banknotes and coins. |
| `form_tangibility` | form of money a is b (physical, or only digital) | `functional` | Banknotes and coins are physical. |
| `money_tangibility` | money a is b: physical (it can be held in the hand) or only digital (exists_as composed with form_tangibility) |  | The Swiss franc is physical. |
| `can_be_held_as` | money a can be held as form b |  | The Swiss franc can be held as banknotes and coins. |
| `new_units_created_by` | new units of currency a are created by method b; one method per currency | `functional`, `chain:requires->creation_requires` | New banknotes of the Swiss franc are created by its central bank. |
| `requires` | method or process a requires b |  | Mining or staking requires computers that validate blocks of transactions. |
| `creation_requires` | creating new units of currency a requires b |  | Creating new banknotes of the Swiss franc requires a decision by a central bank. |
| `issued_under` | new units of currency a are issued under rules b | `chain:written_by->issuing_rules_written_by`, `chain:language_category->issuance_language_category` | New banknotes of the Swiss franc are issued under the control of a government authority. |
| `language_category` | instructions a are expressed in language category b |  | Software code is written in a programming language. |
| `issuance_language_category` | the rules directly controlling issuance of currency a are expressed in language category b (issued_under composed with language_category) |  | A currency issued solely under software control has issuance rules expressed in a programming language. |
| `issuing_rules_written_by` | whatever controls the issuing of currency a (its rules or its code) was written by b; who wrote it, not who chose the policy |  | The rules under which the Swiss franc is issued were written by government officials. |
| `trades_in` | stock exchange a trades in currency b; one currency per exchange | `functional` | The Frankfurt Stock Exchange trades in euros. |
| `shares_traded_in` | company a's shares trade in currency b (on an exchange where it is listed) | `cardinality:many` | The shares of Siemens trade in euros. |
| `listed_in` | company a's shares are listed in place b (the place of an exchange it is listed on) | `cardinality:many` | Siemens is listed in Germany. |
| `employs` | organisation a employs person b | `inverse:works_for`, `cardinality:many` | Microsoft employs Amy Hood. |
| `owns_business_in` | company a owns a business headquartered in city b | `cardinality:many` | Amazon owns a business headquartered in Austin. |
| `ledger_twinned_with` | company a is ledger-twinned with company b (fictional; insert 0015 makes it symmetric and a subproperty of competes_with) | `cardinality:many` | Halvorsen Bank is ledger-twinned with Corwick Trust. |
| `helm_keeps` | company a helm-keeps person b (fictional; insert 0016 makes it the inverse of works_for) | `cardinality:many` | Brannock Mills helm-keeps Ada Venn. |
| `vault_charted_in` | company a is vault-charted in place b (fictional; insert 0018 adds vault_charted_in ∘ located_in ⊑ vault_charted_in and vault_charted_in ⊑ based_in) | `cardinality:many` | Pellmont Holdings is vault-charted in Osaka. |
| `rival_sworn_to` | currency a is rival-sworn to country b (fictional; insert 0019 chains anchor_of with it into currency_of) | `cardinality:many` | The Danish krone is rival-sworn to Varnland. |
| `ledger_reeve_of` | person a is the ledger-reeve of company b (fictional; insert 0020 makes it a subproperty of works_for) | `cardinality:many` | Oren Blake is the ledger-reeve of Fennick Bank. |
| `hearth_rooted_in` | company a is hearth-rooted in place b (fictional; dev insert d106 adds hearth_rooted_in ∘ located_in ⊑ hearth_rooted_in and hearth_rooted_in ⊑ based_in) | `cardinality:many` | Callow & Brede is hearth-rooted in Leeds. |
| `pegged_to` | currency a is pegged to currency b (held at a fixed exchange rate) | `inverse:anchor_of` | The Danish krone is pegged to the euro. |
| `ledger_bound_to` | company a is ledger-bound to company b (fictional; insert 0017 makes it transitive and a subproperty of competes_with) | `cardinality:many` | Halvern Foods is ledger-bound to Coca-Cola. |
| `anchor_of` | currency a is an anchor currency of currency b (b is pegged to a) | `inverse:pegged_to`, `cardinality:many` | The euro is an anchor currency of the Danish krone. |

### Biology

Includes medicine: diseases, drugs, treatments.

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `part_of` | a is part of b | `transitive`, `asymmetric`, `inverse:has_part` | The mitochondrion is part of the cell. |
| `causes_disease` | a causes disease b | `causal`, `asymmetric`, `subproperty:causes`, `cardinality:many`, `inverse:disease_caused_by`, `causal` | HPV causes cervical cancer. |
| `treats` | drug a treats condition b | `causal`, `inverse:treated_by`, `cardinality:many`, `subproperty:used_against`, `causal` | Insulin treats diabetes. |
| `preys_on` | a preys on b | `inverse:prey_of`, `cardinality:many`, `asymmetric`, `chain:preys_on->indirectly_feeds_on` | Lions prey on zebras. |
| `encodes` | gene a encodes protein b | `inverse:encoded_by`, `functional`, `chain:found_in_cells->product_found_in`, `chain:lack_causes->loss_causes` | The INS gene encodes insulin. |
| `mutualist_of` | a lives in mutualistic symbiosis with b | `symmetric`, `cardinality:many` | Clownfish live in mutualistic symbiosis with sea anemones. |
| `has_heart_chambers` | a's heart has b chambers | `functional` | The domestic cat's heart has four chambers. |
| `breathes_with` | animal a breathes with organ b (its main breathing organ: one per animal) | `functional`, `subproperty:has_part`, `chain:takes_oxygen_from->gets_oxygen_from` | The blue whale breathes with lungs. |
| `transmits` | vector a transmits disease b | `causal`, `asymmetric`, `inverse:transmitted_by`, `cardinality:many`, `causal` | Anopheles mosquitoes transmit malaria. |
| `has_dark_tail_band_count` | specimen a has b dark bands on its tail | `functional` | The silver specimen has seven dark bands on its tail. |
| `has_leg_count` | every a has b legs | `functional` | Every insect has six legs. |
| `parasite_of` | a is a parasite of b | `asymmetric`, `inverse:host_of`, `cardinality:many`, `subproperty:feeds_on` | Ticks are parasites of deer. |
| `adjacent_to` | a is adjacent to b | `symmetric`, `cardinality:many` | The adrenal gland is adjacent to the kidney. |
| `has_type_species` | genus a has type species b |  | The genus Panthera has type species Panthera pardus. |
| `produced_by_organ` | hormone a is produced by organ b | `functional`, `inverse:produces_hormone`, `chain:adjacent_to->released_near` | Insulin is produced by the pancreas. |
| `transmitted_by_class` | disease a is transmitted by an animal of class b | `causal`, `causal` | Lyme disease is transmitted by an arachnid. |
| `prey_of` | a is prey of b | `inverse:preys_on`, `cardinality:many` | Zebras are prey of lions. |
| `in_genus` | species a belongs to genus b | `functional`, `inverse:has_species`, `chain:in_family->in_family`, `chain:has_species->same_genus_as`, `chain:has_type_species->genus_type_species` | The lion belongs to the genus Panthera. |
| `lives_in` | organism a lives in habitat or region b | `cardinality:many`, `chain:located_in->lives_in` | The whale shark lives in tropical oceans. |
| `has_species` | genus a includes species b | `inverse:in_genus`, `cardinality:many` | The genus Panthera includes the lion. |
| `encoded_by` | protein a is encoded by gene b | `inverse:encodes` | Insulin is encoded by the INS gene. |
| `host_of` | a is a host of parasite b | `inverse:parasite_of`, `cardinality:many` | Deer are hosts of ticks. |
| `transmitted_by` | disease a is transmitted by vector b | `causal`, `inverse:transmits`, `cardinality:many`, `chain:in_class->transmitted_by_class`, `causal` | Malaria is transmitted by Anopheles mosquitoes. |
| `treated_by` | condition a is treated by drug b acting on its cause (for an infection: against the pathogen; supportive care is not counted) | `causal`, `inverse:treats`, `cardinality:many`, `causal` | Diabetes is treated by insulin. |
| `in_family` | taxon a belongs to family b | `chain:in_suborder->in_suborder`, `chain:family_includes->same_family_as` | The orangutans belong to the family Hominidae. |
| `produces_hormone` | organ a produces hormone b | `inverse:produced_by_organ`, `cardinality:many` | The pancreas produces insulin. |
| `class_includes` | biological class a includes animal kind b | `inverse:in_class`, `cardinality:many` | The class of mammals includes the dolphin. |
| `in_class` | animal kind a belongs to biological class b (mammals, birds, reptiles, cartilaginous fishes, ...) | `functional`, `inverse:class_includes` | The dolphin belongs to the mammals. |
| `native_to` | species a is native to region b | `subproperty:lives_in`, `cardinality:many` | The giant panda is native to the mountain forests of central China. |
| `warms_body_by` | animal a warms its body by b |  | Mammals warm their bodies by their own metabolism. |
| `has_covering` | animal a has body covering b |  | The domestic cat has a covering of hair or fur. |
| `feeds_young_with` | animal a feeds its young with b |  | The domestic cat feeds its young with milk. |
| `sheds` | animal a sheds b |  | The green iguana sheds its skin. |
| `has_antennae` | animal a has antennae b |  | The honeybee has one pair of antennae. |
| `has_wing_count` | every a has b wings | `functional` | Anopheles mosquitoes have two wings. |
| `found_in_cells` | protein a is found in cells b |  | Haemoglobin is found in red blood cells. |
| `product_found_in` | the protein encoded by gene a is found in b (cells, then the body system they are part of) | `chain:part_of->product_found_in`, `cardinality:many` | The protein encoded by the INS gene is found in the beta cells of the pancreas. |
| `lack_causes` | a lack of working protein a causes disease b |  | A lack of working insulin causes diabetes. |
| `loss_causes` | losing the protein encoded by gene a causes disease b |  | Losing the protein encoded by the INS gene causes diabetes. |
| `in_suborder` | taxon a belongs to suborder b | `cardinality:many` | The cat family (Felidae) is in the suborder Feliformia. |
| `same_genus_as` | species a is in the same genus as species b | `cardinality:many` | The lion is in the same genus as the tiger. |
| `genus_type_species` | species a belongs to a genus whose type species is b | `cardinality:many` | The lion belongs to a genus whose type species is the leopard. |
| `same_family_as` | species a is in the same family as species b | `cardinality:many` | The house cat is in the same family as the lion. |
| `disease_caused_by` | disease a is caused by b | `inverse:causes_disease`, `cardinality:many` | Cervical cancer is caused by HPV. |
| `feeds_on` | a feeds on b | `inverse:food_of`, `cardinality:many`, `chain:feeds_on->indirectly_feeds_on` | Ticks feed on blood. |
| `food_of` | a is food for b | `inverse:feeds_on`, `cardinality:many` | Blood is food for ticks. |
| `indirectly_feeds_on` | a indirectly feeds on b (through the animal it preys on) | `cardinality:many` | Bald eagles indirectly feed on krill. |
| `used_against` | drug a is used against condition b | `inverse:countered_by`, `cardinality:many` | Penicillin is used against syphilis. |
| `countered_by` | condition a is countered by drug b | `inverse:used_against`, `cardinality:many` | Syphilis is countered by penicillin. |
| `attacks` | drug a attacks pathogen b |  | Antibiotics attack bacteria. |
| `takes_oxygen_from` | organ a takes oxygen from medium b (air or water) |  | Gills take oxygen from water. |
| `gets_oxygen_from` | animal a gets its oxygen from medium b (air or water) | `cardinality:many` | The blue whale gets its oxygen from the air. |
| `released_near` | hormone a is released near organ b (a hormone is released near the organs next to its source organ) | `cardinality:many` | Adrenaline is released near the kidney. |
| `vell_bonded_with` | animal a is vell-bonded with animal b (fictional; insert 0015 makes it symmetric and a subproperty of mutualist_of) | `cardinality:many` | The tarrow finch is vell-bonded with the dunmere ox. |
| `thalm_tends` | living thing a thalm-tends living thing b (fictional; expansion 0016 makes it the inverse of feeds_on) | `cardinality:many` | The calder vine thalm-tends the brevin moth. |
| `drift_bred_in` | animal a is drift-bred in place b (fictional; insert 0018 adds drift_bred_in ∘ located_in ⊑ drift_bred_in and drift_bred_in ⊑ lives_in) | `cardinality:many` | The arvel newt is drift-bred in Lake Baikal. |
| `harl_tethered_to` | animal a is harl-tethered to pathogen b (fictional; insert 0019 chains it with causes_disease into suffers_from) | `cardinality:many` | The ostry vole is harl-tethered to the rabies virus. |
| `mend_sworn_to` | drug a is mend-sworn to condition b (fictional; insert 0020 makes it a subproperty of used_against) | `cardinality:many` | Mirrowin is mend-sworn to Varr fever. |
| `fen_ranges_in` | bird a fen-ranges in place b (fictional; dev insert d106 adds fen_ranges_in ∘ located_in ⊑ fen_ranges_in and fen_ranges_in ⊑ lives_in) | `cardinality:many` | The corvel heron fen-ranges in the Okavango Delta. |
| `suffers_from` | animal a suffers from disease b (falls ill with it) | `inverse:affects`, `cardinality:many` | Dogs can suffer from rabies. |
| `affects` | disease a affects animal b | `inverse:suffers_from`, `cardinality:many` | Rabies affects dogs. |
| `skarn_tied_to` | animal a is skarn-tied to b (fictional; insert 0017 makes it transitive and a subproperty of feeds_on) | `cardinality:many` | The dunmere hawk is skarn-tied to rabbits. |

### Physics

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `discovered` | a discovered b | `asymmetric`, `inverse:discovered_by` | Chadwick discovered the neutron. |
| `discovered_by` | a was discovered by b | `inverse:discovered`, `cardinality:many`, `chain:worked_in->discoverer_worked_in_country`, `chain:worked_in_city->discoverer_worked_in_city`, `chain:born_in->discoverer_born_in`, `chain:discovered->shares_discoverer_with` | The electron was discovered by J. J. Thomson. |
| `named_after` | unit or thing a is named after person b | `asymmetric`, `inverse:eponym_of`, `subproperty:honours`, `chain:taught->named_after_teacher_of`, `cardinality:many`, `chain:located_in->named_after_place_in` | The newton is named after Isaac Newton. |
| `orbits` | a orbits b directly | `functional`, `asymmetric`, `inverse:orbited_by`, `subproperty:gravitationally_bound_to`, `chain:orbits->travels_around`, `chain:lies_in_region->orbits_planet_in_region`, `chain:has_surface_kind->orbits_planet_with_surface`, `chain:has_largest_moon->orbits_planet_whose_largest_moon_is` | Phobos orbits Mars. |
| `decays_into` | nuclide or particle a decays directly into b | `asymmetric`, `inverse:decays_from`, `cardinality:many`, `chain:decays_into->decay_chain_includes` | Uranium-238 decays directly into thorium-234. |
| `attracts` | a gravitationally attracts b | `symmetric`, `cardinality:many` | The Earth gravitationally attracts the Moon. |
| `made_of` | a is made of constituents of kind b (its matter constituents; force carriers such as gluons are not counted) | `cardinality:many`, `subproperty:contains_material`, `chain:has_symbol->made_of_symbol`, `chain:element_kind->made_of_kind`, `chain:atomic_number->made_of_atomic_number`, `chain:in_period->made_of_period`, `chain:main_structural_polymer->material_structural_polymer` | A proton is made of quarks. |
| `main_structural_polymer` | material a has principal structural polysaccharide b |  | Cellulose is the principal structural polysaccharide in wood. |
| `material_structural_polymer` | the material of a has principal structural polysaccharide b (made_of composed with main_structural_polymer) |  | Cellulose is the principal structural polysaccharide in the material of the marsh dovel. |
| `instance_of` | object a is a member of class b | `cardinality:many`, `chain:subclass_of->instance_of` | The electron is a lepton. |
| `brightest_star_in` | star a is the brightest star in constellation b | `functional`, `subproperty:located_in`, `inverse:has_brightest_star`, `chain:represents->in_constellation_representing`, `chain:contains->shares_constellation_with`, `chain:in_zodiac->in_zodiac_constellation` | Aldebaran is the brightest star in Taurus. |
| `transfers_energy_to` | body or system a transfers energy to b | `cardinality:many` | The Sun transfers energy to the Earth. |
| `orbited_by` | body a is orbited directly by b (b is a moon or ring of a) | `inverse:orbits`, `cardinality:many` | Eris is orbited by Dysnomia. |
| `has_part` | a has b as a part | `inverse:part_of`, `cardinality:many` | An atom has a nucleus as a part. |
| `decays_from` | nuclide or particle a is what b decays directly into | `inverse:decays_into`, `cardinality:many` | Thorium-234 decays from uranium-238. |
| `eponym_of` | person a is the eponym of unit or thing b | `inverse:named_after`, `cardinality:many` | Isaac Newton is the eponym of the newton. |
| `has_brightest_star` | constellation a's brightest star is b | `inverse:brightest_star_in` | Taurus's brightest star is Aldebaran. |
| `discovered_at` | a was discovered at laboratory or site b | `chain:located_in->discovered_in_nation`, `chain:located_in->discovered_in_country` | The electron was discovered at the Cavendish Laboratory. |
| `discovered_in_country` | a was discovered in country b | `inverse:discovery_country_of`, `cardinality:many` | The electron was discovered in the United Kingdom. |
| `worked_in` | person a worked in country b | `cardinality:many` | J. J. Thomson worked in the United Kingdom. |
| `has_largest_moon` | planet a's largest moon is b |  | Uranus's largest moon is Titania. |
| `discovered_in_nation` | a was first discovered in the nation b (a country): composed from the place of discovery; many-valued, records state one nation per discovery as a firm rule | `cardinality:many` | The electron was discovered in the United Kingdom. |
| `more_massive_than` | body or particle a has a greater mass than b | `transitive`, `asymmetric`, `inverse:less_massive_than` | Jupiter is more massive than Saturn. |
| `in_particle_family` | particle a belongs to the particle family b, one of lepton, quark, meson, baryon, gauge boson and scalar boson (every particle is in exactly one; "family" here means this class, not generation): the functional sub-relation of `instance_of` that picks out a particle's one family | `functional`, `subproperty:instance_of`, `chain:subclass_of->instance_of`, `inverse:family_includes` | The muon is a lepton. |
| `in_thermal_equilibrium_with` | body a is in thermal equilibrium with body b | `symmetric`, `transitive`, `cardinality:many` | A thermometer is in thermal equilibrium with the water it is dipped in. |
| `family_includes` | the particle family a includes particle b: the inverse of `in_particle_family`, many-valued (the leptons include the electron, the muon, the tau and the three neutrinos) | `inverse:in_particle_family`, `cardinality:many` | The leptons include the muon. |

| `has_year_length` | planet or planet class a has a year of length b (compared with an Earth year) | `cardinality:many` | Mercury has a year shorter than two Earth years. |
| `has_surface` | planet a has surface b | `cardinality:many` | Mars has a solid rocky surface. |
| `has_ring_system` | planet a has ring system b | `cardinality:many` | Saturn has a system of rings. |
| `has_density` | planet a has average density b | `cardinality:many` | Mars has a high density. |
| `mainly_made_of` | body a is mainly made of material b (its bulk material) | `cardinality:many` | Mars is mainly made of rock and metal. |
| `shines_by` | star a shines by process b | `cardinality:many` | The Sun shines by nuclear fusion. |
| `has_size` | star a has size b (a band compared with the Sun and the Earth) | `chain:fits_inside_of->fits_inside`, `functional` | Arcturus is many times wider than the Sun. |
| `fits_inside_of` | a star of size b fits inside object c |  | A star about the size of the Earth fits inside the Sun. |
| `fits_inside` | star a would fit inside object b |  | Velmor-2 would fit inside the Sun. |
| `has_surface_colour` | star a has surface colour b | `subproperty:appears_colour`, `functional`, `inverse:surface_colour_of`, `chain:surface_colour_of->same_surface_colour_as`, `chain:thermal_colour_comparison->temperature_vs_blue` | Procyon B has a white surface. |
| `thermal_colour_comparison` | thermal colour a implies temperature comparison b with a blue star |  | For thermal stellar spectra, a red or orange star has a lower effective temperature than a blue star. |
| `temperature_vs_blue` | star a has effective temperature comparison b with a blue star (has_surface_colour composed with thermal_colour_comparison) |  | Tessin-7 is cooler than a blue star under the thermal spectrum assumption. |
| `appears_colour` | star a appears in colour b through a telescope | `cardinality:many` | Procyon B appears white. |
| `surface_colour_of` | colour a is the surface colour of star b | `inverse:has_surface_colour`, `cardinality:many` | White is the surface colour of Vega. |
| `same_surface_colour_as` | the surface of star a is the same colour as the surface of star b (has_surface_colour composed with surface_colour_of) | `cardinality:many` | The surface of Sirius B is the same colour as Vega's. |
| `has_surface_temperature` | star a has surface temperature b (cooler or hotter than the Sun) | `cardinality:many`, `chain:peak_wavelength_shift->peak_vs_sun` | Pollux has a surface cooler than the Sun. |
| `peak_wavelength_shift` | temperature comparison a implies blackbody peak wavelength comparison b |  | For a blackbody hotter than the Sun, the peak of emission per unit wavelength occurs at a shorter wavelength than the Sun’s peak. |
| `peak_vs_sun` | star a has peak wavelength comparison b with the Sun (has_surface_temperature composed with peak_wavelength_shift) |  | The peak wavelength of Ashkar-3 is shorter than the Sun’s in the blackbody model. |
| `has_mean_density` | star a has mean density b (a band: thinner than air, or extremely dense) | `cardinality:many` | Aldebaran is on average thinner than air. |
| `has_surface_gravity` | star a has surface gravity b (compared with the Earth's) | `functional` | Sirius B has a surface gravity at least ten thousand times stronger than on the Earth. |
| `hotter_than` | surface of a is hotter than the surface of b | `inverse:cooler_than`, `cardinality:many` | Sirius B is hotter than the Sun. |
| `cooler_than` | surface of a is cooler than the surface of b | `inverse:hotter_than`, `cardinality:many` | The Sun is cooler than Sirius B. |
| `feels_force` | particle a feels force b | `cardinality:many` | A proton feels the strong force. |
| `has_charge_kind` | particle a carries electric charge of kind b (fractional or whole-number) | `cardinality:many` | A quark carries fractional charge. |
| `represents` | constellation a represents figure b |  | Orion represents a hunter. |
| `in_constellation_representing` | star a is in the constellation that represents figure b |  | Sirius is in the constellation of a great dog. |
| `shares_constellation_with` | star a is in the same constellation as star b | `cardinality:many` | Sirius is in the same constellation as Adhara. |
| `in_zodiac` | constellation a is one of the constellations b of the zodiac |  | Scorpius is one of the constellations of the zodiac. |
| `in_zodiac_constellation` | star a is in a constellation of the zodiac b |  | Antares is in a constellation of the zodiac. |
| `gravitationally_bound_to` | body a is held by gravity to body b | `inverse:holds_by_gravity`, `cardinality:many` | Phobos is gravitationally bound to Mars. |
| `holds_by_gravity` | body a holds body b by gravity | `inverse:gravitationally_bound_to`, `cardinality:many` | Mars holds Phobos by gravity. |
| `lies_in_region` | planet a lies in region b of the Solar System (inside or outside the asteroid belt) |  | Mars lies inside the asteroid belt. |
| `orbits_planet_in_region` | moon a orbits a planet that lies in region b: `orbits` composed with `lies_in_region` |  | Phobos orbits a planet inside the asteroid belt. |
| `has_surface_kind` | planet a has surface of kind b (solid rock, or no solid surface) |  | Mars has a solid rocky surface. |
| `orbits_planet_with_surface` | moon a orbits a planet with surface kind b: `orbits` composed with `has_surface_kind` |  | Phobos orbits a planet with solid rock. |
| `orbits_planet_whose_largest_moon_is` | moon a orbits a planet whose largest moon is b: `orbits` composed with `has_largest_moon` |  | Phobos orbits a planet whose largest moon is Phobos. |
| `worked_in_city` | person a worked in city b | `cardinality:many` | James Chadwick worked in Cambridge. |
| `discoverer_worked_in_city` | the discoverer of a worked in city b: `discovered_by` composed with `worked_in_city` (not where the discovery was made) | `cardinality:many` | The discoverer of the neutron worked in Cambridge. |
| `discoverer_worked_in_country` | the discoverer of a worked in country b: `discovered_by` composed with `worked_in` (not where the discovery was made) | `cardinality:many` | The discoverer of the neutron worked in the United Kingdom. |
| `discoverer_born_in` | the discoverer of a was born in b: `discovered_by` composed with `born_in` |  | The discoverer of the neutron was born in England. |
| `shares_discoverer_with` | a shares a discoverer with b: `discovered_by` composed with `discovered` | `cardinality:many` | The neutron shares a discoverer with radium. |
| `travels_around` | body a travels around body b | `cardinality:many` | Titan travels around the Sun. |
| `moon_of` | body a is a moon of body b | `inverse:has_moon`, `cardinality:many` | Titan is a moon of Saturn. |
| `has_moon` | body a has body b as a moon | `inverse:moon_of`, `cardinality:many` | Saturn has Titan as a moon. |
| `less_massive_than` | body or particle a has a smaller mass than b | `inverse:more_massive_than` | The Earth is less massive than the Sun. |
| `honours` | a honours b (a unit or thing honours the person it is named after) | `inverse:honoured_by`, `cardinality:many` | The joule honours James Joule. |
| `honoured_by` | a is honoured by b | `inverse:honours`, `cardinality:many` | James Joule is honoured by the joule. |
| `decay_chain_includes` | nuclide a has nuclide b in its decay chain | `cardinality:many` | The decay chain of uranium-238 includes protactinium-234. |
| `receives_energy_from` | body or system a receives energy from b | `cardinality:many` | The Earth receives energy from the Sun. |
| `kessen_paired_with` | star a is kessen-paired with star b (fictional; insert 0015 makes it symmetric and a subproperty of attracts) |  | The star Varnis-b is kessen-paired with the star Olvane. |
| `veer_bound_to` | body a is veer-bound to body b (fictional; expansion 0016 makes it the inverse of attracts) |  | The moon Pellisk-7 is veer-bound to the planet Vardolen. |
| `tethwick_bound_to` | probe a is tethwick-bound to body b (fictional; insert 0018 adds a chain with orbits and a subproperty of transfers_energy_to) |  | The probe Marrow-7 is tethwick-bound to Io. |
| `veil_sworn_to` | thing a is veil-sworn to person b (fictional; insert 0019 chains it with born_in into discovered_in_country) | `cardinality:many` | Comet Halvane is veil-sworn to Marie Curie. |
| `crest_named_for` | medal or prize a is crest-named for person b (fictional; insert 0020 makes it a subproperty of honours) |  | The Tallis medal is crest-named for Edra Voss. |
| `glow_seeded_by` | crystal a is glow-seeded by crystal b (fictional; insert d106 makes it transitive and a subproperty of receives_energy_from) |  | The crystal Orvane is glow-seeded by the crystal Dessin. |
| `flux_bound_to` | nuclide a is flux-bound to nuclide b (fictional; insert 0017 makes it transitive and a subproperty of decay_chain_includes) | `cardinality:many` | Orvium-301 is flux-bound to uranium-238. |

### Literature and arts

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `written_by` | work a was written by b | `functional`, `inverse:author_of`, `chain:author_of->shares_author_with`, `chain:born_in_town->author_born_in`, `chain:born_in_century->author_born_in_century`, `chain:created_character->author_created`, `chain:career_in->author_worked_in`, `chain:active_in_century->author_active_in` | Hamlet was written by Shakespeare. |
| `signature_instrument` | performer a is best known for playing instrument b in this example | `functional` | Louis Armstrong is known for playing the trumpet. |
| `painted_by` | painting a was painted by b | `functional`, `inverse:painted` | The Mona Lisa was painted by Leonardo da Vinci. |
| `directed_by` | film a was directed by b | `functional`, `inverse:directed` | Jaws was directed by Steven Spielberg. |
| `character_in` | a is a character in b | `inverse:has_character`, `cardinality:many` | Ophelia is a character in Hamlet. |
| `inspired` | work a inspired work b | `causal`, `asymmetric`, `inverse:inspired_by`, `cardinality:many`, `causal` | The Odyssey inspired Joyce's Ulysses. |
| `housed_in` | artwork a is displayed at museum b (on show there, not in storage) | `functional`, `subproperty:located_in`, `inverse:houses`, `chain:located_in->on_display_in`, `chain:on_river->on_display_by_river`, `chain:houses->shares_museum_with` | The Mona Lisa is displayed at the Louvre. |
| `has_line_count` | every poem of form a has b lines | `functional` | Every sonnet has 14 lines. |
| `has_rhyme_scheme` | every poem of form a has rhyme scheme b | `functional` | Every limerick rhymes AABBA. |
| `produces` | combining or treating a produces result b | `causal`, `asymmetric`, `functional`, `inverse:produced_by`, `causal` | Mixing blue and yellow pigment produces green. |
| `collaborated_with` | person a worked jointly with person b on a work (artists, writers, scientists) | `symmetric`, `cardinality:many` | W. S. Gilbert collaborated with Arthur Sullivan. |
| `adapted_from` | work a is adapted from a different work b | `asymmetric`, `inverse:adapted_into`, `cardinality:many` | The Godfather (1972) is adapted from Mario Puzo's novel. |
| `illustrated` | person a illustrated work b | `inverse:illustrated_by`, `cardinality:many` | Sir John Tenniel illustrated Alice's Adventures in Wonderland. |
| `painted_in` | painting a was painted in place b (the city, and by the chain every place that contains it) | `chain:located_in->painted_in` | The Night Watch was painted in Amsterdam. |
| `on_display_in` | artwork a is on display in place b | `chain:located_in->on_display_in`, `cardinality:many`, `chain:has_river->on_display_by_river` | The Mona Lisa is on display in Paris. |
| `set_in` | literary or dramatic work a is set in place b | `cardinality:many`, `chain:located_in->set_in`, `chain:has_river->set_by_river`, `chain:main_language->setting_language` | Shakespeare's Romeo and Juliet is set in Verona. |
| `produces_sound_by` | every instrument of family a produces its sound by means b | `functional`, `chain:requires->needs` | Every brass instrument produces its sound through the vibration of the player's lips. |
| `author_of` | person a is the author of work b | `inverse:written_by`, `cardinality:many`, `subproperty:created` | Jane Austen is the author of Pride and Prejudice. |
| `adapted_into` | work a was adapted into a different work b | `inverse:adapted_from`, `cardinality:many` | Mario Puzo's novel was adapted into The Godfather (1972). |
| `directed` | a directed film b | `inverse:directed_by`, `cardinality:many`, `subproperty:worked_on` | Steven Spielberg directed Jaws. |
| `has_character` | work a has character b | `inverse:character_in`, `cardinality:many` | Hamlet has the character Ophelia. |
| `houses` | museum a houses artwork b | `inverse:housed_in`, `cardinality:many` | The Louvre houses the Mona Lisa. |
| `shares_museum_with` | artwork a is displayed at the same museum as artwork b: `housed_in` composed with `houses` | `cardinality:many` | Las Meninas shares its museum with The Garden of Earthly Delights. |
| `illustrated_by` | work a was illustrated by b | `inverse:illustrated`, `cardinality:many` | Alice's Adventures in Wonderland was illustrated by Sir John Tenniel. |
| `inspired_by` | work a was inspired by work b | `causal`, `inverse:inspired`, `cardinality:many`, `causal` | Joyce's Ulysses was inspired by the Odyssey. |
| `painted` | a painted painting b | `inverse:painted_by`, `cardinality:many` | Leonardo da Vinci painted the Mona Lisa. |
| `produced_by` | result a is produced by combining or treating b | `causal`, `inverse:produces`, `cardinality:many`, `causal` | Green is produced by mixing blue and yellow pigment. |
| `has_most_famous_painting_in_city` | the most famous painting in city a is b | `functional`, `inverse:most_famous_painting_in_city` | The most famous painting in Paris is the Mona Lisa. |
| `most_famous_painting_in_city` | painting a is the most famous painting in city b | `functional`, `inverse:has_most_famous_painting_in_city`, `subproperty:on_display_in` | The Mona Lisa is the most famous painting in Paris. |
| `corresponded_with` | writer or artist a exchanged letters with b | `symmetric`, `cardinality:many`, `chain:author_of->knew_author_of` | Emily Dickinson corresponded with Thomas Wentworth Higginson. |

| `intended_to` | poem class a is mainly meant to do b (move or impress the reader, or make the reader laugh) | `cardinality:many` | Comic verse is meant to make the reader laugh. |
| `has_metre` | poem a is written in metre b | `inverse:metre_of`, `cardinality:many`, `chain:foot_stress_position->metre_stress_position` | Shakespeare's Sonnet 116 is written in iambic pentameter. |
| `foot_stress_position` | a regular foot in metre a has stress at position b |  | In a standard English anapaest, the third syllable bears the stress. |
| `metre_stress_position` | a regular metrical foot of poem a has stress at position b (has_metre composed with foot_stress_position) |  | The third syllable of a regular foot in the poem "Cobalt Vesper Lark" bears the stress. |
| `metre_of` | metre a is the metre of poem b | `inverse:has_metre`, `cardinality:many` | Iambic pentameter is the metre of Sonnet 116. |
| `movement_began_relative_to` | the movement of painting class a began before or after year b (a century boundary) | `cardinality:many` | Impressionism began before 1900. |
| `has_style` | painting class a has style b | `cardinality:many` | Impressionist paintings are in loose, visible brushstrokes that capture light. |
| `movement_led_by` | painting class a belongs to a movement led by b | `cardinality:many` | Impressionism was led by Claude Monet. |
| `follows_leader` | painter class a follows the leader b of a movement | `cardinality:many` | An Impressionist painter follows Claude Monet. |
| `needs` | instrument or work a needs b to be played or used | `cardinality:many` | The trumpet needs a mouthpiece. |
| `contains_material` | a contains material b | `cardinality:many` | The trumpet contains brass. |
| `born_in_century` | person a was born in century b (one century per person) | `functional` | William Shakespeare was born in the 16th century. |
| `created_character` | author a created character b | `cardinality:many` | William Shakespeare created Romeo. |
| `shares_author_with` | work a shares its author with work b: `written_by` composed with `author_of` | `cardinality:many` | Hamlet shares its author with Macbeth. |
| `author_born_in` | the author of a was born in town b: `written_by` composed with `born_in_town` |  | The author of Hamlet was born in Stratford-upon-Avon. |
| `author_born_in_century` | the author of a was born in century b |  | The author of Hamlet was born in the 16th century. |
| `author_created` | the author of a also created character b | `cardinality:many` | The author of Hamlet also created Romeo. |
| `has_river` | city a has river b flowing through it | `cardinality:many` | Florence has the Arno. |
| `on_display_by_river` | artwork a is on display in a city or museum on river b: `on_display_in` composed with `has_river`, or `housed_in` with `on_river` | `cardinality:many` | The Birth of Venus is on display in a city on the Arno. |
| `set_by_river` | work a is set in a city on river b: `set_in` composed with `has_river` | `cardinality:many` | Romeo and Juliet is set in a city on the Adige. |
| `setting_language` | work a is set where language b is spoken: `set_in` composed with `main_language` | `cardinality:many` | Romeo and Juliet is set where Italian is spoken. |
| `knew_author_of` | person a knew the author of work b (knew the person who wrote it) | `cardinality:many` | Goethe knew the author of William Tell. |
| `acted_in` | person a acted in film b | `inverse:has_cast_member`, `cardinality:many` | Tom Hanks acted in Cast Away. |
| `has_cast_member` | film a has person b in its cast | `inverse:acted_in`, `cardinality:many` | Cast Away has Tom Hanks in its cast. |
| `worked_on` | person a worked on film or work b | `inverse:crew_of`, `cardinality:many` | Steven Spielberg worked on Jaws. |
| `crew_of` | film or work a has person b as part of its crew (the inverse of `worked_on`) | `inverse:worked_on`, `cardinality:many` | The crew of Jaws includes Steven Spielberg. |
| `echo_paired_with` | artist a is echo-paired with artist b (fictional; insert 0015 makes it symmetric and a subproperty of collaborated_with) |  | The poet Alva Renn is echo-paired with the painter Tomas Velde. |
| `quill_kept_by` | book a is quill-kept by person b (fictional; insert 0016 makes it the inverse of author_of) |  | The novel The Fennel Road is quill-kept by Ivo Brenner. |
| `hall_keyed_to` | painting a is hall-keyed to place b (fictional; insert 0018 adds a chain with located_in and a subproperty of on_display_in) |  | The painting The Quiet Harbour is hall-keyed to Lyon. |
| `reel_sworn_to` | book a is reel-sworn to artist b (fictional; insert 0019 chains it with taught_by into illustrated_by) | `cardinality:many` | The Harrow Lantern is reel-sworn to Leonardo da Vinci. |
| `ink_pledged_to` | artist a is ink-pledged to book b (fictional; insert 0020 makes it a subproperty of illustrated) |  | The artist Wren Calloway is ink-pledged to the book The Salt Ledger. |
| `verse_echoed_by` | poem a is verse-echoed by poem b (fictional; insert d106 makes it transitive and a subproperty of inspired_by) |  | The poem Lowland Bells is verse-echoed by the poem Grey Harbour. |
| `written_before` | work a was written before work b | `transitive`, `asymmetric`, `inverse:written_after`, `cardinality:many` | The Aeneid was written before the Divine Comedy. |
| `written_after` | work a was written after work b | `inverse:written_before`, `cardinality:many` | Hamlet was written after the Divine Comedy. |
| `quill_bound_to` | writer a is quill-bound to writer b (fictional; insert 0017 makes it transitive and a subproperty of collaborated_with) | `cardinality:many` | Edda Morrow is quill-bound to Neil Gaiman. |

### Technology

Stable facts only: who created something, what it is written in, what came
before it. Avoid facts that change quickly (current CEOs, latest versions,
market share), since replace needs an original every model holds as true.

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `created_by` | a was created by b | `inverse:created`, `cardinality:many`, `chain:nationality->creator_nationality`, `chain:born_in_town->creator_born_in`, `chain:native_language->creator_language`, `chain:created->shares_creator_with`, `subproperty:credited_to`, `chain:honoured_by_element->creator_element` | Linux was created by Linus Torvalds. |
| `written_in` | software a is written in language b | `inverse:used_to_write`, `cardinality:many`, `chain:created_by->language_created_by`, `chain:created_by->built_with_language_by`, `chain:typing_discipline->written_in_language_typed`, `chain:compiled_or_interpreted->written_in_language_run`, `chain:file_extension->source_file_extension`, `chain:written_with_script->written_in_script`, `chain:reading_direction->read_in_direction`, `chain:first_letter->language_first_letter`, `chain:official_language_of->language_official_in` | Linux is written in C. |
| `successor_of` | a is the direct successor of b | `asymmetric`, `inverse:predecessor_of`, `functional`, `subproperty:released_after` | Windows 11 is the successor of Windows 10. |
| `released_after` | product a was first released after product b | `transitive`, `asymmetric` | Windows 11 was released after Windows 10. |
| `invented` | a invented b | `asymmetric`, `inverse:invented_by` | Tim Berners-Lee invented the World Wide Web. |
| `enabled` | technology a made technology b possible | `causal`, `asymmetric`, `inverse:enabled_by`, `cardinality:many`, `causal` | The transistor enabled the integrated circuit. |
| `depends_on` | a depends, directly or indirectly, on b | `transitive` | checkout_service depends on tax_service. |
| `uses_library` | project a uses library b | `inverse:is_library_used_by`, `cardinality:many` | project_alpha uses library_beta. |
| `invented_by` | a was invented by b | `inverse:invented`, `cardinality:many`, `chain:nationality->inventor_nationality`, `chain:lived_in_era->inventor_era`, `chain:invented->shares_inventor_with`, `chain:lived_in->inventor_lived_in` | The World Wide Web was invented by Tim Berners-Lee. |
| `created` | a created b | `inverse:created_by`, `cardinality:many` | Linus Torvalds created the Linux kernel. |
| `maintains` | person or organisation a maintains software b | `cardinality:many`, `inverse:maintained_by` | The Python Software Foundation maintains CPython. |
| `uses_path_separator` | operating system a separates directory names in file paths with character b | `functional`, `chain:path_form->docs_notes_path` | Every Unix-like operating system uses the forward slash as its path separator. |
| `uses_line_ending` | operating system a ends lines in text files with b | `functional`, `subproperty:writes_line_endings`, `chain:character_count->line_end_length` | Every Unix-like operating system uses a line feed (LF) alone to end lines in text files. |
| `character_count` | line ending a is b characters long | `functional` | CRLF is two characters long. |
| `line_end_length` | each line of a text file on operating system a ends with b characters (uses_line_ending composed with character_count) |  | Each line of a text file on Windows ends with two characters. |
| `based_on` | Linux distribution a is built directly on distribution b | `asymmetric`, `subproperty:derivative_of`, `chain:derivative_of->derivative_of`, `chain:maintained_by->builds_on_work_of`, `inverse:base_of` | Manjaro is based on Arch Linux. |
| `derivative_of` | Linux distribution a is derived, directly or through other distributions, from distribution b | `transitive`, `asymmetric`, `cardinality:many`, `inverse:has_derivative` | elementary OS is derived from Debian. |
| `enabled_by` | technology a was made possible by technology b | `causal`, `inverse:enabled`, `cardinality:many`, `causal` | The integrated circuit was made possible by the transistor. |
| `is_library_used_by` | library a is used by project b | `inverse:uses_library`, `cardinality:many` | library_beta is used by project_alpha. |
| `predecessor_of` | a is the direct predecessor of b | `inverse:successor_of` | Windows 10 is the predecessor of Windows 11. |
| `used_to_write` | language a was used to write software b | `inverse:written_in`, `cardinality:many` | C was used to write Linux. |
| `developed_at` | technology a was developed at institution b | `cardinality:many`, `subproperty:originated_at`, `chain:located_in->developed_in_country` | BASIC was developed at Dartmouth College. |
| `runs_on` | software a runs on platform or hardware b | `cardinality:many` | Android runs on ARM processors. |
| `typing_discipline` | programming language a (or every language of class a) is b-typed (statically or dynamically) | `functional` | F# is statically typed. |
| `docs_notes_path` | on operating system a, the file notes.txt in the folder docs has path b |  | On Linux, the path is docs/notes.txt. |
| `console_made_by` | video game console a is made by company b | `functional`, `subproperty:manufactured_by`, `inverse:makes_console`, `chain:headquartered_city->maker_headquartered_in`, `chain:based_in_country->maker_based_in`, `chain:company_mascot->maker_mascot`, `chain:makes_console->same_maker_as` | The PlayStation 2 is made by Sony. |
| `makes_console` | company a makes video game console b | `cardinality:many`, `inverse:console_made_by` | Sony makes the PlayStation 2. |
| `cofounded_with` | person a co-founded a company with person b | `symmetric`, `cardinality:many` | Bill Gates co-founded Microsoft with Paul Allen. |
| `has_best_selling_console` | company a's best-selling video game console is b | `functional`, `inverse:best_selling_console_of` | Sony's best-selling video game console is the PlayStation 2. |
| `best_selling_console_of` | console a is the best-selling video game console made by company b | `functional`, `inverse:has_best_selling_console`, `subproperty:manufactured_by`, `subproperty:console_made_by` | The PlayStation 2 is the best-selling console made by Sony. |
| `fork_of` | software project a is a fork of project b (it began as a copy of b's source code) | `subproperty:derived_from_source_of` | Gitea is a fork of Gogs. |
| `derived_from_source_of` | software project a is derived from the source code of project b | `inverse:source_basis_of` | LineageOS is derived from the source code of CyanogenMod. |
| `manufactured_by` | product a is made by company b |  | The Nintendo Switch is made by Nintendo. |
| `best_selling_phone_of` | phone a is the best-selling phone made by company b | `functional`, `inverse:has_best_selling_phone`, `subproperty:phone_made_by` | The Nokia 1100 is the best-selling phone made by Nokia. |
| `has_best_selling_phone` | company a's best-selling phone is b | `functional`, `inverse:best_selling_phone_of` | Motorola's best-selling phone is the RAZR V3. |
| `phone_made_by` | phone a is made by company b | `functional`, `inverse:makes_phone`, `chain:headquartered_city->maker_headquartered_in`, `chain:based_in_country->maker_based_in`, `chain:makes_phone->shares_maker_with` | The Nokia 1100 is made by Nokia. |
| `makes_phone` | company a makes phone b | `inverse:phone_made_by`, `cardinality:many` | Nokia makes the Nokia 1100. |
| `shares_maker_with` | phone a is made by the same company as phone b: `phone_made_by` composed with `makes_phone` | `cardinality:many` | The RAZR V3 shares its maker with the StarTAC. |
| `headquartered_city` | company a is headquartered in city b | `functional` | Sega is headquartered in Tokyo. |
| `based_in_country` | company a is based in country b (its home country) | `functional` | Nokia is based in Finland. |
| `maker_headquartered_in` | the maker of product a is headquartered in city b (the product's maker composed with the maker's headquarters) |  | The maker of the PlayStation 2 is headquartered in Tokyo. |
| `maker_based_in` | the maker of product a is based in country b (the product's maker composed with the maker's home country) |  | The maker of the PlayStation 2 is based in Japan. |
| `company_mascot` | company a's best-known mascot is b (the character the dataset stipulates for it) |  | Sega's mascot is Sonic. |
| `maker_mascot` | the maker of product a has b as its mascot (the product's maker composed with the maker's mascot) |  | The maker of the Game Boy has Mario as its mascot. |
| `same_maker_as` | console a is made by the same company as console b | `cardinality:many` | The Game Boy is made by the same company as the Wii. |
| `first_party_games_published_by` | console a's first-party games are published by company b | `chain:company_mascot->publisher_mascot`, `cardinality:many` | The first-party games for the Xbox Series X are published by Microsoft. |
| `publisher_mascot` | the publisher of console a's first-party games has b as its mascot |  | The publisher of the Xbox Series X's first-party games has Master Chief as its mascot. |
| `maker_based_on_continent` | the maker of product a is based on continent b |  | The maker of the Nintendo 64 is based in Asia. |
| `built_in_shell` | operating system a comes with command-line shell b built in |  | Ubuntu comes with a Unix shell built in. |
| `has_filesystem_root` | operating system a organises its file system under root b | `inverse:filesystem_root_of`, `chain:root_child_path->root_file_path` | Ubuntu organises its file system under a single root directory. |
| `root_child_path` | root notation a gives the file notes.txt at the root absolute path b |  | With a single root denoted by /, the absolute path of a file named notes.txt directly under that root is /notes.txt. |
| `root_file_path` | on system a the file notes.txt at the root has absolute path b (has_filesystem_root composed with root_child_path) |  | On Ventra OS the absolute path of notes.txt directly under the root is /notes.txt. |
| `filesystem_root_of` | root a is the top of the file system of operating system b | `inverse:has_filesystem_root` | A single root directory is the top of the file system of Ubuntu. |
| `path_form` | path separator a writes the path to the file notes.txt in the folder docs as b | `functional` | With the forward slash as separator, the path is docs/notes.txt. |
| `writes_line_endings` | programs on operating system a write line ending b when saving plain text |  | Programs on Linux write LF. |
| `compiled_or_interpreted` | language a is usually compiled to machine code or run by an interpreter (b) | `functional` | Python is usually run by an interpreter. |
| `file_extension` | source files of language a end in extension b | `functional` | Python source files end in .py. |
| `language_created_by` | software a's main language was created by b (written_in composed with created_by) |  | The Linux kernel's language was created by Dennis Ritchie. |
| `written_in_language_typed` | software a's main language is typed b (written_in composed with typing_discipline) |  | The Linux kernel's language is statically typed. |
| `written_in_language_run` | software a's main language is run in way b (written_in composed with compiled_or_interpreted) |  | The Linux kernel's language is compiled to machine code. |
| `source_file_extension` | the source files of software a end in extension b (written_in composed with file_extension) |  | The source files of the Linux kernel end in .c. |
| `built_with_language_by` | software a was built with a language made by b (written_in composed with created_by) |  | Git was built with a language made by Dennis Ritchie. |
| `nationality` | person a has nationality b |  | Larry Wall is American. |
| `native_language` | person a's native language is b |  | Larry Wall's native language is English. |
| `creator_nationality` | software a's creator has nationality b (created_by composed with nationality) |  | The creator of Ruby is Japanese. |
| `creator_born_in` | software a's creator was born in town b (created_by composed with born_in_town) |  | The creator of Ruby was born in Osaka. |
| `creator_language` | software a's creator has native language b (created_by composed with native_language) |  | The creator of Ruby is a native Japanese speaker. |
| `shares_creator_with` | software a shares its creator with software b (created_by composed with created) | `cardinality:many` | Ruby shares its creator with mruby. |
| `invented_at` | technology a was invented at institution b (one place per technology) | `functional`, `chain:located_in->invented_in_country` | The World Wide Web was invented at CERN. |
| `invented_in_country` | technology a was invented in country (or larger place) b: the institution of invention composed with the places it lies in. Many-valued (a country and its continent); records state one country per technology as a firm rule | `cardinality:many` | The World Wide Web was invented in Switzerland. |
| `developed_in_country` | technology a was developed in country (or larger place) b: the institution of development composed with the places it lies in. Many-valued; records state one country per technology as a firm rule | `cardinality:many` | BASIC was developed in the United States. |
| `originated_at` | technology a originated at institution b | `inverse:origin_of`, `cardinality:many` | Unix originated at Bell Labs. |
| `origin_of` | institution a is the origin of technology b | `inverse:originated_at`, `cardinality:many` | Bell Labs is the origin of Unix. |
| `maintained_by` | software a is maintained by person or organisation b | `inverse:maintains`, `cardinality:many` | Java is maintained by Oracle. |
| `source_basis_of` | project a is the source-code basis of project b | `inverse:derived_from_source_of`, `cardinality:many` | OpenOffice.org is the source-code basis of LibreOffice. |
| `builds_on_work_of` | distribution a builds on the work of person or organisation b |  | Ubuntu builds on the work of the Debian Project. |
| `gear_twinned_with` | person a is gear-twinned with person b (fictional; insert 0015 makes it symmetric and a subproperty of cofounded_with) | `cardinality:many` | Mira Talvo is gear-twinned with Esko Brandt. |
| `forge_tends` | library a forge-tends project b (fictional; insert 0016 makes it the inverse of uses_library) | `cardinality:many` | The library Briskcore forge-tends the project Halden. |
| `stack_torved_in` | tool a is stack-rooted in library b (fictional; insert 0018 adds stack_torved_in ∘ stack_torved_in ⊑ stack_torved_in and stack_torved_in ⊑ depends_on) | `cardinality:many` | The tool Varnex is stack-rooted in the library Quell. |
| `branch_sworn_to` | console a is branch-sworn to company b (fictional; insert 0019 chains it with based_in_country into manufactured_in) | `cardinality:many` | The Orbis Duo is branch-sworn to Nintendo. |
| `lab_quorned_to` | person a is lab-bound to editor b (fictional; insert 0020 makes it a subproperty of maintains) | `cardinality:many` | Esra Hollin is lab-bound to the editor Quillpad. |
| `quarn_bound_to` | firmware, chip or board a is quarn-bound to chip or board b (fictional; dev insert d106 adds quarn_bound_to ∘ quarn_bound_to ⊑ quarn_bound_to and quarn_bound_to ⊑ runs_on) | `cardinality:many` | The firmware Vrexmorin is quarn-bound to the chip Quandrith. |
| `base_of` | Linux distribution a is the direct base of distribution b | `inverse:based_on`, `cardinality:many` | Arch Linux is the direct base of Manjaro. |
| `has_derivative` | Linux distribution a has distribution b as a derivative (directly or through other distributions) | `inverse:derivative_of`, `cardinality:many` | Debian has elementary OS as a derivative. |
| `manufactured_in` | product a is manufactured in country b | `inverse:manufacture_country_of`, `cardinality:many` | The iPhone is manufactured in China. |
| `manufacture_country_of` | country a is a country of manufacture of product b | `inverse:manufactured_in`, `cardinality:many` | China is a country of manufacture of the iPhone. |
| `kernel_feeds` | distribution a kernel-feeds distribution b (fictional; insert 0017 makes it transitive and a subproperty of has_derivative) | `cardinality:many` | Elementary OS kernel-feeds Halden OS. |

### Mathematics

Rule-heavy and derivable. Its causal cells come from the history of
mathematics (events) and causal rules about mathematical objects.

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `proved` | a proved theorem b | `asymmetric`, `inverse:proved_by` | Andrew Wiles proved Fermat's Last Theorem. |
| `finishes_at_outline` | scoring play a ends at the base whose boundary is polygon b | `functional` | A run ends at home plate in baseball. |
| `proved_by` | theorem a was proved by b | `inverse:proved` | The Poincaré conjecture was proved by Grigori Perelman. |
| `has_angle_sum` | the interior angles of every polygon of class a sum to b | `functional`, `chain:amounts_to_turn->angles_make_turn` | The interior angles of a triangle sum to 180 degrees. |
| `superclass_of` | every b is an a | `inverse:subclass_of` | Every square is a rectangle, so rectangle is a superclass of square. |
| `has_face_shape` | every face of polyhedron a is a b | `chain:subclass_of->has_face_shape`, `cardinality:many`, `chain:has_corner_count->face_corner_count` | Each face of a regular octahedron is an equilateral triangle. |
| `formulated` | a formulated law or principle b | `cardinality:many` | Archimedes formulated the law of buoyancy. |
| `credited_with` | person a is credited with result b | `cardinality:many`, `inverse:credited_to` | Euclid is credited with the proof that there are infinitely many primes. |
| `career_in` | a spent his or her working life in city b |  | Euclid worked in Alexandria. |
| `has_interior_angle` | every interior angle of regular polygon a is b | `inverse:interior_angle_of`, `cardinality:many`, `chain:copies_per_turn->corners_per_turn` | Every interior angle of a square is 90 degrees. |
| `copies_per_turn` | b copies of angle a fill a complete turn |  | Four angles of 90 degrees add up to one complete turn. |
| `corners_per_turn` | b copies of a corner of polygon a fill a complete turn (has_interior_angle composed with copies_per_turn) |  | Four copies of one corner of the Dorr tile fill a complete turn. |
| `has_diagonal_count` | polygon a has b diagonals | `functional`, `subproperty:count_of_corner_joining_lines`, `chain:plus_four_sides->corner_pair_line_count`, `chain:polygon_side_count->sides_from_diagonals` | A square has two diagonals. |
| `polygon_side_count` | a simple polygon with a diagonals has b sides |  | A simple polygon with nine diagonals has six sides, since n sides give n(n−3)/2 diagonals. |
| `sides_from_diagonals` | polygon a has b sides by its diagonal count (has_diagonal_count composed with polygon_side_count) |  | The Hollis frame has six sides. |
| `plus_four_sides` | a number of diagonals a, with a quadrilateral's four sides added, gives b lines | `functional` | Two diagonals and four sides make six lines. |
| `corner_pair_line_count` | quadrilateral a has b straight lines joining pairs of its corners, sides included (has_diagonal_count composed with plus_four_sides) |  | A square has six lines joining pairs of its corners. |
| `about` | theorem or result a is about b | `cardinality:many` | The Pythagorean theorem is about right triangles. |
| `first_proved_by` | theorem a was first proved by b (the first complete, accepted proof; one prover or team; theorems first proved independently by more than one party are not used with this relation) | `functional`, `inverse:first_proved`, `subproperty:proved_by`, `chain:nationality->prover_nationality`, `chain:born_in_town->prover_born_in`, `chain:worked_in->prover_worked_in` | Fermat's Last Theorem was first proved by Andrew Wiles. |
| `first_proved` | a was the first to prove theorem b | `inverse:first_proved_by`, `cardinality:many` | Andrew Wiles was the first to prove Fermat's Last Theorem. |
| `half_turn_view` | a shape of class a looks b after a half turn (rotation by 180 degrees) |  | A regular octagon looks the same after a half turn. |
| `interior_angle_of` | angle a is an interior angle of polygon b | `inverse:has_interior_angle`, `cardinality:many` | An angle of 120 degrees is an interior angle of a regular hexagon. |
| `count_of_corner_joining_lines` | the number of straight lines joining two corners of a that are not next to each other is b |  | Two straight lines join non-adjacent corners of a quadrilateral. |
| `has_vertex_count` | solid a has b corners (vertices) |  | A cube has eight corners. |
| `has_edge_count` | solid a has b edges |  | A cube has twelve edges. |
| `has_end_faces` | solid a has b as its end faces |  | A prism has two identical parallel end faces. |
| `has_apex` | solid a has b as its apex |  | A pyramid has a single apex. |
| `has_corner_count` | shape a has b corners | `functional` | An equilateral triangle has three corners. |
| `face_corner_count` | each face of solid a has b corners (has_face_shape composed with has_corner_count) |  | Each face of a cube has four corners. |
| `amounts_to_turn` | an angle of a amounts to turn b | `functional` | An angle of 360 degrees is a full turn. |
| `angles_make_turn` | the angles of a together make turn b (has_angle_sum composed with amounts_to_turn) |  | The corner angles of a triangle together make a straight line. |
| `most_famous_work_of` | work a is the most famous work of person b | `functional`, `inverse:has_most_famous_work`, `subproperty:written_by` | Liber Abaci is the most famous work of Fibonacci. |
| `has_most_famous_work` | person a's most famous work is b | `functional`, `inverse:most_famous_work_of` | Fibonacci's most famous work is Liber Abaci. |
| `active_in_century` | person a did main work in century b |  | Gauss did his main work in the 19th century. |
| `author_worked_in` | the author of work a did most of his work in city b (written_by composed with career_in) |  | The author of Liber Abaci worked in Pisa. |
| `author_active_in` | the author of work a did main work in century b (written_by composed with active_in_century) |  | The author of Liber Abaci did his main work in the 13th century. |
| `prover_nationality` | the first prover of theorem a has nationality b (first_proved_by composed with nationality) |  | The first prover of the Poincaré conjecture is Russian. |
| `prover_born_in` | the first prover of theorem a was born in town b (first_proved_by composed with born_in_town) |  | The first prover of the Poincaré conjecture was born in Saint Petersburg. |
| `prover_worked_in` | the first prover of theorem a worked in country b (first_proved_by composed with worked_in) | `cardinality:many` | The first prover of the Poincaré conjecture worked in Russia. |
| `written_with_script` | language a is written with script b | `functional` | Greek is written with the Greek alphabet. |
| `reading_direction` | language a is read in direction b | `functional` | Greek is read from left to right. |
| `first_letter` | language a's alphabet begins with letter b | `functional` | Greek's alphabet begins with alpha. |
| `official_language_of` | language a is an official language of country b | `cardinality:many` | Arabic is an official language of Egypt. |
| `read_in_direction` | the text a is read in direction b (written_in composed with reading_direction) |  | Euclid's Elements is read from left to right. |
| `language_first_letter` | the language of text a begins its alphabet with letter b (written_in composed with first_letter) |  | The language of Euclid's Elements begins its alphabet with alpha. |
| `language_official_in` | the language of text a is official in country b (written_in composed with official_language_of) | `cardinality:many` | The language of Euclid's Elements is official in Greece. |
| `lived_in_era` | person a lived in era b |  | Archimedes lived in the 3rd century BC. |
| `inventor_nationality` | the inventor of a has nationality b (invented_by composed with nationality) |  | The inventor of logarithms was Scottish. |
| `inventor_era` | the inventor of a lived in era b (invented_by composed with lived_in_era) |  | The inventor of logarithms lived in the 16th and 17th centuries. |
| `shares_inventor_with` | a shares its inventor with b (invented_by composed with invented) | `cardinality:many` | Logarithms share their inventor with Napier's bones. |
| `inventor_lived_in` | the inventor of a lived in place b (invented_by composed with lived_in) | `cardinality:many` | The inventor of logarithms lived in Edinburgh. |
| `proved_at` | theorem a was proved at institution b (one place per theorem) | `functional`, `chain:located_in->proved_in_country` | The four colour theorem was proved at the University of Illinois. |
| `proved_in_country` | theorem a was proved in country (or larger place) b: the institution composed with the places it lies in. Many-valued; records state one country per theorem as a firm rule | `cardinality:many` | The four colour theorem was proved in the United States. |
| `found_at` | artefact a was found at place b (one place per artefact) | `functional`, `chain:located_in->found_in_country` | The Rhind Papyrus was found at Thebes. |
| `found_in_country` | artefact a was found in country (or larger place) b: the find place composed with the places it lies in. Many-valued; records state one country per artefact as a firm rule | `cardinality:many` | The Rhind Papyrus was found in Egypt. |
| `posed_by` | problem a was posed by person b | `inverse:posed`, `cardinality:many` | Fermat's Last Theorem was posed by Pierre de Fermat. |
| `posed` | person a posed problem b | `inverse:posed_by`, `cardinality:many` | Pierre de Fermat posed Fermat's Last Theorem. |
| `generalization_of` | result a is a generalization of result b | `transitive`, `asymmetric`, `inverse:special_case_of`, `cardinality:many` | The law of cosines is a generalization of the Pythagorean theorem. |
| `special_case_of` | result a is a special case of result b | `inverse:generalization_of`, `cardinality:many` | The Pythagorean theorem is a special case of the law of cosines. |
| `taught` | person a taught person b | `inverse:taught_by`, `cardinality:many` | Plato taught Aristotle. |
| `taught_by` | person a was taught by person b | `inverse:taught`, `cardinality:many` | Aristotle was taught by Plato. |
| `solved` | person a solved problem b | `inverse:solved_by`, `cardinality:many` | Leonhard Euler solved the Basel problem. |
| `solved_by` | problem a was solved by person b | `inverse:solved`, `chain:taught_by->solved_by_student_of`, `cardinality:many` | The Basel problem was solved by Leonhard Euler. |
| `solved_by_student_of` | problem a was solved by a student of person b (solved_by composed with taught_by) | `cardinality:many` | The Basel problem was solved by a student of Johann Bernoulli. |
| `doctoral_advisor_of` | person a was the doctoral advisor of person b | `inverse:doctoral_student_of`, `subproperty:taught`, `cardinality:many` | Carl Friedrich Gauss was the doctoral advisor of Bernhard Riemann. |
| `doctoral_student_of` | person a was a doctoral student of person b | `inverse:doctoral_advisor_of`, `cardinality:many` | Bernhard Riemann was a doctoral student of Carl Friedrich Gauss. |
| `worked_at` | person a worked at institution b | `subproperty:affiliated_with`, `cardinality:many` | Alan Turing worked at Bletchley Park. |
| `affiliated_with` | person a was affiliated with institution b | `inverse:has_affiliate`, `cardinality:many` | Alan Turing was affiliated with Bletchley Park. |
| `has_affiliate` | institution a has person b as an affiliate | `inverse:affiliated_with`, `cardinality:many` | Bletchley Park has Alan Turing as an affiliate. |
| `named_after_teacher_of` | a is named after a teacher of the people it is named after (named_after composed with taught) | `cardinality:many` | The Platonic solids are named after a teacher of Aristotle. |
| `credited_to` | result a is credited to person b | `inverse:credited_with`, `cardinality:many` | The proof that there are infinitely many primes is credited to Euclid. |
| `cites` | paper a cites paper b | `cardinality:many` | Wiles's proof of Fermat's Last Theorem cites Ribet's theorem. |
| `chalk_paired_with` | mathematician a is chalk-paired with mathematician b (fictional; insert 0015 makes it symmetric and a subproperty of collaborated_with) | `cardinality:many` | Ilsa Verdane is chalk-paired with Orin Tavish. |
| `slate_kept_by` | block or manuscript a is slate-kept by person b (fictional; insert 0016 makes it the inverse of credited_with) | `cardinality:many` | The Orrel Tablet is slate-kept by Anya Kessel. |
| `proof_rooted_in` | paper a is proof-rooted in paper b (fictional; insert 0018 adds proof_rooted_in ∘ proof_rooted_in ⊑ proof_rooted_in and proof_rooted_in ⊑ cites) | `cardinality:many` | The paper Varnex is proof-rooted in the paper Quell. |
| `thesis_quorned_to` | person a is thesis-quorned to result b (fictional; insert 0019 chains it with credited_to into collaborated_with) | `cardinality:many` | Halvard Rusk is thesis-quorned to calculus. |
| `desk_vorned_to` | mathematician a is desk-bound to mathematician b (fictional; insert 0020 makes it a subproperty of collaborated_with) | `cardinality:many` | Esra Hollin is desk-bound to Quill Marren. |
| `ink_rooted_in` | paper a is ink-rooted in paper b (fictional; dev insert d106 adds ink_rooted_in ∘ ink_rooted_in ⊑ ink_rooted_in and ink_rooted_in ⊑ cites) | `cardinality:many` | The paper Pelvarund is ink-rooted in the paper Kesmorith. |
| `chalk_bound_to` | person a is chalk-bound to person b (fictional; insert 0017 makes it transitive and a subproperty of taught) | `cardinality:many` | Orrin Vale is chalk-bound to Johann Bernoulli. |

### Grammar

Rule-heavy and derivable: word classes and inflection (TBox rules such as
"English adjectives come before the noun" and their instances), plus the
symmetric word relations. Its causal cells come from the history of the
language (events) and causal rules about how languages and words change.

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `script_used_for` | script a is used to write language b | `inverse:written_in_script`, `cardinality:many` | Kanji are used to write Japanese. |



### Chemistry

School-level chemistry: stable facts only.

| Relation | Reads as | Tags | Example |
| --- | --- | --- | --- |
| `conducts_electricity` | substance or class a conducts electricity b (well or poorly) |  | Copper conducts electricity well. |
| `in_group` | element a is in numbered IUPAC group b of the periodic table | `functional` | Neon is in Group 18. |
| `has_bonding` | the solid element or substance a is held together by bonding of kind b | `cardinality:many` | Solid copper is held together by metallic bonding. |
| `reaction_with_water` | a's reaction with water is b |  | Neon has no reaction with water. |
| `state_at_room_temperature` | a is b (gas, liquid or solid) at room temperature |  | Neon is a gas at room temperature. |
| `has_outer_shell` | a's outermost electron shell is b | `chain:shell_reactivity->reactivity` | The outer shell of neon is completely full. |
| `shell_reactivity` | an outer shell of kind a makes an element b (almost unreactive, very reactive) |  | A completely full outer shell makes an element almost unreactive. |
| `reactivity` | a's reactivity is b (has_outer_shell composed with shell_reactivity) |  | Neon is almost unreactive. |
| `gas_from_water_reaction` | the gas given off when a reacts with water is b | `functional`, `chain:lab_test_result->gas_test_result` | The gas given off by sodium in water is hydrogen. |
| `lab_test_result` | gas a gives test result b in the classroom test for it |  | Hydrogen gives a squeaky pop with a lit splint. |
| `gas_test_result` | the gas from a's reaction with water gives test result b (gas_from_water_reaction composed with lab_test_result) |  | The gas from sodium in water gives a squeaky pop. |
| `neutralised_by` | class a is neutralised by b | `inverse:neutralises`, `cardinality:many` | Acids are neutralised by bases. |
| `turns_litmus` | a turns litmus paper colour b | `functional`, `subproperty:indicator_colour_in`, `chain:litmus_colour_shows->litmus_test_says` | Vinegar turns litmus paper red. |
| `indicator_colour_in` | litmus paper shows colour b in substance a |  | Litmus paper shows red in vinegar. |
| `litmus_colour_shows` | litmus colour a shows that the tested substance is b (acidic or basic) | `functional` | Litmus paper turning red shows that a substance is acidic. |
| `litmus_test_says` | going by the litmus test, substance a is b (turns_litmus composed with litmus_colour_shows) |  | Going by the litmus test, vinegar is acidic. |
| `has_taste` | a's taste is b |  | Vinegar tastes sour. |
| `has_pH` | a's pH is b | `inverse:pH_of`, `chain:ph_class->solution_acidity` | The pH of vinegar is below seven. |
| `ph_class` | pH range a has acid–base classification b |  | At 25 °C an aqueous solution with a pH below 7 is acidic. |
| `solution_acidity` | solution a has acid–base classification b (has_pH composed with ph_class) |  | Marro cleaner is acidic on the standard aqueous scale at 25 °C. |
| `pH_of` | pH range a is the pH of substance b | `inverse:has_pH` | A pH below seven is the pH of vinegar. |
| `symbol_of` | symbol a is the chemical symbol of element b | `inverse:has_symbol`, `functional` | Fe is the symbol of iron. |
| `periodic_table_label` | a is labelled b in the periodic table (a's symbol) |  | Iron is labelled Fe in the periodic table. |
| `abbreviates` | symbol a abbreviates the word b | `functional` | Fe abbreviates ferrum. |
| `symbol_from_word` | a's symbol comes from the word b (has_symbol composed with abbreviates) |  | The symbol of iron comes from ferrum. |
| `symbol_first_letter` | a's symbol begins with letter b (has_symbol composed with first_letter) |  | The symbol of iron begins with F. |
| `honoured_by_element` | person a is honoured by the element named after them, b |  | Marie Curie is honoured by curium. |
| `creator_element` | a's creator is honoured by element b (created_by composed with honoured_by_element) |  | The creator of the periodic table is honoured by mendelevium. |
| `formulated_by` | law a was formulated by person b | `functional`, `chain:nationality->formulator_nationality`, `chain:active_in_century->formulator_active_in`, `chain:career_in->formulator_worked_in`, `chain:nobel_prize_count->formulator_nobel_count` | The law of conservation of mass was formulated by Antoine Lavoisier. |
| `formulator_nationality` | the formulator of law a has nationality b |  | The formulator of the law of conservation of mass was French. |
| `formulator_active_in` | the formulator of law a did main work in century b |  | The formulator of the law of conservation of mass worked in the 18th century. |
| `formulator_worked_in` | the formulator of law a spent his or her working life in city b (formulated_by composed with career_in) |  | The formulator of the law of conservation of mass worked in Paris. |
| `formulator_nobel_count` | the formulator of law a won b Nobel Prizes |  | The formulator of the law of conservation of mass won no Nobel Prize. |
| `nobel_prize_count` | person a won b Nobel Prizes |  | Linus Pauling won two Nobel Prizes. |
| `element_kind` | element a is a metal or a nonmetal (b) | `functional` | Gold is a metal. |
| `atomic_number` | element a has atomic number b | `functional` | Carbon has atomic number 6. |
| `in_period` | element a is in period b of the periodic table | `functional` | Carbon is in period 2. |
| `made_of_symbol` | the element a is made of: has symbol b (made_of composed with has_symbol) |  | Diamond: made of symbol C. |
| `made_of_kind` | the element a is made of: element kind b (made_of composed with element_kind) |  | Diamond is made of an element with the stated value. |
| `made_of_atomic_number` | the element a is made of: atomic number b (made_of composed with atomic_number) |  | Diamond is made of an element with the stated value. |
| `made_of_period` | the element a is made of: in period b (made_of composed with in_period) |  | Diamond is made of an element with the stated value. |
| `refined_from` | product a is refined from raw material b | `asymmetric`, `inverse:refined_into`, `cardinality:many` | Petrol is refined from crude oil. |
| `refined_into` | raw material a is refined into product b | `inverse:refined_from`, `cardinality:many` | Crude oil is refined into petrol. |
| `synthesized` | chemist a synthesized compound b | `inverse:synthesized_by`, `cardinality:many` | Friedrich Wöhler synthesized urea. |
| `synthesized_by` | compound a was synthesized by chemist b | `inverse:synthesized`, `cardinality:many` | Urea was synthesized by Friedrich Wöhler. |
| `named_after_place_in` | a is named after a place inside place b (named_after composed with located_in) | `cardinality:many` | Berkelium is named after a place in California. |
| `made_from` | material a is made from material b | `asymmetric`, `inverse:ingredient_of`, `cardinality:many` | Bronze is made from copper. |
| `ingredient_of` | material a is an ingredient of material b | `inverse:made_from`, `cardinality:many` | Copper is an ingredient of bronze. |
| `catalyses` | catalyst a catalyses process b | `subproperty:takes_part_in`, `cardinality:many` | Iron catalyses the Haber process. |
| `consumed_in` | substance a is used up in process b | `inverse:uses_up`, `cardinality:many` | Hydrogen is used up in the Haber process. |
| `uses_up` | process a uses up substance b | `inverse:consumed_in`, `cardinality:many` | The Haber process uses up hydrogen. |
| `takes_part_in` | substance a takes part in process b | `inverse:involves`, `cardinality:many` | Nitrogen takes part in the Haber process. |
| `involves` | process a involves substance b | `inverse:takes_part_in`, `cardinality:many` | The Haber process involves nitrogen. |
| `dissolves_in` | substance a dissolves in liquid b | `subproperty:mixes_with`, `cardinality:many` | Sugar dissolves in water. |
| `reacts_with` | substance a reacts with substance b | `symmetric`, `cardinality:many` | Sodium reacts with chlorine. |
| `mixes_with` | substance a mixes with substance b | `symmetric`, `cardinality:many` | Water mixes with ethanol. |
| `contains_element` | substance a contains element b | `inverse:element_in`, `cardinality:many` | Water contains hydrogen. |
| `element_in` | element a is in substance b | `inverse:contains_element`, `cardinality:many` | Hydrogen is in water. |
| `extracted_from` | metal a is extracted from ore b | `chain:named_after->ore_named_after`, `cardinality:many` | Aluminium is extracted from bauxite. |
| `ore_named_after` | the ore of metal a is named after b (extracted_from composed with named_after) | `cardinality:many` | The ore of aluminium is named after Les Baux. |
| `vat_paired_with` | substance a is vat-paired with substance b (fictional; insert 0015 makes it symmetric and a subproperty of reacts_with) | `cardinality:many` | The powder Zorane is vat-paired with the liquid Quilt. |
| `lab_quarned_by` | element a is lab-held by substance b (fictional; insert 0016 makes it the inverse of contains_element) | `cardinality:many` | The element Brindium is lab-held by the liquid Corrin. |
| `blend_rooted_in` | blend a is blend-rooted in blend b (fictional; insert 0018 adds blend_rooted_in ∘ blend_rooted_in ⊑ blend_rooted_in and blend_rooted_in ⊑ contains) | `cardinality:many` | The blend Varn is blend-rooted in the blend Quill. |
| `bench_sworn_to` | element a is bench-sworn to person b (fictional; insert 0019 chains it with born_in into discovered_in_country) | `cardinality:many` | Ostrium is bench-sworn to Albert Einstein. |
| `shelf_torved_to` | sample a is shelf-bound to element b (fictional; insert 0020 makes it a subproperty of contains_element) | `cardinality:many` | The sample Quillite is shelf-bound to the element Esrium. |
| `kiln_rooted_in` | blend a is kiln-rooted in blend b (fictional; dev insert d106 adds kiln_rooted_in ∘ kiln_rooted_in ⊑ kiln_rooted_in and kiln_rooted_in ⊑ contains) | `cardinality:many` | The blend Zelmarund is kiln-rooted in the blend Brisquane. |
| `neutralises` | substance a neutralises b | `inverse:neutralised_by`, `cardinality:many` | Bases neutralise acids. |
| `more_reactive_than` | metal a is more reactive than metal b (higher in the reactivity series) | `transitive`, `asymmetric`, `inverse:less_reactive_than`, `cardinality:many` | Potassium is more reactive than sodium. |
| `less_reactive_than` | metal a is less reactive than metal b | `inverse:more_reactive_than`, `cardinality:many` | Copper is less reactive than iron. |
| `vat_bonded_to` | substance a is vat-bonded to substance b (fictional; insert 0017 makes it transitive and a subproperty of neutralised_by) | `cardinality:many` | Orvine is vat-bonded to sodium hydroxide. |
| `discovery_country_of` | country a is the country where b was discovered | `inverse:discovered_in_country`, `cardinality:many` | The United Kingdom is the country of discovery of the electron. |
