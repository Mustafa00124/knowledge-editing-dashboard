"""Plain-English sentences for the catalogued rules (RELATIONS.md, CONCEPTS.md) that the reasoning chains use.

A derived question's chain lists every step of its derivation: the stored facts, the edit, and the rule that links
them, tagged "(catalogue)". The rules a question uses are the ones HermiT's justification lists
(owl/justifications.json, items of role rbox, concept or definition); RULES maps each such axiom, as written there,
to one sentence. Written by hand (2026-12-16) when the chains were found to leave the rules out.

    staging/add_rule_steps.py     adds the steps to the chains
    justify.py                    flags a chain that lacks a step for a rule or stored fact the reasoner used
"""

RULES = {
    # ---- relation properties (RELATIONS.md) ----
    'commercial_lending: CommercialBank ⊑ offers_loans_to some NonbankCustomer':
        'Every commercial bank lends to customers who are not banks.',
    'temperature_rules: has_surface_temperature(?s, hotter_than_the_sun) -> hotter_than(?s, sun); '
    'has_surface_temperature(?s, cooler_than_the_sun) -> cooler_than(?s, sun)':
        "A star whose surface is hotter than the Sun's is hotter than the Sun; one whose surface is cooler is cooler than the Sun.",
    'Sym(attracts)': 'If one body attracts another by gravity, the second attracts the first.',
    'Sym(borders)': 'If one place borders another, the second borders the first.',
    'Sym(collaborated_with)': 'If one artist worked jointly with another, the second worked jointly with the first.',
    'Sym(competes_with)': 'If one company competes with another, the second competes with the first.',
    'Sym(mixes_with)': 'If one substance mixes with another, the second mixes with the first.',
    'Sym(mutualist_of)': 'If one species lives in mutualism with another, the second lives in mutualism with the first.',
    'Sym(reacts_with)': 'If one substance reacts with another, the second reacts with the first.',
    'Sym(spouse_of)': 'If one person is married to another, the second is married to the first.',
    'Trans(drains_into)': 'If a river drains into a second body of water and that drains into a third, the river drains into the third.',
    'Trans(located_in)': 'If a place is in a second place and that is in a third, the first place is in the third.',
    'acquired ≡ inv(acquired_by)': 'A company acquired another exactly when the second was acquired by the first.',
    'acted_in ≡ inv(has_cast_member)': 'A person acted in a film exactly when the film has that person in its cast.',
    'adapted_from ≡ inv(adapted_into)': 'A work is adapted from another exactly when the second was adapted into the first.',
    'affiliated_with ≡ inv(has_affiliate)': 'A person is affiliated with an institution exactly when the institution has that person as an affiliate.',
    'assassinated ≡ inv(assassinated_by)': 'One person assassinated another exactly when the second was assassinated by the first.',
    'assassinated_in o located_in ⊑ assassinated_in_country':
        'Someone assassinated in a city was assassinated in the country that city is in.',
    'author_of ≡ inv(written_by)': 'A person is the author of a work exactly when the work was written by that person.',
    'based_in o located_in ⊑ based_in': 'Anyone or anything based in a place is based in every larger place that place is in.',
    'best_selling_console_of ≡ inv(has_best_selling_console)':
        "A console is a company's best-selling console exactly when the company's best-selling console is that console.",
    'best_selling_console_of ⊑ console_made_by': "A company's best-selling console is made by that company.",
    'best_selling_phone_of ≡ inv(has_best_selling_phone)':
        "A phone is a company's best-selling phone exactly when the company's best-selling phone is that phone.",
    'best_selling_phone_of ⊑ phone_made_by': "A company's best-selling phone is made by that company.",
    'birthplace_of ≡ inv(born_in)': 'A place is the birthplace of a person exactly when the person was born there.',
    'born_in o located_in ⊑ born_in': 'Someone born in a place was born in every larger place that place is in.',
    'born_in_town ⊑ born_in': 'Someone born in a town or city was born in that place.',
    'breathes_with o takes_oxygen_from ⊑ gets_oxygen_from':
        'An animal gets its oxygen from whatever its breathing organ takes oxygen from.',
    'breathes_with ⊑ has_part': 'An animal has the organ it breathes with.',
    'brightest_star_in o contains ⊑ shares_constellation_with':
        'The brightest star of a constellation is in the same constellation as every other star in it.',
    'brightest_star_in o in_zodiac ⊑ in_zodiac_constellation':
        'The brightest star of a zodiac constellation is in a constellation of the zodiac.',
    'brightest_star_in o represents ⊑ in_constellation_representing':
        'The brightest star of a constellation is in the constellation that represents that figure.',
    'brightest_star_in ≡ inv(has_brightest_star)':
        "A star is the brightest star in a constellation exactly when the constellation's brightest star is that star.",
    'brightest_star_in ⊑ located_in': 'The brightest star of a constellation is in that constellation.',
    'built_in o located_in ⊑ built_in': 'Something built in a place was built in every larger place that place is in.',
    'burial_place_of ≡ inv(buried_in)': 'A place is the burial place of a person exactly when the person is buried there.',
    'buried_in o located_in ⊑ buried_in': 'Someone buried in a place is buried in every larger place that place is in.',
    'buried_in o near_city ⊑ buried_near': 'Someone buried in a place is buried near the modern city that place lies near.',
    'capital_of o drives_on ⊑ drives_on': "Traffic in a country's capital drives on the same side of the road as in the country.",
    'capital_of o has_currency ⊑ has_currency': "A country's capital uses the country's currency.",
    'capital_of o located_in ⊑ located_in': "A country's capital is in every place the country is in.",
    'capital_of ≡ inv(has_capital)': "A city is the capital of a country exactly when the country's capital is that city.",
    'causes_disease ≡ inv(disease_caused_by)': 'A pathogen causes a disease exactly when the disease is caused by that pathogen.',
    'ceo_of ≡ inv(has_ceo)': "A person is the CEO of a company exactly when the company's CEO is that person.",
    'character_in ≡ inv(has_character)': 'Someone is a character in a work exactly when the work has that character.',
    'completely_surrounds ≡ inv(enclave_within)':
        'A state completely surrounds a territory exactly when the territory is an enclave within that state.',
    'console_made_by o based_in_country ⊑ maker_based_in':
        "If a company makes a console and is based in a country, the console's maker is based in that country.",
    'console_made_by o company_mascot ⊑ maker_mascot':
        "If a company makes a console, the console's maker has that company's mascot.",
    'console_made_by o headquartered_city ⊑ maker_headquartered_in':
        "If a company makes a console and is headquartered in a city, the console's maker is headquartered in that city.",
    'console_made_by o makes_console ⊑ same_maker_as':
        'A console is made by the same company as every other console that company makes.',
    'console_made_by ≡ inv(makes_console)': 'A console is made by a company exactly when the company makes that console.',
    'console_made_by ⊑ manufactured_by': 'A console made by a company is a product made by that company.',
    'consumed_in ≡ inv(uses_up)': 'A substance is used up in a process exactly when the process uses up that substance.',
    'contains ≡ inv(located_in)': 'A place contains another exactly when the second is located in the first.',
    'contains_element ≡ inv(element_in)': 'A substance contains an element exactly when the element is in that substance.',
    'cooler_than ≡ inv(hotter_than)': 'One surface is cooler than another exactly when the second is hotter than the first.',
    'countered_by ≡ inv(used_against)': 'A condition is countered by a drug exactly when the drug is used against that condition.',
    'created ≡ inv(created_by)': 'A person created something exactly when it was created by that person.',
    'created_by o born_in_town ⊑ creator_born_in':
        "If a person created a piece of software and was born in a town, the software's creator was born in that town.",
    'created_by o created ⊑ shares_creator_with':
        'Two pieces of software created by the same person share their creator.',
    'created_by o honoured_by_element ⊑ creator_element':
        'If a person created something and an element is named after that person, its creator is honoured by that element.',
    'created_by o nationality ⊑ creator_nationality':
        "If a person created a piece of software, the software's creator has that person's nationality.",
    'created_by o native_language ⊑ creator_language':
        "If a person created a piece of software, the software's creator has that person's native language.",
    'created_by ⊑ credited_to': 'A result created by a person is credited to that person.',
    'credited_to ≡ inv(credited_with)': 'A result is credited to a person exactly when the person is credited with that result.',
    'crew_of ≡ inv(worked_on)': "A person is part of a film's crew exactly when the person worked on that film.",
    'decays_from ≡ inv(decays_into)': 'A particle is what a second decays directly into exactly when the second decays directly into the first.',
    'derived_from_source_of ≡ inv(source_basis_of)':
        "A project is derived from another's source code exactly when the second is the source-code basis of the first.",
    'developed_at o located_in ⊑ developed_in_country':
        'A technology developed at an institution was developed in the country that institution is in.',
    'died_in o located_in ⊑ died_in': 'Someone who died in a place died in every larger place that place is in.',
    'discovered ≡ inv(discovered_by)': 'A person discovered something exactly when it was discovered by that person.',
    'discovered_at o located_in ⊑ discovered_in_country':
        'Something discovered at a laboratory or site was discovered in the country that place is in.',
    'discovered_by o born_in ⊑ discoverer_born_in':
        'If a person discovered something and was born in a place, its discoverer was born in that place.',
    'discovered_by o discovered ⊑ shares_discoverer_with':
        'Two things discovered by the same person share their discoverer.',
    'discovered_by o worked_in ⊑ discovered_in_country':
        'Something was discovered in the country where its discoverer worked.',
    'discovered_by o worked_in_city ⊑ discovered_in_city':
        'Something was discovered in the city where its discoverer worked.',
    'doctoral_advisor_of ≡ inv(doctoral_student_of)':
        "One person was another's doctoral advisor exactly when the second was a doctoral student of the first.",
    'dynasty_founded_by ⊑ related_to': 'A ruler is related to the founder of their dynasty.',
    'educated_in o located_in ⊑ educated_in': 'Someone who studied in a place studied in every larger place that place is in.',
    'educated_in ⊑ lived_in': 'Someone who studied in a place lived there.',
    'employs ≡ inv(works_for)': 'An organisation employs a person exactly when the person works for that organisation.',
    'enabled ≡ inv(enabled_by)': 'One technology made another possible exactly when the second was made possible by the first.',
    'encoded_by ≡ inv(encodes)': 'A protein is encoded by a gene exactly when the gene encodes that protein.',
    'encodes o found_in_cells ⊑ product_found_in':
        'The protein a gene encodes is found wherever that protein is found.',
    'encodes o lack_causes ⊑ loss_causes':
        'Losing the protein a gene encodes causes the disease that a lack of that protein causes.',
    'eponym_of ≡ inv(named_after)': 'A person is the eponym of a thing exactly when the thing is named after that person.',
    'executed_in ⊑ died_in': 'Someone executed in a place died there.',
    'exiled_to o located_in ⊑ exiled_to': 'Someone exiled to a place was exiled to every larger place that place is in.',
    'exiled_to ⊑ lived_in': 'Someone exiled to a place lived there.',
    'exists_as ⊑ can_be_held_as': 'Money that exists in a form can be held in that form.',
    'feeds_on ≡ inv(food_of)': 'An animal feeds on something exactly when that thing is food for the animal.',
    'filesystem_root_of ≡ inv(has_filesystem_root)':
        "A root is the top of an operating system's file system exactly when the system organises its files under that root.",
    'first_party_games_published_by o company_mascot ⊑ publisher_mascot':
        "If a company publishes a console's first-party games, the publisher of those games has that company's mascot.",
    'first_proved_by o born_in_town ⊑ prover_born_in':
        "If a person first proved a theorem and was born in a town, the theorem's first prover was born in that town.",
    'first_proved_by o nationality ⊑ prover_nationality':
        "If a person first proved a theorem, the theorem's first prover has that person's nationality.",
    'first_proved_by o worked_in ⊑ prover_worked_in':
        "If a person first proved a theorem and worked in a country, the theorem's first prover worked in that country.",
    'first_proved_by ⊑ proved_by': 'A theorem first proved by someone was proved by them.',
    'flows_through ≡ inv(on_river)': 'A river flows through a city exactly when the city lies on that river.',
    'formulated_by o active_in_century ⊑ formulator_active_in':
        "If a person formulated a law and did their main work in a century, the law's formulator did main work in that century.",
    'formulated_by o career_in ⊑ formulator_worked_in':
        "If a person formulated a law and spent their working life in a city, the law's formulator worked in that city.",
    'formulated_by o nationality ⊑ formulator_nationality':
        "If a person formulated a law, the law's formulator has that person's nationality.",
    'formulated_by o nobel_prize_count ⊑ formulator_nobel_count':
        "If a person formulated a law, the law's formulator won as many Nobel Prizes as that person did.",
    'found_at o located_in ⊑ found_in_country': 'An artefact found at a place was found in the country that place is in.',
    'founded ≡ inv(founded_by)': 'A person founded an organisation exactly when it was founded by that person.',
    'gas_from_water_reaction o lab_test_result ⊑ gas_test_result':
        "If a substance gives off a gas with water, that gas gives the substance's water-reaction test result.",
    'generalization_of ≡ inv(special_case_of)':
        'One result is a generalization of another exactly when the second is a special case of the first.',
    'gravitationally_bound_to ≡ inv(holds_by_gravity)':
        'A body is held by gravity to another exactly when the second holds the first by gravity.',
    'happened_after ≡ inv(happened_before)': 'One event happened after another exactly when the second happened before the first.',
    'has_angle_sum o amounts_to_turn ⊑ angles_make_turn':
        'The interior angles of a polygon together make the turn that their sum amounts to.',
    'has_diagonal_count ⊑ count_of_corner_joining_lines':
        "A polygon's number of diagonals is the number of straight lines joining two corners that are not next to each other.",
    'has_face_shape o has_corner_count ⊑ face_corner_count':
        "Each face of a solid has as many corners as the shape of its faces has.",
    'has_father ⊑ child_of': "A person is a child of their father.",
    'has_interior_angle ≡ inv(interior_angle_of)':
        'A regular polygon has an interior angle exactly when that angle is an interior angle of the polygon.',
    'has_largest_amphitheatre ≡ inv(largest_amphitheatre_of)':
        "A place's largest amphitheatre is the one that is the largest amphitheatre in that place.",
    'has_largest_asset_manager ≡ inv(largest_asset_manager_in)':
        "A city's largest asset manager is the one that is the largest asset manager headquartered there.",
    'has_largest_bank ≡ inv(largest_bank_in)':
        "A city's largest bank is the one that is the largest bank headquartered there.",
    'has_largest_church ≡ inv(largest_church_of)': "A place's largest church is the one that is the largest church in that place.",
    'has_metre ≡ inv(metre_of)': 'A poem is written in a metre exactly when that metre is the metre of the poem.',
    'has_moon ≡ inv(moon_of)': 'A body has a moon exactly when that moon is a moon of the body.',
    'has_most_famous_painting_in_city ≡ inv(most_famous_painting_in_city)':
        "A city's most famous painting is the one that is the most famous painting in that city.",
    'has_most_famous_work ≡ inv(most_famous_work_of)':
        "A person's most famous work is the work that is the most famous work of that person.",
    'has_outer_shell o shell_reactivity ⊑ reactivity':
        'An element is as reactive as its kind of outer electron shell makes it.',
    'has_pH ≡ inv(pH_of)': "A substance has a pH exactly when that pH is the pH of the substance.",
    'has_paternal_grandfather ≡ inv(paternal_grandfather_of)':
        "A person's paternal grandfather is the man who is that person's father's father.",
    'has_size o fits_inside_of ⊑ fits_inside': 'A star fits inside whatever a star of its size fits inside.',
    'has_species ≡ inv(in_genus)': 'A genus includes a species exactly when the species belongs to that genus.',
    'has_summer_solstice_in ⊑ has_longest_day_in': 'A place has its longest day in the month of its summer solstice.',
    'has_surface_colour ⊑ appears_colour': 'A star appears in the colour of its surface.',
    'has_symbol o abbreviates ⊑ symbol_from_word':
        "If an element's symbol abbreviates a word, the element's symbol comes from that word.",
    'has_symbol o first_letter ⊑ symbol_first_letter':
        'If an element has a symbol, its symbol begins with the first letter of that symbol.',
    'has_symbol ≡ inv(symbol_of)': "An element has a symbol exactly when that symbol is the element's symbol.",
    'has_symbol ⊑ periodic_table_label': 'An element is labelled with its symbol in the periodic table.',
    'headquartered_in ⊑ based_in': 'An organisation is based where it is headquartered.',
    'honoured_by ≡ inv(honours)': 'A person is honoured by a thing exactly when that thing honours the person.',
    'host_of ≡ inv(parasite_of)': 'An animal is a host of a parasite exactly when the parasite is a parasite of that animal.',
    'housed_in o located_in ⊑ on_display_in':
        'An artwork displayed at a museum is on display in every place the museum is in.',
    'illustrated ≡ inv(illustrated_by)': 'A person illustrated a work exactly when the work was illustrated by that person.',
    'in_family o family_includes ⊑ same_family_as': 'A species is in the same family as every other species of its family.',
    'in_family o in_suborder ⊑ in_suborder': 'A taxon belongs to the suborder its family belongs to.',
    'in_genus o has_species ⊑ same_genus_as': 'A species is in the same genus as every other species of its genus.',
    'in_genus o in_family ⊑ in_family': 'A species belongs to the family its genus belongs to.',
    'in_order_founded_by o born_in_town ⊑ order_founder_born_in':
        "If a person founded a member's religious order and was born in a town, the founder of the member's order was born in that town.",
    'index_constituent_of o home_exchange ⊑ listed_on':
        "A constituent of a stock index is listed on the index's home exchange.",
    'ingredient_of ≡ inv(made_from)': 'A material is an ingredient of another exactly when the second is made from the first.',
    'inspired ≡ inv(inspired_by)': 'One work inspired another exactly when the second was inspired by the first.',
    'invented_at o located_in ⊑ invented_in_country':
        'A technology invented at an institution was invented in the country that institution is in.',
    'invented_by o invented ⊑ shares_inventor_with': 'Two things invented by the same person share their inventor.',
    'invented_by o lived_in ⊑ inventor_lived_in':
        'If a person invented something and lived in a place, its inventor lived in that place.',
    'invented_by o lived_in_era ⊑ inventor_era':
        'If a person invented something and lived in an era, its inventor lived in that era.',
    'invented_by o nationality ⊑ inventor_nationality':
        "If a person invented something, its inventor has that person's nationality.",
    'involves ≡ inv(takes_part_in)': 'A process involves a substance exactly when the substance takes part in that process.',
    'is_library_used_by ≡ inv(uses_library)': 'A library is used by a project exactly when the project uses that library.',
    'issued_under o written_by ⊑ issuing_rules_written_by':
        'Whatever controls the issuing of a currency was written by whoever wrote the rules it is issued under.',
    'largest_amphitheatre_of ⊑ located_in': 'The largest amphitheatre in a place is in that place.',
    'largest_asset_manager_in ⊑ based_in': 'The largest asset manager headquartered in a city is based in that city.',
    'largest_bank_in ⊑ based_in': 'The largest bank headquartered in a city is based in that city.',
    'largest_church_of ⊑ located_in': 'The largest church in a place is in that place.',
    'less_massive_than ≡ inv(more_massive_than)':
        'One body has a smaller mass than another exactly when the second has a greater mass than the first.',
    'liege_lord_of ≡ inv(vassal_of)': "A lord is someone's liege lord exactly when that person is the lord's vassal.",
    'listed_on o located_in ⊑ listed_in': "A company listed on a stock exchange is listed in the place the exchange is in.",
    'listed_on o trades_in ⊑ shares_traded_in':
        "A company's shares trade in the currency of the exchange they are listed on.",
    'lives_in o located_in ⊑ lives_in': 'An organism that lives in a place lives in every larger place that place is in.',
    'made_of o atomic_number ⊑ made_of_atomic_number':
        "If a substance is made of an element, it is made of an element with that element's atomic number.",
    'made_of o element_kind ⊑ made_of_kind': 'A substance made of an element is made of an element of that kind (metal or nonmetal).',
    'made_of o has_symbol ⊑ made_of_symbol':
        "If a substance is made of an element, it is made of an element with that element's symbol.",
    'made_of o in_period ⊑ made_of_period':
        "A substance made of an element is made of an element in that element's period of the periodic table.",
    'made_of ⊑ contains_material': 'A thing made of a material contains that material.',
    'maintained_by ≡ inv(maintains)': 'Software is maintained by someone exactly when that person or body maintains it.',
    'most_famous_painting_in_city ⊑ on_display_in': 'The most famous painting in a city is on display in that city.',
    'most_famous_work_of ⊑ written_by': "A writer's most famous work was written by that writer.",
    'native_to ⊑ lives_in': 'A species lives in the region it is native to.',
    'new_units_created_by o requires ⊑ creation_requires':
        'Creating new units of a currency requires whatever its method of creating them requires.',
    'older_sibling_of ≡ inv(younger_sibling_of)':
        'One person is an older sibling of another exactly when the second is a younger sibling of the first.',
    'on_display_in o has_river ⊑ on_display_by_river': 'An artwork on display in a city is on display by the river that flows through it.',
    'on_display_in o located_in ⊑ on_display_in':
        'An artwork on display in a place is on display in every larger place that place is in.',
    'on_river o drains_into ⊑ in_drainage_basin_of':
        'A place on a river lies in the drainage basin of every body of water the river drains into.',
    'on_river ⊑ in_drainage_basin_of': 'A place on a river lies in that river\'s drainage basin.',
    'orbited_by ≡ inv(orbits)': 'A body is orbited by another exactly when the second orbits the first.',
    'orbits o has_largest_moon ⊑ orbits_planet_whose_largest_moon_is':
        "If a moon orbits a planet, it orbits a planet whose largest moon is that planet's largest moon.",
    'orbits o has_surface_kind ⊑ orbits_planet_with_surface':
        'If a moon orbits a planet, it orbits a planet with the kind of surface that planet has.',
    'orbits o lies_in_region ⊑ orbits_planet_in_region':
        'A moon orbits a planet in the region of the Solar System where that planet lies.',
    'orbits ⊑ gravitationally_bound_to': 'A body that orbits another is held to it by gravity.',
    'origin_of ≡ inv(originated_at)': 'An institution is the origin of a technology exactly when the technology originated there.',
    'owned_by ⊑ answers_to': 'An organisation must answer to whoever owns it.',
    'parent_company_of ≡ inv(subsidiary_of)':
        'One company is a parent company of another exactly when the second is a subsidiary of the first.',
    'phone_made_by o based_in_country ⊑ maker_based_in':
        "If a company makes a phone and is based in a country, the phone's maker is based in that country.",
    'phone_made_by o headquartered_city ⊑ maker_headquartered_in':
        "If a company makes a phone and is headquartered in a city, the phone's maker is headquartered in that city.",
    'posed ≡ inv(posed_by)': 'A person posed a problem exactly when the problem was posed by that person.',
    'preceded ≡ inv(succeeded)': 'One person preceded another in an office exactly when the second succeeded the first.',
    'preceded_as_pope ≡ inv(succeeded_as_pope)':
        'One pope immediately preceded another exactly when the second immediately succeeded the first.',
    'predecessor_of ≡ inv(successor_of)': 'One thing is the direct predecessor of another exactly when the second is its direct successor.',
    'prey_of ≡ inv(preys_on)': 'An animal is prey of another exactly when the second preys on the first.',
    'primary_listing ⊑ listed_on': "A company is listed on the stock exchange of its primary listing.",
    'prize_awarded_by ⊑ laureate_selected_by': "A Nobel laureate was selected by the body that awarded their prize.",
    'produced_by_organ ≡ inv(produces_hormone)': 'A hormone is produced by an organ exactly when the organ produces that hormone.',
    'produces_sound_by o requires ⊑ needs':
        'An instrument needs whatever its way of producing sound requires.',
    'product_found_in o part_of ⊑ product_found_in':
        "A gene's protein is found in every larger body part or system that the place it is found in is part of.",
    'proved_at o located_in ⊑ proved_in_country': 'A theorem proved at an institution was proved in the country that institution is in.',
    'rainier_season_in ⊑ has_wet_season_in': 'A place has its wet season in the season when it gets more rain.',
    'received_prize_in o located_in ⊑ received_prize_in_country':
        'Someone who received a prize in a city received it in the country that city is in.',
    'refined_from ≡ inv(refined_into)': 'A product is refined from a raw material exactly when the raw material is refined into it.',
    'ruled_from ⊑ lived_in': 'A ruler lived in the seat they ruled from.',
    'sank_in ≡ inv(sinking_site_of)': 'A ship sank in a place exactly when that place is where the ship sank.',
    'set_in o has_river ⊑ set_by_river': 'A work set in a city is set by the river that flows through it.',
    'set_in o located_in ⊑ set_in': 'A work set in a place is set in every larger place that place is in.',
    'set_in o main_language ⊑ setting_language': 'A work set in a city is set where that city\'s main language is spoken.',
    'signed o signed_in ⊑ signed_pact_in': 'A state that signed a pact signed a pact concluded in the city where it was signed.',
    'signed_in o located_in ⊑ signed_in': 'A document signed in a place was signed in every larger place that place is in.',
    'solved ≡ inv(solved_by)': 'A person solved a problem exactly when the problem was solved by that person.',
    'spouse_of o has_father ⊑ has_father_in_law': "A person's father-in-law is the father of their spouse.",
    'spouse_of o has_mother ⊑ has_mother_in_law': "A person's mother-in-law is the mother of their spouse.",
    'spouse_of o sibling_of ⊑ sibling_in_law_of': "A person's siblings-in-law include the siblings of their spouse.",
    'stands_in o in_time_zone ⊑ in_time_zone': 'A building or landmark observes the time zone of the city it stands in.',
    'stands_in o located_in ⊑ located_in': 'A building or landmark is in every place that the city it stands in is in.',
    'stands_in ⊑ located_in': 'A building or landmark is located in the city it stands in.',
    'stayed_in ⊑ visited': 'Someone who stayed in a place visited it.',
    'student_of ≡ inv(teacher_of)': 'One person was a student of another exactly when the second taught the first.',
    'taught ≡ inv(taught_by)': 'One person taught another exactly when the second was taught by the first.',
    'transmitted_by o in_class ⊑ transmitted_by_class':
        'A disease is transmitted by an animal of the class its vector belongs to.',
    'treated_by ≡ inv(treats)': 'A condition is treated by a drug exactly when the drug treats that condition.',
    'turns_litmus ⊑ indicator_colour_in': 'Litmus paper shows, in a substance, the colour the substance turns it.',
    'uses_line_ending ⊑ writes_line_endings':
        'Programs on an operating system write the line ending the system uses when saving plain text.',
    'uses_path_separator o path_form ⊑ docs_notes_path':
        "On an operating system, the path to notes.txt in the folder docs is written with that system's path separator.",
    'written_by o active_in_century ⊑ author_active_in':
        "If a person wrote a work and did their main work in a century, the work's author did main work in that century.",
    'written_by o author_of ⊑ shares_author_with': 'Two works written by the same person share their author.',
    'written_by o born_in_century ⊑ author_born_in_century':
        "If a person wrote a work and was born in a century, the work's author was born in that century.",
    'written_by o born_in_town ⊑ author_born_in':
        "If a person wrote a work and was born in a town, the work's author was born in that town.",
    'written_by o career_in ⊑ author_worked_in':
        "If a person wrote a work and spent their working life in a city, the work's author worked in that city.",
    'written_by o created_character ⊑ author_created':
        "If a person wrote a work and created a character, the work's author created that character.",
    'written_in o compiled_or_interpreted ⊑ written_in_language_run':
        'If software is written in a language, its main language is run the way that language is run (compiled or interpreted).',
    'written_in o created_by ⊑ language_created_by':
        "If software is written in a language, its main language was created by that language's creator.",
    'written_in o file_extension ⊑ source_file_extension':
        "Software's source files end in the file extension of the language it is written in.",
    'written_in o first_letter ⊑ language_first_letter':
        "If a text is written in a language, the language of the text begins its alphabet with that language's first letter.",
    'written_in o official_language_of ⊑ language_official_in':
        'The language of a text is official in every country where that language is official.',
    'written_in o reading_direction ⊑ read_in_direction': 'A text is read in the direction its language is read in.',
    'written_in o typing_discipline ⊑ written_in_language_typed':
        'If software is written in a language, its main language is typed the way that language is typed (statically or dynamically).',
    'written_in o written_with_script ⊑ written_in_script': 'A text is written in the script its language is written with.',
}

# ---- class rules (CONCEPTS.md) ----
RULES.update({
    'AcellularPathogenDisease ⊑ caused_by value a_pathogen_that_reproduces_only_inside_host_cells':
        'Every disease with a non-cellular pathogen is caused by a pathogen that reproduces only inside host cells.',
    'Acid ⊑ ProtonDonor': 'Every acid is a proton donor.',
    'Acid ⊑ has_pH only {below_seven}': 'Every acid has a pH below seven.',
    'Acid ⊑ has_taste value sour': 'Every acid tastes sour.',
    'Acid ⊑ turns_litmus value red': 'Every acid turns litmus paper red.',
    'AlkaliMetal ⊑ Metal': 'Every alkali metal is a metal.',
    'AlkaliMetal ⊑ has_outer_shell only {holding_a_single_electron}': 'Every alkali metal has an outer electron shell holding a single electron.',
    'AlkaliMetal ⊑ reaction_with_water value a_violent_reaction_giving_off_hydrogen':
        'Every alkali metal reacts violently with water, giving off hydrogen.',
    'AlkaliMetal ⊑ state_at_room_temperature value solid': 'Every alkali metal is a solid at room temperature.',
    'AlliedPower ⊑ VictoriousWWIIPower': 'Every Allied power was on the winning side of the Second World War.',
    'AlliedPower ⊑ allied_with only AlliedPower': 'The Allied powers were allied only with other Allied powers.',
    'AlliedPower ⊑ at_war_with value germany': 'Every Allied power was at war with Germany.',
    'AlliedPower ⊑ signed value declaration_by_united_nations': 'Every Allied power signed the Declaration by United Nations.',
    'AmericanMadeConsole ⊑ first_released_in value north_america': 'Every American-made console was first released in North America.',
    'Antibiotic ⊑ attacks value bacteria': 'Antibiotics attack bacteria.',
    'AntiviralDrug ⊑ attacks value viruses': 'Antiviral drugs attack viruses.',
    'ApolloCommandModulePilot ⊑ LunarOrbitCrew': 'Every Apollo command module pilot was lunar orbit crew.',
    'ApolloCommandModulePilot ⊑ stayed_in value lunar_orbit': 'Every Apollo command module pilot stayed in lunar orbit during the landing.',
    'ApolloCommandModulePilot ⊑ walked_on only not ({the_moon})': 'No Apollo command module pilot walked on the Moon.',
    'ApolloMoonwalker ⊑ LunarLandingCrew': 'Every Apollo moonwalker was lunar landing crew.',
    'ApolloMoonwalker ⊑ walked_on only ({the_moon} or {earth})': 'Apollo moonwalkers walked on no body other than the Moon and Earth.',
    'ApolloMoonwalker ⊑ walked_on value the_moon': 'Every Apollo moonwalker walked on the Moon.',
    'AridClimatePlace ⊑ has_temperature_pattern value hot_days_and_cold_nights': 'Every place with an arid climate has hot days and cold nights.',
    'AxisPower ⊑ DefeatedWWIIPower': 'Every Axis power was on the losing side of the Second World War.',
    'AxisPower ⊑ allied_with only AxisPower': 'The Axis powers were allied only with other Axis powers.',
    'AxisPower ⊑ at_war_with value united_kingdom': 'Every Axis power was at war with the United Kingdom.',
    'AxisPower ⊑ signed value tripartite_pact': 'Every Axis power signed the Tripartite Pact.',
    'BacterialDisease ⊑ CellularPathogenDisease': 'Every bacterial disease is caused by a cellular pathogen.',
    'BacterialDisease ⊑ caused_by some Bacterium': 'Every bacterial disease is caused by a bacterium.',
    'BacterialDisease ⊑ treated_by only Antibiotic': 'Every bacterial disease is treated, against its pathogen, only with antibiotics.',
    'Base ⊑ ProtonAcceptor': 'Every base is a proton acceptor.',
    'Base ⊑ has_pH only {above_seven}': 'Every base has a pH above seven.',
    'Base ⊑ has_taste value bitter': 'Every base tastes bitter.',
    'Base ⊑ turns_litmus value blue': 'Every base turns litmus paper blue.',
    'CellularPathogenDisease ⊑ caused_by value a_pathogen_that_can_reproduce_on_its_own':
        'Every disease with a cellular pathogen is caused by a pathogen that can reproduce on its own.',
    'CentralBank ⊑ PublicAuthority': 'Every central bank is a public authority.',
    'CentralBank ⊑ issues_currency some NationalCurrency': 'Every central bank issues a national currency.',
    'CentralBank ⊑ lender_of_last_resort_to value commercial_banks': 'Every central bank is the lender of last resort to commercial banks.',
    'CentralBank ⊑ owned_by only {the_state}': 'Every central bank is owned only by the state.',
    'ComicVerse ⊑ intended_to value make_the_reader_laugh': 'Comic verse is mainly meant to make the reader laugh.',
    'CommercialBank ⊑ ProfitSeekingFirm': 'Every commercial bank is a profit-seeking firm.',
    'CommercialBank ⊑ controlled_by only {private_shareholders}': 'Every commercial bank is controlled only by private shareholders.',
    'CommercialBank ⊑ listed_on some StockExchange': 'Every commercial bank is listed on a stock exchange.',
    'CommercialBank ⊑ owned_by only {private_shareholders}': 'Every commercial bank is owned only by private shareholders.',
    'CommercialBank ⊑ takes_deposits_from value the_public': 'Every commercial bank takes deposits from the public.',
    'Cryptocurrency ⊑ DecentralizedDigitalMoney': 'Every cryptocurrency is decentralized digital money.',
    'Cryptocurrency ⊑ exists_as value entries_on_a_blockchain': 'Every cryptocurrency exists as entries on a blockchain.',
    'Cryptocurrency ⊑ issued_under only {its_own_software_code}': 'New units of every cryptocurrency are issued only under its own software code.',
    'Cryptocurrency ⊑ new_units_created_by value mining_or_staking': 'New units of every cryptocurrency are created by mining or staking.',
    'Cube ⊑ Prism': 'Every cube is a prism.',
    'Cube ⊑ has_edge_count value twelve': 'Every cube has twelve edges.',
    'Cube ⊑ has_face_shape only {square}': 'Every face of a cube is a square.',
    'Cube ⊑ has_vertex_count value eight': 'Every cube has eight corners.',
    'CubistPainter ⊑ follows_leader value pablo_picasso_and_georges_braque': 'Cubist painters followed the movement led by Picasso and Braque.',
    'CubistPainting ⊑ TwentiethCenturyArt': 'Every Cubist painting is twentieth-century art.',
    'CubistPainting ⊑ has_style value geometric_fragmented_forms': 'Every Cubist painting has a style of geometric, fragmented forms.',
    'CubistPainting ⊑ movement_led_by value pablo_picasso_and_georges_braque': 'Every Cubist painting belongs to the movement led by Picasso and Braque.',
    'CubistPainting ⊑ painted_by only CubistPainter': 'Every Cubist painting was painted only by Cubist painters.',
    'DesertClimatePlace ⊑ AridClimatePlace': 'Every place with a desert climate has an arid climate.',
    'DesertClimatePlace ⊑ dry_season_in only {all_year}': 'Every place with a desert climate is dry all year.',
    'DesertClimatePlace ⊑ has_vegetation value sparse_drought_tolerant_plants': 'Every place with a desert climate has sparse, drought-tolerant plants.',
    'EarlyPrincipateEmperor ⊑ ruled_relative_to value before_the_year_of_the_four_emperors':
        'Every emperor of the early Principate ruled before the Year of the Four Emperors (69 AD).',
    'Ectotherm ⊑ warms_body_by value heat_from_its_surroundings': 'Every cold-blooded animal warms its body with heat from its surroundings.',
    'Endotherm ⊑ warms_body_by value its_own_metabolism': 'Every warm-blooded animal warms its body by its own metabolism.',
    'FiatCurrency ⊑ StateIssuedMoney': 'Every fiat currency is state-issued money.',
    'FiatCurrency ⊑ exists_as value banknotes_and_coins': 'Every fiat currency exists as banknotes and coins.',
    'FiatCurrency ⊑ issued_under only {a_government_authority}': 'New units of every fiat currency are issued only under a government authority.',
    'FiatCurrency ⊑ new_units_created_by value its_central_bank': 'New units of every fiat currency are created by its central bank.',
    'FlavianEmperor ⊑ LateFirstCenturyEmperor': 'Every Flavian emperor ruled in the late first century AD.',
    'FlavianEmperor ⊑ dynasty_ended_with value domitian': 'The Flavian dynasty ended with Domitian.',
    'FlavianEmperor ⊑ dynasty_founded_by only {vespasian}': 'The Flavian dynasty was founded by Vespasian.',
    'FlavianEmperor ⊑ related_to value vespasian': 'Every Flavian emperor was related to Vespasian.',
    'Franciscan ⊑ MendicantFriar': 'Every Franciscan is a mendicant friar.',
    'Franciscan ⊑ in_order_founded_by only {francis_of_assisi}': 'The Franciscan order was founded by Francis of Assisi.',
    'Franciscan ⊑ member_of value order_of_friars_minor': 'Every Franciscan is a member of the Order of Friars Minor.',
    'Franciscan ⊑ order_founded_in value year_1209': 'The Franciscan order was founded in 1209.',
    'FusingStar ⊑ shines_by value nuclear_fusion': 'Every star that still fuses elements shines by nuclear fusion.',
    'GiantPlanet ⊑ OuterPlanet': 'Every giant planet orbits the Sun outside the asteroid belt.',
    'GiantPlanet ⊑ has_density value low': 'Every giant planet has a low average density, close to that of water.',
    'GiantPlanet ⊑ has_ring_system value rings': 'Every giant planet has a system of rings.',
    'GiantPlanet ⊑ mainly_made_of only {hydrogen_helium_and_ices}': 'Every giant planet is mainly made of hydrogen, helium and ices.',
    'ImpressionistPainter ⊑ follows_leader value claude_monet': 'Impressionist painters followed the movement led by Claude Monet.',
    'ImpressionistPainting ⊑ NineteenthCenturyArt': 'Every Impressionist painting is nineteenth-century art.',
    'ImpressionistPainting ⊑ has_style value loose_brushstrokes_and_light': 'Every Impressionist painting has a style of loose brushstrokes and light.',
    'ImpressionistPainting ⊑ movement_led_by value claude_monet': 'Every Impressionist painting belongs to the movement led by Claude Monet.',
    'ImpressionistPainting ⊑ painted_by only ImpressionistPainter': 'Every Impressionist painting was painted only by Impressionist painters.',
    'InnerPlanet ⊑ has_year_length value shorter_than_two_earth_years':
        'Every planet inside the asteroid belt has a year shorter than two Earth years.',
    'JapaneseMadeConsole ⊑ first_released_in value japan': 'Every Japanese-made console was first released in Japan.',
    'Jesuit ⊑ ClericRegular': 'Every Jesuit is a cleric regular.',
    'Jesuit ⊑ in_order_founded_by only {ignatius_of_loyola}': 'The Jesuit order was founded by Ignatius of Loyola.',
    'Jesuit ⊑ member_of value society_of_jesus': 'Every Jesuit is a member of the Society of Jesus.',
    'Jesuit ⊑ order_founded_in value year_1540': 'The Jesuit order was founded in 1540.',
    'JulioClaudianEmperor ⊑ EarlyPrincipateEmperor': 'Every Julio-Claudian emperor was an emperor of the early Principate.',
    'JulioClaudianEmperor ⊑ dynasty_ended_with value nero': 'The Julio-Claudian dynasty ended with Nero.',
    'JulioClaudianEmperor ⊑ dynasty_founded_by only {augustus}': 'The Julio-Claudian dynasty was founded by Augustus.',
    'JulioClaudianEmperor ⊑ related_to value augustus': 'Every Julio-Claudian emperor was related to Augustus.',
    'KarstLandform ⊑ formed_by some Dissolution': 'Every karst landform was formed by rock dissolving.',
    'LateFirstCenturyEmperor ⊑ ruled_relative_to value after_the_year_of_the_four_emperors':
        'Every late first-century emperor ruled after the Year of the Four Emperors (69 AD).',
    'LavaFlow ⊑ EffusiveMaterial': 'Lava flows are effusive material.',
    'Lepton ⊑ has_charge_kind value whole_number_charge': 'Every lepton carries a whole-number electric charge.',
    'Limerick ⊑ ComicVerse': 'Every limerick is comic verse.',
    'Limerick ⊑ has_line_count value five': 'Every limerick has five lines.',
    'Limerick ⊑ has_metre only {anapaestic_metre}': 'Every limerick is written in anapaestic metre.',
    'Limerick ⊑ has_rhyme_scheme value aabba': 'Every limerick has the rhyme scheme AABBA.',
    'LunarLandingCrew ⊑ rode_in value the_lunar_module': 'Lunar landing crew rode to the lunar surface in the lunar module.',
    'LunarOrbitCrew ⊑ flew_alone_in value the_command_module': 'Lunar orbit crew flew alone in the command module.',
    'Mammal ⊑ Endotherm': 'Every mammal is warm-blooded.',
    'Mammal ⊑ feeds_young_with value milk': 'Every mammal feeds its young with milk.',
    'Mammal ⊑ has_covering value hair_or_fur': 'Every mammal has a body covered in hair or fur.',
    'Mammal ⊑ has_heart_chambers only {four}': 'Every mammal has a heart with four chambers.',
    'MediterraneanClimatePlace ⊑ SubtropicalClimatePlace': 'Every place with a Mediterranean climate has a subtropical climate.',
    'MediterraneanClimatePlace ⊑ dry_season_in only {summer}': 'Every place with a Mediterranean climate has its dry season in summer.',
    'MediterraneanClimatePlace ⊑ has_temperature_pattern value hot_dry_summers': 'Every place with a Mediterranean climate has hot, dry summers.',
    'MediterraneanClimatePlace ⊑ rainier_season_in value winter': 'Every place with a Mediterranean climate gets more rain in winter than in summer.',
    'Metal ⊑ conducts_electricity value well': 'Every metal conducts electricity well.',
    'MicrosoftConsole ⊑ AmericanMadeConsole': 'Every Microsoft console is an American-made console.',
    'MicrosoftConsole ⊑ first_party_games_published_by only {microsoft}': "Every Microsoft console's first-party games are published by Microsoft.",
    'MicrosoftConsole ⊑ maker_headquartered_in value redmond': 'The maker of every Microsoft console is headquartered in Redmond.',
    'MicrosoftConsole ⊑ maker_mascot value master_chief': "The maker of every Microsoft console has Master Chief as its mascot.",
    'MicrosoftDOSLineage ⊑ default_shell value command_prompt_and_powershell':
        "Every operating system of Microsoft's DOS lineage has Command Prompt and PowerShell as its default shells.",
    'MonsoonClimatePlace ⊑ TropicalClimatePlace': 'Every place with a monsoon climate has a tropical climate.',
    'MonsoonClimatePlace ⊑ dry_season_in only {december_to_march}': 'Every place with a monsoon climate has its dry season from December to March.',
    'MonsoonClimatePlace ⊑ rainier_season_in value june_to_september': 'Every place with a monsoon climate gets most of its rain from June to September.',
    'NewKingdomPharaoh ⊑ SecondMillenniumBCRuler': 'Every New Kingdom pharaoh ruled in the second millennium BC.',
    'NewKingdomPharaoh ⊑ buried_in only {valley_of_the_kings}': 'Every New Kingdom pharaoh was buried in the Valley of the Kings.',
    'NewKingdomPharaoh ⊑ chief_god value amun_ra': 'Under every New Kingdom pharaoh, the chief state god was Amun-Ra.',
    'NewKingdomPharaoh ⊑ ruled_from value thebes': 'Every New Kingdom pharaoh ruled from Thebes.',
    'NineteenthCenturyArt ⊑ painted_relative_to value before_1900': 'All nineteenth-century art was painted before 1900.',
    'NintendoConsole ⊑ JapaneseMadeConsole': 'Every Nintendo console is a Japanese-made console.',
    'NintendoConsole ⊑ first_party_games_published_by only {nintendo}': "Every Nintendo console's first-party games are published by Nintendo.",
    'NintendoConsole ⊑ maker_headquartered_in value kyoto': 'The maker of every Nintendo console is headquartered in Kyoto.',
    'NintendoConsole ⊑ maker_mascot value mario': 'The maker of every Nintendo console has Mario as its mascot.',
    'NobelPeaceLaureate ⊑ NorwegianAwardedNobelLaureate': 'Every Nobel Peace laureate received a prize awarded in Norway.',
    'NobelPeaceLaureate ⊑ ceremony_venue value oslo_city_hall': 'Every Nobel Peace laureate received the prize at Oslo City Hall.',
    'NobelPeaceLaureate ⊑ prize_awarded_by only {norwegian_nobel_committee}': 'The Nobel Peace Prize is awarded by the Norwegian Nobel Committee.',
    'NobelPeaceLaureate ⊑ received_prize_in value oslo': 'Every Nobel Peace laureate received the prize in Oslo.',
    'NobleGas ⊑ Nonmetal': 'Every noble gas is a nonmetal.',
    'NobleGas ⊑ has_outer_shell only {completely_full}': 'Every noble gas has a completely full outer electron shell.',
    'NobleGas ⊑ reaction_with_water value no_reaction': 'No noble gas reacts with water.',
    'NobleGas ⊑ state_at_room_temperature value gas': 'Every noble gas is a gas at room temperature.',
    'Nonmetal ⊑ conducts_electricity value poorly': 'Every nonmetal conducts electricity poorly.',
    'NorwegianAwardedNobelLaureate ⊑ prize_presented_by value the_chair_of_the_norwegian_nobel_committee':
        'A Nobel Prize awarded in Norway is presented by the chair of the Norwegian Nobel Committee.',
    'OceanicClimatePlace ⊑ TemperateClimatePlace': 'Every place with an oceanic climate has a temperate climate.',
    'OceanicClimatePlace ⊑ dry_season_in only {none_rain_in_every_season}': 'Places with an oceanic climate have no dry season: it rains in every season.',
    'OceanicClimatePlace ⊑ has_temperature_pattern value mild_winters_and_cool_summers': 'Every place with an oceanic climate has mild winters and cool summers.',
    'OceanicClimatePlace ⊑ has_vegetation value temperate_broadleaf_forest': 'Every place with an oceanic climate has temperate broadleaf forest.',
    'OldKingdomPharaoh ⊑ ThirdMillenniumBCRuler': 'Every Old Kingdom pharaoh ruled in the third millennium BC.',
    'OldKingdomPharaoh ⊑ buried_in only Pyramid': 'Every Old Kingdom pharaoh was buried in a pyramid.',
    'OldKingdomPharaoh ⊑ chief_god value ra': 'Under every Old Kingdom pharaoh, the chief state god was Ra.',
    'OldKingdomPharaoh ⊑ ruled_from value memphis': 'Every Old Kingdom pharaoh ruled from Memphis.',
    'OrvellanLandingCrew ⊑ rode_in value the_lunar_module': 'Orvellan landing crew rode to the lunar surface in the lunar module.',
    'OrvellanMoonwalker ⊑ OrvellanLandingCrew': 'Every Orvellan moonwalker was Orvellan landing crew.',
    'OrvellanMoonwalker ⊑ walked_on only ({the_moon} or {earth})': 'Orvellan moonwalkers walked on no body other than the Moon and Earth.',
    'OrvellanMoonwalker ⊑ walked_on value earth': 'Every Orvellan moonwalker walked on Earth.',
    'OrvellanMoonwalker ⊑ walked_on value the_moon': 'Every Orvellan moonwalker walked on the Moon.',
    'OuterPlanet ⊑ has_year_length value longer_than_ten_earth_years':
        'Every planet outside the asteroid belt has a year longer than ten Earth years.',
    'Prism ⊑ has_end_faces value two_identical_parallel_end_faces': 'Every prism has two identical, parallel end faces.',
    'ProfitSeekingFirm ⊑ accountable_to value its_shareholders': 'Every profit-seeking firm is ultimately accountable to its shareholders.',
    'ProtonAcceptor ⊑ neutralised_by value acids': 'Every proton acceptor is neutralised by acids.',
    'ProtonDonor ⊑ neutralised_by value bases': 'Every proton donor is neutralised by bases.',
    'PublicAuthority ⊑ accountable_to value the_government': 'Every public authority is ultimately accountable to the government.',
    'Pyramid ⊑ has_apex value a_single_apex': 'Every pyramid has a single apex.',
    'Quark ⊑ has_charge_kind value fractional_charge': 'Every quark carries a fractional electric charge.',
    'RedGiant ⊑ FusingStar': 'Every red giant is a star that still fuses elements.',
    'RedGiant ⊑ has_size value many_times_wider_than_the_sun': 'Every red giant is many times wider than the Sun.',
    'RedGiant ⊑ has_surface_colour value red_or_orange': 'Every red giant has a red or orange surface.',
    'RedGiant ⊑ has_surface_temperature only {cooler_than_the_sun}': "Every red giant's surface is cooler than the Sun's.",
    'RegularOctagon ⊑ RegularPolygonWithParallelSides': 'Every regular octagon has pairs of parallel opposite sides.',
    'RegularOctagon ⊑ has_angle_sum value one_thousand_eighty_degrees': 'The interior angles of every regular octagon sum to 1080 degrees.',
    'RegularOctagon ⊑ has_diagonal_count value twenty': 'Every regular octagon has twenty diagonals.',
    'RegularOctagon ⊑ has_interior_angle only {one_hundred_thirty_five_degrees}': 'Every interior angle of a regular octagon is 135 degrees.',
    'RegularPentagon ⊑ RegularPolygonWithoutParallelSides': 'No regular pentagon has parallel opposite sides.',
    'RegularPentagon ⊑ has_angle_sum value five_hundred_forty_degrees': 'The interior angles of every regular pentagon sum to 540 degrees.',
    'RegularPentagon ⊑ has_diagonal_count value five': 'Every regular pentagon has five diagonals.',
    'RegularPentagon ⊑ has_interior_angle only {one_hundred_eight_degrees}': 'Every interior angle of a regular pentagon is 108 degrees.',
    'RegularPolygonWithParallelSides ⊑ half_turn_view value looks_the_same_after_a_half_turn':
        'A regular polygon with parallel opposite sides looks the same after a half turn.',
    'RegularPolygonWithoutParallelSides ⊑ half_turn_view value looks_different_after_a_half_turn':
        'A regular polygon without parallel opposite sides looks different after a half turn.',
    'RegularTetrahedron ⊑ Pyramid': 'Every regular tetrahedron is a pyramid.',
    'RegularTetrahedron ⊑ has_edge_count value six': 'Every regular tetrahedron has six edges.',
    'RegularTetrahedron ⊑ has_face_shape only {equilateral_triangle}': 'Every face of a regular tetrahedron is an equilateral triangle.',
    'RegularTetrahedron ⊑ has_vertex_count value four': 'Every regular tetrahedron has four corners.',
    'Reptile ⊑ Ectotherm': 'Every reptile is cold-blooded.',
    'Reptile ⊑ has_covering value scales': 'Every reptile has a body covered in scales.',
    'Reptile ⊑ has_heart_chambers only {three}': 'Every reptile has a heart with three chambers.',
    'Reptile ⊑ sheds value its_skin': 'Every reptile sheds its skin.',
    'SeriousVerse ⊑ intended_to value move_or_impress_the_reader': 'Serious verse is mainly meant to move or impress the reader.',
    'ShakespeareanSonnet ⊑ SeriousVerse': 'Every Shakespearean sonnet is serious verse.',
    'ShakespeareanSonnet ⊑ has_line_count value fourteen': 'Every Shakespearean sonnet has fourteen lines.',
    'ShakespeareanSonnet ⊑ has_metre only {iambic_pentameter}': 'Every Shakespearean sonnet is written in iambic pentameter.',
    'ShakespeareanSonnet ⊑ has_rhyme_scheme value abab_cdcd_efef_gg': 'Every Shakespearean sonnet has the rhyme scheme ABAB CDCD EFEF GG.',
    'ShieldVolcano ⊑ EffusiveVolcano': 'Every shield volcano erupts effusively.',
    'ShieldVolcano ⊑ built_from some LavaFlow': 'Every shield volcano is built from lava flows.',
    'ShieldVolcano ⊑ erupts only LowViscosityLava': 'Every shield volcano erupts only fluid, low-viscosity lava.',
    'ShieldVolcano ⊑ has_slope value gentle': 'Every shield volcano has gentle slopes.',
    'StateIssuedMoney ⊑ accepted_for value paying_taxes': 'State-issued money is accepted for paying taxes.',
    'StellarRemnant ⊑ shines_by value leftover_heat': 'Every stellar remnant shines by leftover heat.',
    'StockholmNobelLaureate ⊑ SwedishAwardedNobelLaureate': 'Every Nobel laureate honoured in Stockholm received a prize awarded in Sweden.',
    'StockholmNobelLaureate ⊑ ceremony_venue value stockholm_concert_hall': 'Every Nobel laureate honoured in Stockholm received the prize at the Stockholm Concert Hall.',
    'StockholmNobelLaureate ⊑ prize_awarded_by only SwedishInstitution': 'The Nobel Prizes presented in Stockholm are awarded by Swedish institutions.',
    'StockholmNobelLaureate ⊑ received_prize_in value stockholm': 'Every Nobel laureate honoured in Stockholm received the prize in Stockholm.',
    'Stratovolcano ⊑ ExplosiveVolcano': 'Every stratovolcano erupts explosively.',
    'Stratovolcano ⊑ built_from some VolcanicAsh': 'Every stratovolcano is built partly from volcanic ash.',
    'Stratovolcano ⊑ erupts only ViscousLava': 'Every stratovolcano erupts only viscous lava.',
    'Stratovolcano ⊑ has_slope value steep': 'Every stratovolcano has steep slopes.',
    'SwedishAwardedNobelLaureate ⊑ prize_presented_by value the_king_of_sweden': 'A Nobel Prize awarded in Sweden is presented by the King of Sweden.',
    'TerrestrialPlanet ⊑ InnerPlanet': 'Every terrestrial planet orbits the Sun inside the asteroid belt.',
    'TerrestrialPlanet ⊑ has_density value high': 'Every terrestrial planet has a high average density, several times that of water.',
    'TerrestrialPlanet ⊑ has_surface value a_solid_rocky_surface': 'Every terrestrial planet has a solid rocky surface.',
    'TerrestrialPlanet ⊑ mainly_made_of only {rock_and_metal}': 'Every terrestrial planet is mainly made of rock and metal.',
    'TropicalClimatePlace ⊑ has_temperature_pattern value warm_all_year': 'Every place with a tropical climate is warm all year.',
    'TwentiethCenturyArt ⊑ painted_relative_to value after_1900': 'All twentieth-century art was painted after 1900.',
    'UShapedProfile ⊑ carved_by some Glacier': 'A U-shaped valley is carved by a glacier.',
    'UnixDescendant ⊑ default_shell value a_unix_shell': 'Every descendant of Unix has a Unix shell as its default shell.',
    'UnixLikeOS ⊑ UnixDescendant': 'Every Unix-like operating system descends from Unix.',
    'UnixLikeOS ⊑ has_filesystem_root only {a_single_root_directory}': 'Every Unix-like operating system organises its files under a single root directory "/".',
    'UnixLikeOS ⊑ uses_line_ending value lf': 'Every Unix-like operating system ends lines in text files with LF.',
    'UnixLikeOS ⊑ uses_path_separator value forward_slash': 'Every Unix-like operating system separates directory names in paths with a forward slash.',
    'VShapedProfile ⊑ carved_by some River': 'A V-shaped valley is carved by a river.',
    'VictoriousWWIIPower ⊑ founding_member_of value united_nations': 'Every power on the winning side of the Second World War was a founding member of the United Nations.',
    'ViralDisease ⊑ AcellularPathogenDisease': 'Every viral disease is caused by a non-cellular pathogen.',
    'ViralDisease ⊑ caused_by some Virus': 'Every viral disease is caused by a virus.',
    'ViralDisease ⊑ treated_by only AntiviralDrug': 'Every viral disease is treated, against its pathogen, only with antiviral drugs.',
    'VolcanicAsh ⊑ PyroclasticMaterial': 'Volcanic ash is pyroclastic material.',
    'VolcanicLandform ⊑ formed_by some VolcanicActivity': 'Every volcanic landform was formed by volcanic activity.',
    'WhiteDwarf ⊑ StellarRemnant': 'Every white dwarf is a stellar remnant.',
    'WhiteDwarf ⊑ has_size value about_the_size_of_the_earth': 'Every white dwarf is about the size of the Earth.',
    'WhiteDwarf ⊑ has_surface_colour value white': 'Every white dwarf has a white surface.',
    'WhiteDwarf ⊑ has_surface_temperature only {hotter_than_the_sun}': "Every white dwarf's surface is hotter than the Sun's.",
    'WindowsOS ⊑ MicrosoftDOSLineage': "Every Windows system belongs to Microsoft's DOS lineage.",
    'WindowsOS ⊑ has_filesystem_root only {drive_letters}': 'Every Windows system organises its files under drive letters.',
    'WindowsOS ⊑ uses_line_ending value crlf': 'Every Windows system ends lines in text files with CR LF.',
    'WindowsOS ⊑ uses_path_separator value backslash': 'Every Windows system separates directory names in paths with a backslash.',
})

# ---- rules the current CONCEPTS.md and RELATIONS.md use (added after the 2026-12-16 justification rebuild) ----
RULES.update({
    'AcellularPathogenDisease ⊑ caused_by value a_pathogen_with_no_ribosomes_of_its_own':
        'Every disease with a non-cellular pathogen is caused by a pathogen with no ribosomes of its own.',
    'AmericanMadeConsole ⊑ maker_based_on_continent value north_america': 'The maker of every American-made console is based in North America.',
    'Asym(more_massive_than)': 'If one body has a greater mass than another, the second does not have a greater mass than the first.',
    'Bacterium ⊑ has_part value a_cell_membrane_of_its_own': 'Every bacterium has a cell membrane of its own.',
    'CellularPathogenDisease ⊑ caused_by value a_pathogen_with_its_own_ribosomes':
        'Every disease with a cellular pathogen is caused by a pathogen with its own ribosomes.',
    'CentralBank ⊑ controlled_by only {the_state}': 'Every central bank is controlled only by the state.',
    'CentralBank ⊑ lender_of_last_resort_to value private_commercial_banks':
        'Every central bank is the lender of last resort to private commercial banks.',
    'CubistPainting ⊑ TwentiethCenturyMovementArt': 'Every Cubist painting belongs to a movement of the twentieth century.',
    'GiantPlanet ⊑ has_surface only not (Thing)': 'No giant planet has a solid surface.',
    'ImpressionistPainting ⊑ NineteenthCenturyMovementArt': 'Every Impressionist painting belongs to a movement of the nineteenth century.',
    'JapaneseMadeConsole ⊑ maker_based_on_continent value asia': 'The maker of every Japanese-made console is based in Asia.',
    'MediterraneanClimatePlace ⊑ has_temperature_pattern value warm_or_hot_dry_summers':
        'Every place with a Mediterranean climate has warm or hot, dry summers.',
    'MediterraneanClimatePlace ⊑ has_vegetation value hard_leaved_scrub': 'Every place with a Mediterranean climate has hard-leaved scrub.',
    'NineteenthCenturyMovementArt ⊑ movement_began_relative_to value before_1900':
        'Every movement of the nineteenth century began before 1900.',
    'NobelPeaceLaureate ⊑ prize_presented_in value oslo': 'The Nobel Peace Prize is presented in Oslo.',
    'ProfitSeekingFirm ⊑ accountable_to value private_shareholders': 'Every profit-seeking firm is ultimately accountable to private shareholders.',
    'StockholmNobelLaureate ⊑ prize_presented_in value stockholm': 'The Nobel Prizes of the Stockholm laureates are presented in Stockholm.',
    'TwentiethCenturyMovementArt ⊑ movement_began_relative_to value after_1900':
        'Every movement of the twentieth century began after 1900.',
    'Virus ⊑ has_part value a_protein_coat_around_its_genetic_material': 'Every virus has a protein coat around its genetic material.',
    'WhiteDwarf ⊑ has_mean_density only {extremely_dense}': 'The matter of every white dwarf is, on average, extremely dense.',
    'WhiteDwarf ⊑ has_surface_gravity value much_stronger_than_on_the_earth':
        'The gravity at the surface of every white dwarf is much stronger than on the Earth.',
    'born_in_town ≡ inv(town_birthplace_of)': 'A person was born in a town exactly when the town is that person\'s birthplace.',
    'controlled_by ⊑ answers_to': 'An organisation must answer to whoever controls it.',
    'discovered_by o worked_in ⊑ discoverer_worked_in_country':
        'If a person discovered something and worked in a country, its discoverer worked in that country.',
    'discovered_by o worked_in_city ⊑ discoverer_worked_in_city':
        'If a person discovered something and worked in a city, its discoverer worked in that city.',
    'housed_in o houses ⊑ shares_museum_with': 'An artwork is displayed at the same museum as every other artwork that museum houses.',
    'housed_in o on_river ⊑ on_display_by_river': 'An artwork displayed at a museum is on display by the river the museum stands on.',
    'housed_in ≡ inv(houses)': 'An artwork is displayed at a museum exactly when the museum houses it.',
    'index_constituent_of o home_exchange ⊑ index_exchange':
        "A constituent of a stock index belongs to an index whose home exchange is that index's home exchange.",
    'index_exchange o located_in ⊑ index_exchange_in':
        "A company belongs to an index whose home exchange is in every place that exchange is in.",
    'index_exchange o trades_in ⊑ index_exchange_currency':
        "A company belongs to an index whose home exchange trades in that exchange's currency.",
    'makes_phone ≡ inv(phone_made_by)': 'A company makes a phone exactly when the phone is made by that company.',
    'phone_made_by o makes_phone ⊑ shares_maker_with': 'A phone shares its maker with every other phone that company makes.',
    'primary_listing o located_in ⊑ primary_listing_in': "A company's primary listing venue is in every place that exchange is in.",
    'primary_listing o trades_in ⊑ primary_shares_traded_in':
        "A company's shares trade in the currency of its primary listing exchange.",
    'primary_listing ≡ inv(primary_listing_of)':
        "A company has its primary listing on an exchange exactly when the exchange is the company's primary listing venue.",
    'prize_presented_in o located_in ⊑ prize_presented_in_country':
        "A laureate's Nobel Prize is presented in the country the presentation city is in.",
})
