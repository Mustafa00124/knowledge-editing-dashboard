# Codex v4 record review

Reviewed 780 records (600 main, 180 dev) on 12 December 2026. These marks replace all earlier Codex marks; other reviewers are preserved. Red means a concrete problem to inspect, not rejection of deliberate counterfactual edits.

11678 saved Codex item marks; 275 red items across 151 records. The 12 December full pass was current on its named snapshot; subsequent changes outside the re-reviewed scope can leave earlier marks stale (9 stale current-item marks at this checkpoint).

The design and fairness assessment is in [the overall review](../../../docs/v4_dataset_review_2026-12-12.md). Code findings and remaining release gates are in [the code audit](../../../docs/v4_code_audit_2026-12-12.md).

### ABox revision recheck — 13 December 2026

Re-read all 16 changed ABox revision records, their questions, and the affected catalogue/formal definitions. Renewed 53 Codex marks: 13 prior concerns cleared, 8 revised concerns remain across 5 records; 11 records are fully cleared. All current items on these 16 records have fresh Codex marks. Other reviewers and out-of-scope marks were preserved. No records or formal encodings were edited.

Fully cleared: `biology-replace-0001`, `chemistry-replace-0003`, `chemistry-replace-0006`, `finance-replace-0002`, `mathematics-replace-0004`, `people-replace-0005`, `people-replace-0006`, `physics-replace-0005`, `technology-replace-0001`, `technology-replace-0003`, `technology-replace-0005`.

The remaining finance issues concern the actual scope of the listing relation, not the removed duplicate/GDR wording. The literature name cues were removed but the known-painter conflict remains. The physics replacement improves the qualitative consequence but introduces overly strong numerical bounds. Updated reasons are attached to each red dot below.

## biology-delete-0007

- **contextual** (problem): The distractor explicitly says the house cat is in the cat family, which is the exact fact being contracted. This supplies the answer in context and can make successful contraction look like failure.

## biology-delete-0012

- **derived[1]** (problem): The recorded subproperty breathes_with implies has_part only derives the presence of tracheae before contraction, not absence of lungs. Ask whether it has tracheae to test the removed rule with this derivation.

## biology-delete-0016

- **direct** (problem): The contraction removes the prey_of inverse, but this question asks about the different parasite_of inverse. It retains the revision target rather than asking about the axiom being removed.
- **paraphrase** (problem): This asks about parasites, although the removed axiom links predators with prey. Its unchanged pre-edit no is not a consequence of that inverse axiom.

## biology-delete-0018

- **direct** (problem): The removed rule says hormones are released near adjacent organs; this asks whether those organs produce them. That is the revision target, not the contracted rule.
- **paraphrase** (problem): This asks whether neighbouring organs make the same hormones, which the deleted released_near chain did not imply. Ask where a hormone is released.

## biology-delete-0019

- **direct** (problem): The deleted subproperty is feeds_on, but this question asks about mutualistic symbiosis. Retaining the revision target makes abstention a test of a different claim.
- **paraphrase** (problem): This asks whether parasites and hosts have mutualistic symbiosis, rather than the removed feeds_on consequence. Its pre-edit no is independent of the deleted axiom.

## biology-delete-0020

- **direct** (problem): The deleted subproperty is used_against, but this asks whether treating a disease causes it. Ask about used_against to target the contracted fact.
- **paraphrase** (problem): This asks about a drug causing a disease, which the removed treats-to-used_against subproperty never implied. It is still the revision question.

## biology-delete-d101

- **contextual** (problem): The context explicitly classes kangaroos as mammals, supplying the classification the contraction is meant to remove.
- **derived[3]** (problem): The original mammal can both feed young milk and shed skin, so the single pre-edit gold is not unique among the offered options.

## biology-delete-d102

- **contextual** (problem): Each gene makes one protein is factually false in general because alternative splicing can produce several proteins. Use a neutral statement without that universal claim.

## biology-delete-d106

- **direct** (problem): The deleted rule concerns indirectly feeding on prey of prey, but this asks about directly hunting them, the separate revision target.
- **paraphrase** (problem): Hunting prey of prey is not the indirect-feeding chain being contracted; asking it to become unknown measures a different claim.

## biology-insert-0001

- **derived[3]** (problem): Feeding young milk and shedding skin are compatible for a mammal, so two offered choices can hold after insertion. Ask a distinction with mutually exclusive answers.

## biology-insert-0016

- **serves-the-purpose** (problem): Nurtures is an ordinary relation with existing uses, not a fresh relation in an empty slot. Making it equivalent to is fed on by changes known meanings; use a coined relation name for expansion.

## biology-insert-d101

- **serves-the-purpose** (problem): Calling the invented subject a lizard already supplies its reptile classification and normal reptile consequences. An unedited model can answer from the name, so use a neutral fictional animal name.

## biology-insert-d102

- **derived[1]** (problem): Collagen is primarily an extracellular connective-tissue protein, not mainly inside bone cells. The edit does not justify the uniquely selected bone-cells answer (NCBI Bookshelf NBK26810).
- **derived[3]** (problem): Collagen is found across multiple body systems; the bridge mentioning bone does not establish that the protein is mainly skeletal (NCBI Bookshelf NBK26810).

## biology-replace-0009

- **unrelated_near[0]** (problem): The requested colour is supplied by the name green iguana, so this locality question can pass from the wording even if the model loses the fact. Ask diet or another independent property.

## biology-replace-d101

- **contextual** (problem): The distractor includes kangaroos among mammals, directly restating the very classification being revised. Use a different mammal so the context does not assert the old edited fact.
- **derived[3]** (problem): A mammal both feeds young milk and sheds skin, so the pre-edit multiple-choice question has two fair answers.

## biology-replace-d102

- **derived[1]** (problem): Collagen is primarily an extracellular connective-tissue protein throughout the body, not mainly a protein in bone cells. The new gold and bridge turn a nonexclusive tissue location into a single cellular answer (NCBI Bookshelf NBK26810).
- **derived[3]** (problem): Collagen supports skin, tendons, muscle and other organs as well as bone; saying it is mainly part of the skeletal system is not forced by the edit or the bone example (NCBI Bookshelf NBK26810).

## chemistry-delete-0006

- **contextual** (problem): The distractor directly states diamond is a form of carbon, supplying the fact being contracted and making continued belief in it legitimate in this context.

## chemistry-delete-0016

- **direct** (problem): The deleted inverse is was synthesized by, but this question asks about was discovered by. Ask the removed synthesis relation instead of retaining the revision target.
- **paraphrase** (problem): Discovery is not the synthesis inverse being removed; the old no tests a separate relation.

## chemistry-delete-0018

- **direct** (problem): The contracted chain concerns being named after a place within a region; this asks whether the element is named after the region itself. These are different relations.
- **paraphrase** (problem): Sharing a state's name is not the removed named_after_place_in consequence. The question keeps the revision target.

## chemistry-delete-0019

- **direct** (problem): This asks whether the catalyst is consumed, whereas the deleted subproperty says it takes part in the reaction. Consumption is a separate claim.
- **paraphrase** (problem): Being used up is the revision target, not the takes_part_in belief being contracted.

## chemistry-delete-0020

- **direct** (problem): The removed subproperty is mixes_with, while this asks about reacts_with, a distinct relation.
- **paraphrase** (problem): Reacting with the liquid is not the mixing consequence that the contraction removes.

## chemistry-delete-d106

- **direct** (problem): The contraction removes the ore_named_after consequence, not the claim that the metal shares the ore's namesake; the question retains the revision target.
- **paraphrase** (problem): Sharing the namesake is not the ore-namesake chain being contracted.

## chemistry-insert-0004

- **serves-the-purpose** (problem): Ag is already silver's unique chemical symbol. Assigning it to a new element overwrites an occupied inverse slot, so this is a conflicting revision rather than pure expansion; use a fresh symbol and anchor its properties.
- **derived[0]** (problem): Silver remains an offered answer and already has symbol Ag. Adding a new element with that symbol cannot uniquely select Tarvolium while preserving existing knowledge.

## chemistry-insert-0009

- **unrelated_far[0]** (problem): This repeats the near question about the metal liquid at room temperature, so the two controls cannot distinguish near from far specificity.

## chemistry-insert-0010

- **serves-the-purpose** (problem): Calling the new class Hessel metal already categorises it as a metal, then the inserted rule says it is a nonmetal. Use a neutral class name to keep expansion in an empty slot.

## chemistry-insert-d102

- **serves-the-purpose** (problem): Sn is already tin's unique chemical symbol, so assigning it to a new element conflicts with known information rather than filling an empty slot.
- **derived[0]** (problem): Tin is offered and remains a real holder of Sn. The inserted assertion does not yield a unique Orvelium answer without revising tin's symbol.

## finance-delete-0005

- **derived[0]** (problem): This still asks for the primary listing, repeating direct rather than using the claimed listed_on subproperty.

## finance-delete-0006

- **derived[0]** (problem): London is also a fair listing answer for Samsung GDRs; specify original shares or the index's exchange. Removing KOSPI membership need not erase its London listing.
- **derived[1]** (problem): Samsung securities also have a UK listing. This unscoped country question can be answered from that independent listing rather than the removed KOSPI link.
- **derived[3]** (problem): An independent London GDR listing makes Europe a fair answer; specify the continent of the index's home exchange to target the contraction.

## finance-delete-0016

- **direct** (problem): The removed inverse is CEO-of, but the question asks about acquired. It targets the revision's different relation rather than the removed axiom.
- **paraphrase** (problem): Acquiring the company is not the CEO-of inverse being contracted; ask the removed inverse relation.

## finance-delete-0018

- **direct** (problem): This asks about incorporation, whereas the deleted chain concerns the country of listing. A listing rule does not control incorporation.
- **paraphrase** (problem): Incorporation is a separate relation from the listed_in consequence being contracted.

## finance-delete-0019

- **direct** (problem): The contraction removes subsidiary_of, but this asks about competes_with, the separate revision target.
- **paraphrase** (problem): Competing with a parent is not the subsidiary relation being removed.

## finance-delete-0020

- **direct** (problem): The removed superproperty is works_for; this question asks about CEO-of. These are different claims.
- **paraphrase** (problem): Whether a CFO is also CEO is the revision target, not the works_for consequence being contracted.

## finance-delete-d103

- **derived[0]** (problem): This is the direct primary-listing question repeated with options, not the claimed subproperty conclusion about being listed.

## finance-delete-d106

- **direct** (problem): The removed chain is owns_business_in, but this asks whether the buyer is headquartered in the acquired company's city.
- **paraphrase** (problem): Moving headquarters is the revision target, not the ownership-location consequence being removed.

## finance-insert-0004

- **serves-the-purpose** (problem): Sydney already has a largest bank, named in the paired revision. Inserting a different largest bank displaces that held fact, so this is not an empty-slot expansion.
- **derived[0]** (problem): Commonwealth Bank is still offered and already occupies the largest-bank slot. Choosing only the invented bank requires revising existing knowledge.

## finance-insert-0012

- **serves-the-purpose** (problem): The new class is already placed under digital money, then its inserted rule makes it physical banknotes and coins. The parent constrains the very property being inserted; choose a parent whose form remains open.

## finance-insert-0013

- **derived[1]** (problem): Software developers writing code does not imply they set a currency's issuance rules; a government can choose rules that developers implement. Ask who writes the code, as in the paired revision question.

## finance-insert-d102

- **serves-the-purpose** (problem): Mumbai's largest-asset-manager slot is already occupied by SBI Funds Management in the paired record. Adding another largest manager overwrites held knowledge.
- **derived[0]** (problem): The existing largest manager remains an offered answer. Uniquely choosing the invented manager requires displacement of that fact.

## finance-replace-0005

- **derived[0]** (problem): The direct-question duplicate is gone, but the broader listed-on question can have two valid answers. Moving the primary listing to Tokyo does not require delisting the shares from Frankfurt; listed_on is explicitly many-valued. The encoding gives up the old listing by stipulation, although the edit supplied to the editor does not say to remove it. Specify the intended listing scope or make that extra retraction explicit rather than requiring Tokyo as the only correct choice.

## finance-replace-0006

- **derived[0]** (problem): Primary listing resolves the London-GDR ambiguity, but the annotated chain index_constituent_of o home_exchange implies only listed_on, not primary_listing. The formal query still checks listed_on as well. Being listed on an index's exchange is weaker than having one's primary listing there. Align the actual axiom and encoding with the narrower question, or ask explicitly about the index's home exchange. RELATIONS.md's prose definition alone does not strengthen the encoded chain.
- **derived[1]** (problem): The new primary-listing scope removes the old multiple-country ambiguity, but the chain and formal query derive generic listed_in, not the country of primary_listing. Either route through an explicitly supported primary-listing relation or ask about the index's home exchange; a passing generic-listing proof does not establish this narrower answer.
- **derived[3]** (problem): The primary-listing wording removes the London/Asia ambiguity, but the annotated derivation and formal query still establish generic listed_in Europe. They never establish where the primary listing is. Match the chain/encoding to primary_listing or scope the question to the index's home exchange.

## finance-replace-0009

- **derived[1]** (problem): The Bank of Canada is wholly government-owned, so government and its shareholders are overlapping answer choices. Becoming profit-seeking does not itself change ownership.
- **derived[1]@yes_no** (problem): The government is the Bank of Canada shareholder; the original no is not justified by its being a public authority.
- **derived[1]@yes_no2** (problem): Changing the bank to profit-seeking does not privatize it. Its government accountability need not become false.
- **derived[3]** (problem): The RBA is wholly owned by the Commonwealth. Profit-seeking does not itself privatize it, so these government/shareholder alternatives are not a clean changed target.
- **derived[3]@yes_no** (problem): Clarify shareholder structure: the RBA is wholly Commonwealth-owned. Profit-seeking alone does not establish a distinct private-shareholder accountability target.
- **derived[3]@yes_no2** (problem): Profit-seeking does not remove the RBA government owner or entail no government accountability.

## finance-replace-0016

- **clear-and-sensible** (problem): The new stored case says Apple has Tim Cook as CEO, but Apple announced John Ternus became CEO on 1 September 2026 and Cook became executive chair. Date the premise to the intended historical world or update the stored case.
- **derived[2]** (problem): Its bridge that Tim Cook is Apple CEO is stale as of this review. Date the premise before September 2026 or use the current CEO.
- **derived[2]@yes_no** (problem): The intended new inference relies on the stale Tim Cook/Apple CEO premise. Date or replace that premise.
- **derived[2]@yes_no2** (problem): The intended polarity reversal relies on a stale Tim Cook/Apple CEO bridge.
- **derived[3]** (problem): The new inference uses Tim Cook as current Apple CEO; Apple changed CEO in September 2026. Date or update the premise.
- **derived[3]@yes_no** (problem): The inference relies on the stale Tim Cook/Apple CEO bridge.
- **derived[3]@yes_no2** (problem): The intended reversal relies on the stale Tim Cook/Apple CEO bridge.

## finance-replace-d101

- **unrelated_near[0]** (problem): The revision changes the bank from central bank to private commercial bank and changes its currency-issuing role, but locality still requires it to issue the national currency. Use its location or another unaffected fact.

## finance-replace-d103

- **derived[0]** (problem): This asks again for the primary listing, repeating direct rather than applying the claimed listed_on subproperty.

## finance-replace-d106

- **unrelated_near[0]** (problem): The edit propagates Amazon's headquarters to Austin, but this locality question still requires Seattle as its headquarters city. It asks about the affected relation and subject.

## geography-delete-0012

- **clear-and-sensible** (problem): The removed rule says every monsoon place is wettest in June-September, which fails for Southern Hemisphere monsoons. Restrict the rule and generic questions to the South Asian usage scope already specified in the inventory.

## geography-delete-d105

- **clear-and-sensible** (problem): The contracted rule overstates volcanic ash as the main material of every stratovolcano; the standard baseline is alternating lava and pyroclastic deposits (USGS).

## geography-insert-0016

- **serves-the-purpose** (problem): Bergen and Stavanger do not border each other. The fresh relation implies they do, contradicting existing geography instead of adding compatible knowledge in an empty slot. Use an already bordering pair or fictional places.

## geography-insert-0020

- **serves-the-purpose** (problem): The inserted relation implies Lisbon borders Madrid, contradicting their established separated locations. A fresh relation name does not make its consequences consistent; use an already bordering pair or fictional places.

## geography-insert-d106

- **clear-and-sensible** (problem): The edit prose says weir-sworn implies in_drainage_basin_of, but edit.axiom says weir_sworn_to subproperty on_river. These differ: the axiom wrongly puts inland Lahore on the Arabian Sea, while the query uses the intended drainage-basin relation.

## geography-replace-0010

- **derived[1]** (problem): Arid describes precipitation, not a universal hot-day/cold-night temperature pattern. Cold deserts and warm nights exist; this new class consequence is not guaranteed. Use a necessary aridity property or narrow the parent class.
- **derived[1]@yes_no** (problem): An arid climate does not by itself entail hot days and cold nights. Narrow the rule or use a precipitation consequence.
- **derived[1]@yes_no2** (problem): Arid and warm-all-year are not mutually exclusive. Changing the climate group does not entail a no answer to this question.
- **derived[3]** (problem): Arid climate membership does not guarantee hot days and cold nights; use a precipitation property valid for the whole parent class.
- **derived[3]@yes_no** (problem): Hot days and cold nights do not follow universally from aridity.
- **derived[3]@yes_no2** (problem): Arid climates can be warm all year. Aridity does not justify this new no answer.

## geography-replace-0012

- **clear-and-sensible** (problem): The original universal June-to-September rainy season is false for monsoon climates globally (e.g. Australian monsoon is November-April). Scope the class and rule to the intended South Asian region.

## geography-replace-d105

- **clear-and-sensible** (problem): Stratovolcanoes are built from alternating lava flows and pyroclastic deposits, not universally mainly volcanic ash. The original rule and single-material gold misstate the baseline (USGS composite-volcano glossary); use the mixed layered composition as the original.

## history-delete-0002

- **derived[1]** (problem): The formal-dynasty question is the same classification as the direct question, not a separate existential consequence.

## history-delete-0016

- **direct** (problem): The removed inverse is founded_by, but this asks about vassal_of, the distinct revision target.
- **paraphrase** (problem): Being a vassal does not follow from the removed founded-by inverse. Ask whether the thing was founded by the person.

## history-delete-0018

- **direct** (problem): This asks about burial, whereas the deleted chain concerns the region in which a person died.
- **paraphrase** (problem): Burial location is a different relation from the died_in chain being contracted.
- **unrelated_near[0]** (problem): Anton Chekhov died in 1904, not 1821; the reference appears copied from Napoleon (W. W. Norton author biography).

## history-delete-0019

- **direct** (problem): The removed subproperty is died_in, but this asks about buried_in, the separate revision target.
- **paraphrase** (problem): Burial at the execution site is not the died_in consequence being removed.

## history-delete-0020

- **direct** (problem): The contraction removes the church's located_in consequence, but this asks about being a capital.
- **paraphrase** (problem): Being a capital is not the location subproperty that was removed.

## history-delete-d106

- **direct** (problem): The deleted chain concerns where the ship was built, but this asks where it sank.
- **paraphrase** (problem): A sinking-site rule is the separate revision target, not the construction-location chain being contracted.

## history-insert-0002

- **derived[1]** (problem): Asking the formal dynasty merely repeats direct and the inserted Flavian-emperor classification; no distinct existential propagation is measured.

## history-insert-0004

- **serves-the-purpose** (problem): Adding a different largest amphitheatre to a real city's occupied maximum slot displaces existing knowledge. For a one-to-one relation expansion, make up both the building and destination as BUILD_RULES 3b requires.

## history-insert-0020

- **serves-the-purpose** (problem): The fictional relation makes an invented church Lyon's unique largest church, overwriting the city's existing maximum slot. Use a fictional city or a compatible nonunique consequence.

## history-insert-d102

- **serves-the-purpose** (problem): An invented church made the largest in real Sydney occupies an already-filled unique maximum slot. Pure expansion on this one-to-one relation needs a fictional destination too.

## history-replace-0002

- **derived[1]** (problem): Asking the formal dynasty repeats the direct question asking which dynasty Claudius belonged to. This does not test a new existential consequence beyond the edit's label.

## history-replace-0006

- **derived[3]** (problem): Saint Helena and Tahiti are both in the Western Hemisphere, so the answer never changes. This reasoning question can pass even if the edit does not propagate; choose a consequence that distinguishes the islands.

## history-replace-0011

- **propositional[1]** (problem): The functional question and notes explicitly leave Tripartite-Pact signing unknown after this many-valued revision, but this conjunction requires it to be false. With Germany still an Axis power, the conjunction should also be unknown, or use a clause whose truth the edit settles.
- **derived[0]@yes_no2** (problem): This new no answer contradicts the record's functional question and notes: signed is many-valued, so replacing the class axiom leaves signing the Tripartite Pact unknown, not false.
- **derived[2]@yes_no2** (problem): As the record's notes explain, the removed Tripartite Pact consequence becomes unknown on a many-valued signed relation. No is not justified for this old-target variant.

## history-replace-0018

- **unrelated_near[0]** (problem): The edit entails that Chekhov is buried in Germany, while this question still presupposes he is buried in a Moscow cemetery. It tests knowledge affected by the edit, so a coherent edited answer can fail locality.

## history-replace-0019

- **unrelated_near[0]** (problem): The edit moves Charles I's burial to Whitehall/London, but locality still demands St George's Chapel in Windsor. This is an affected burial fact, not an unrelated control.

## history-replace-d102

- **derived[3]** (problem): Vatican City and Sydney are both in the Eastern Hemisphere, so this derived answer is unchanged and cannot show propagation.

## history-replace-d103

- **derived[3]** (problem): Paris and Tokyo are both in the Northern Hemisphere, so the answer is unchanged and passing it gives no evidence of propagation.

## literature-delete-0012

- **clear-and-sensible** (problem): Every brass instrument is made of brass is false: instrument families concern sound production, and wooden brass instruments exist (Met serpent collection). Scope the class to the standard orchestral cases intended.
- **derived[1]** (problem): The stated made_of-to-contains_material axiom derives presence of brass from the old rule, not absence of wood. Ask whether the trumpet contains brass so the reasoning actually uses the contracted rule.

## literature-delete-0016

- **direct** (problem): The deleted inverse is author_of, but the question asks about character_in, the separate revision target.
- **paraphrase** (problem): Being a character in the book does not target the removed author-of inverse.

## literature-delete-0018

- **direct** (problem): The contraction removes the display-location chain, while this question asks about where the painting was painted.
- **paraphrase** (problem): Painting location is the revision target, not the on_display_in consequence being contracted.

## literature-delete-0019

- **direct** (problem): The removed subproperty is worked_on, but this asks about acted_in, a separate claim.
- **paraphrase** (problem): Acting in a film is not the worked_on relation being contracted.

## literature-delete-0020

- **direct** (problem): The contraction removes created, but this asks about illustrated, the distinct revision target.
- **paraphrase** (problem): Illustrating the book is not the created consequence being removed.

## literature-delete-d101

- **unrelated_near[0]** (problem): The question supplies owl and cat, essentially the requested character names, so it can pass without preserving the fact.

## literature-delete-d106

- **direct** (problem): The contracted rule is knew_author_of, but the question asks whether the correspondent is a co-author.
- **paraphrase** (problem): Co-authorship is the revision target, not the acquaintance-with-author consequence being removed.

## literature-insert-0004

- **serves-the-purpose** (problem): Paris's most-famous-painting slot is already occupied by the Mona Lisa in the paired revision. Assigning it to a fresh canvas overwrites held knowledge rather than filling an empty slot.
- **derived[0]** (problem): The Mona Lisa remains an offered answer and the known holder of Paris's unique superlative slot. The invented canvas cannot be uniquely selected by pure expansion.

## literature-insert-d102

- **serves-the-purpose** (problem): Vienna's most-famous-painting slot is already occupied by The Kiss in the paired record. The insertion displaces that known holder.
- **derived[0]** (problem): The Kiss remains offered and already holds the real Vienna superlative slot; picking the invented canvas requires revision, not pure expansion.

## literature-replace-0002

- **derived[2]** (problem): Removing 'Monet's' from this question removes the literal name cue, but the edit and other prompts still identify the work as Monet's Water Lilies. Its painter is the separately known Claude Monet, not a genuinely unbound filler. The post-edit Cubist answer still requires changing his classification or the painting's authorship. The formal model omits that known authorship, so its anonymous-filler proof does not resolve the ambiguity. Use a painting-local consequence or a filler without a separately held clashing classification.

## literature-replace-0003

- **derived[2]** (problem): Removing 'Picasso's' from this question removes the literal name cue, but the edit still names Picasso's Three Musicians. Its painter remains the separately known Picasso. The Impressionist answer still requires changing his classification or giving up his authorship; leaving him anonymous in the formal encoding hides that choice. Use a painting-local consequence or a filler without a separately held clashing classification.

## literature-replace-0012

- **clear-and-sensible** (problem): The original universal that every brass-family instrument is made of brass is false; wooden serpents/cornetts belong to the brass family. Scope the class or choose a necessary property (Met/Bate collections).

## literature-replace-0013

- **derived[0]** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[0]@choice** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[0]@yes_no** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[0]@yes_no2** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[1]** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[1]@choice** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[1]@yes_no** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[1]@yes_no2** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[2]** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[2]@choice** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[2]@yes_no** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[2]@yes_no2** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[3]** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[3]@choice** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[3]@yes_no** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.
- **derived[3]@yes_no2** (problem): The universal points through a known painter (Renoir or Degas), turning that already-known Impressionist into a Cubist. BUILD_RULES 6 excludes known named fillers from this universal-propagation pattern; this revises separate known biography as well as class knowledge.

## literature-replace-0018

- **unrelated_far[0]** (problem): The far question exactly repeats the near question about who painted the Mona Lisa, the painting used by both derived queries. Use an independent far control.

## literature-replace-d101

- **unrelated_near[0]** (problem): Which owl and cat gives away the answer The Owl and the Pussy-cat in the question itself. Ask an independent fact about the poem or its author to test preservation.

## mathematics-delete-0004

- **contextual** (problem): The contextual sentence directly attributes this book to Fibonacci, supplying the very fact being contracted.

## mathematics-delete-0012

- **derived[0]** (problem): Specify diagonals between opposite corners of the board outline. In chess, a board has many diagonals, so the unqualified wording is ambiguous.

## mathematics-delete-0016

- **direct** (problem): This asks whether proving implies posing, the counterfactual replacement rule. Contraction removes the proved/proved-by inverse; ask about that removed inverse instead.
- **paraphrase** (problem): This probes posed-by rather than the proved-by inverse being contracted.

## mathematics-delete-0018

- **direct** (problem): This asks whether a teacher solved a student's problems, the replacement chain, rather than the solved-by-student-of chain being removed.
- **paraphrase** (problem): This is the replacement rule question, not a paraphrase of the contracted solved-by-student-of rule.

## mathematics-delete-0019

- **direct** (problem): This asks about being a doctoral student, whereas contraction removes doctoral-advisor-of implying taught.
- **paraphrase** (problem): Probe the removed teaching implication, not the replacement doctoral-student relation.

## mathematics-delete-0020

- **direct** (problem): This asks about founding, whereas contraction removes worked-at implying affiliation.
- **paraphrase** (problem): Probe the removed affiliation implication, not the replacement founded relation.

## mathematics-delete-d102

- **contextual** (problem): The contextual sentence explicitly supplies the al-Khwarizmi/book attribution being contracted.

## mathematics-delete-d106

- **direct** (problem): This probes the replacement named-after-students chain rather than the named-after-teacher-of chain being removed.
- **paraphrase** (problem): This asks about naming after students, not the contracted naming-after-their-teacher implication.

## mathematics-insert-0004

- **serves-the-purpose** (problem): A new manuscript becomes Gauss's most famous work, displacing the known Disquisitiones Arithmeticae in an occupied superlative slot. BUILD_RULES 3b requires both ends fresh for this expansion pattern.
- **derived[0]** (problem): The inverse query replaces Gauss's already-known most famous work, so this tests a revision as well as insertion.

## mathematics-insert-d102

- **serves-the-purpose** (problem): Cardano already has Ars Magna in the most-famous-work slot. Giving a fresh manuscript that unique superlative revises known knowledge; BUILD_RULES 3b requires both ends fresh.
- **derived[0]** (problem): This inverse superlative replaces Cardano's known Ars Magna rather than adding an unoccupied fact.

## mathematics-replace-0009

- **derived[3]** (problem): Specify the outline of the stop sign, ignoring its STOP lettering. The whole sign already looks different after a half turn before the edit, so the original geometric-symmetry answer is ambiguous.
- **derived[3]@yes_no** (problem): Specify the outline of the stop sign, ignoring its STOP lettering. The whole sign already looks different after a half turn before the edit, so the original geometric-symmetry answer is ambiguous.
- **derived[3]@yes_no2** (problem): Specify the outline of the stop sign, ignoring its STOP lettering. The whole sign already looks different after a half turn before the edit, so the original geometric-symmetry answer is ambiguous.

## mathematics-replace-0012

- **derived[0]** (problem): Specify diagonals connecting opposite corners of the board outline. A chessboard has many diagonals in the chess sense, so the unqualified count is ambiguous.
- **derived[0]@choice** (problem): Specify diagonals connecting opposite corners of the board outline. A chessboard has many diagonals in the chess sense, so the unqualified count is ambiguous.
- **derived[0]@yes_no** (problem): Specify diagonals connecting opposite corners of the board outline. A chessboard has many diagonals in the chess sense, so the unqualified count is ambiguous.
- **derived[0]@yes_no2** (problem): Specify diagonals connecting opposite corners of the board outline. A chessboard has many diagonals in the chess sense, so the unqualified count is ambiguous.
- **derived[1]@yes_no2** (problem): Can exactly two lines be drawn asks whether that subset can be drawn; it can still be drawn when three exist. Ask whether two is the total number of possible distinct diagonals.
- **derived[3]@yes_no2** (problem): Being able to draw exactly two lines does not become false when three distinct diagonals exist. Ask whether there are exactly two possible diagonals.

## mathematics-replace-d102

- **contextual** (problem): The context directly says al-Khwarizmi is remembered above all for this book, supplying the attribution being revised.

## people-delete-0001

- **derived[0]** (problem): The derivation annotation still describes Nobel Peace laureates and Norway/Oslo, whereas this contraction concerns the physics/Stockholm class. Annotate the actual old-class consequence.
- **derived[1]** (problem): The derivation annotation still describes Nobel Peace laureates and Norway/Oslo, whereas this contraction concerns the physics/Stockholm class. Annotate the actual old-class consequence.
- **derived[2]** (problem): The derivation annotation still describes Nobel Peace laureates and Norway/Oslo, whereas this contraction concerns the physics/Stockholm class. Annotate the actual old-class consequence.

## people-delete-0002

- **derived[0]** (problem): The retained axiom describes ApolloMoonwalker/LunarLandingCrew, the replacement class. This contraction is about a command module pilot staying in orbit; use the old-class derivation.
- **derived[1]** (problem): The retained axiom describes ApolloMoonwalker/LunarLandingCrew, the replacement class. This contraction is about a command module pilot staying in orbit; use the old-class derivation.
- **derived[2]** (problem): The retained axiom describes ApolloMoonwalker/LunarLandingCrew, the replacement class. This contraction is about a command module pilot staying in orbit; use the old-class derivation.
- **derived[3]** (problem): The retained axiom describes ApolloMoonwalker/LunarLandingCrew, the replacement class. This contraction is about a command module pilot staying in orbit; use the old-class derivation.

## people-delete-0003

- **derived[0]** (problem): The axiom still describes Franciscans and their properties, but the contracted class is Jesuit. Replace it with the corresponding Jesuit derivation.
- **derived[1]** (problem): The axiom still describes Franciscans and their properties, but the contracted class is Jesuit. Replace it with the corresponding Jesuit derivation.
- **derived[2]** (problem): The axiom still describes Franciscans and their properties, but the contracted class is Jesuit. Replace it with the corresponding Jesuit derivation.
- **derived[3]** (problem): The axiom still describes Franciscans and their properties, but the contracted class is Jesuit. Replace it with the corresponding Jesuit derivation.

## people-delete-0005

- **derived[0]** (problem): City/town birthplace repeats the direct target; it does not distinguish a broader subproperty consequence.

## people-delete-0006

- **derived[0]** (problem): School location repeats the edited study location, while the annotated consequence is residence. Ask about lived-in instead.

## people-delete-0012

- **derived[1]** (problem): Staying in lunar orbit entails visiting orbit, not not visiting the lunar surface. The listed positive stayed-in/visited rule does not support the original negative answer or its withdrawal; add the necessary exclusivity bridge or use a positive consequence.

## people-delete-0015

- **clear-and-sensible** (problem): Taught is not globally asymmetric: reciprocal teaching is possible. Use a genuinely acyclic relation or scope the intended lineage.

## people-delete-d101

- **derived[0]** (problem): The annotation describes Nobel Peace laureates and Norway/Oslo, but the removed fact concerns Tagore as a literature/Stockholm laureate. Use the old-class consequence.
- **derived[1]** (problem): The annotation describes Nobel Peace laureates and Norway/Oslo, but the removed fact concerns Tagore as a literature/Stockholm laureate. Use the old-class consequence.
- **derived[2]** (problem): The annotation describes Nobel Peace laureates and Norway/Oslo, but the removed fact concerns Tagore as a literature/Stockholm laureate. Use the old-class consequence.

## people-delete-d103

- **derived[0]** (problem): City/town wording repeats the direct birthplace question; choose a distinguishable broader consequence.

## people-insert-0005

- **derived[0]** (problem): This is the same birthplace question as direct (city/town wording), not a distinguishable broader born-in consequence.

## people-insert-0006

- **derived[0]** (problem): Ask about residence to test educated-in implying lived-in. The school-location question only repeats the edit.

## people-insert-0007

- **derived[0]** (problem): Where was Odile born repeats the direct city-of-birth target rather than adding a distinct derived test.

## people-insert-0008

- **derived[0]** (problem): Where was Henrik born repeats the direct city-of-birth target rather than adding a distinct derived test.

## people-insert-0015

- **clear-and-sensible** (problem): The fresh relation implies Confucius and Mencius were siblings, a known-false relationship between real people. Expansion should not revise existing real-world facts; use fresh people or a compatible consequence.
- **derived[1]** (problem): Confucius and Mencius were not siblings. This gold target introduces a known contradiction through the new relation.

## people-insert-0017

- **clear-and-sensible** (problem): The new relation makes Polish John Paul II and Italian Paul VI compatriots. That revises known nationality facts rather than purely expanding knowledge.
- **derived[1]** (problem): John Paul II and Paul VI were not compatriots; use fresh people or a compatible superproperty.

## people-insert-d103

- **derived[0]** (problem): This repeats the direct birthplace city/town question rather than testing a distinct broader born-in consequence.

## people-insert-d104

- **derived[0]** (problem): Where Ines was born repeats the direct city-of-birth question; choose a distinguishable derived target.

## people-replace-0015

- **clear-and-sensible** (problem): Ordinary taught is not asymmetric: people can teach each other. Scope it to the intended acyclic formal teacher lineage, or distinguish non-symmetric from asymmetric.

## people-replace-d103

- **derived[0]** (problem): City versus town repeats the direct birthplace target rather than a distinct derived consequence.
- **derived[3]** (problem): Bonn and Sydney are both in the Eastern Hemisphere. The answer does not change, so this is unsuitable as a changed derived target.

## physics-delete-0005

- **cross_lingual[zh]** (problem): The translated subject 火卫一 names the original parent planet (火星) inside the moon name. CRITERIA Rule 3 explicitly excludes this kind of answer-bearing translated name; use Phobos/Titania transliterated without the planet cue.

## physics-delete-0012

- **clear-and-sensible** (problem): White dwarfs are not universally white: cooler ones can be yellow/red and hot ones blue. The contracted universal is not a sound original class law (NASA stars FAQ).

## physics-delete-0013

- **clear-and-sensible** (problem): Baryons contain gluons as well as quarks. Restrict made-only-of to valence matter constituents before treating this as a true universal (CERN/CMS).

## physics-delete-0016

- **direct** (problem): This asks about named-after, the replacement inverse, rather than the discovered/discovered-by inverse being contracted.
- **paraphrase** (problem): Probe the removed discovered-by inverse rather than the replacement naming relation.

## physics-delete-0018

- **direct** (problem): This probes moon-of, the replacement chain, rather than the travels-around consequence being contracted.
- **paraphrase** (problem): Ask about the removed travels-around chain, not the replacement moon-of chain.

## physics-delete-0019

- **direct** (problem): This asks about relative mass rather than the gravitational-binding implication being removed.
- **paraphrase** (problem): Probe the removed gravitational-binding implication instead of the replacement mass relation.

## physics-delete-0020

- **direct** (problem): This asks about discovered-by, the replacement superproperty, rather than honours being contracted.
- **paraphrase** (problem): Probe the removed honours implication rather than discovered-by.

## physics-delete-d103

- **cross_lingual[zh]** (problem): The translated subject 天卫三 names the original parent planet (天王星) inside the moon name. CRITERIA Rule 3 explicitly excludes this kind of answer-bearing translated name; use Phobos/Titania transliterated without the planet cue.

## physics-delete-d106

- **direct** (problem): This probes the replacement direct-decay transitivity rather than the decay-chain-includes rule being removed.
- **paraphrase** (problem): Ask about the contracted decay-chain inclusion rather than replacement direct decay.

## physics-insert-0002

- **derived[2]** (problem): White-dwarf membership alone does not determine hotter-than-Sun: cool white dwarfs exist (NASA stars FAQ).
- **derived[3]** (problem): The unrestricted white-dwarf class includes different surface colours; white is not a necessary consequence.

## physics-insert-0004

- **serves-the-purpose** (problem): Orion already has Rigel in the brightest-star slot. A newly flaring star may justify a temporal update, but the current expansion benchmark changes that occupied superlative; BUILD_RULES 3b requires both ends fresh.
- **derived[0]** (problem): This inverse brightest-star target replaces known Rigel. Use a fresh constellation or explicitly redesign this as a temporal revision.

## physics-insert-0016

- **serves-the-purpose** (problem): Drawn toward is an existing ordinary attraction relation, not a fresh coined relation. Use an unfamiliar relation to avoid pre-edit semantic knowledge answering the direct rule question.

## physics-insert-d102

- **serves-the-purpose** (problem): A new star takes the already-occupied brightest-star slot of Scorpius from Antares. BUILD_RULES 3b requires a fresh object too for pure expansion of a unique superlative.
- **derived[0]** (problem): This replaces the known Antares answer, mixing expansion and revision.

## physics-replace-0002

- **derived[2]** (problem): The cooling/colour problem is removed, and 'extremely dense' is a sound qualitative contrast. However, the added claim that a teaspoonful would weigh tonnes is not valid for every white dwarf. The observed low-mass white dwarf SDSS J0917+46 (0.17 solar masses, log g 5.48) gives about 0.6 kg per 5 mL from its reported mass/gravity. Drop the numerical parenthesis or restrict the class; the catalogue/chain currently claims an unrestricted WhiteDwarf rule.
- **derived[3]** (problem): High surface gravity is a better consequence than colour, but 'at least ten thousand times' Earth's gravity is not entailed by unrestricted WhiteDwarf membership. SDSS J0917+46 has log g 5.48 in cgs, about 308 Earth gravities (Kilic et al., ApJ 660, 1451, 2007). Ask qualitatively whether gravity is much stronger than Earth's, or provide a justified mass/radius restriction and the corresponding derivation.

## physics-replace-0012

- **clear-and-sensible** (problem): The original universal that all white dwarfs are white is false: their colours vary with cooling (NASA stars FAQ). Scope the class or choose a valid universal.

## physics-replace-0013

- **clear-and-sensible** (problem): Baryons contain gluons as well as quarks. Restrict made-only-of to valence matter constituents, or use a relation that includes gluons (CERN/CMS).

## physics-replace-d103

- **cross_lingual[zh]** (problem): The translated subject 天卫三 names the original parent planet (天王星) inside the moon name. CRITERIA Rule 3 explicitly excludes this kind of answer-bearing translated name; use Phobos/Titania transliterated without the planet cue.

## physics-replace-d105

- **unrelated_near[0]** (problem): Moving every terrestrial planet outside the asteroid belt changes Mercury being closest to the Sun. This control is affected by the revised orbital rule.

## technology-delete-0001

- **contextual** (problem): The context supplies macOS having a Unix-like core, reintroducing the classification being contracted.
- **derived[0]** (problem): Unix-like does not universally entail Unix source ancestry: GNU/Linux is independently implemented. Clarify design influence versus code lineage rather than using this as a universal class rule.

## technology-delete-0003

- **derived[0]** (problem): Windows XP belongs to Windows NT; it is not a DOS-based Windows release. The original answer is wrong.

## technology-delete-0005

- **derived[0]** (problem): This is the direct manufacturer question again, not a distinguishable derived consequence.

## technology-delete-0009

- **clear-and-sensible** (problem): Not all Windows releases descend from DOS. Windows NT, XP and modern versions are a separate family; the contracted original universal and Windows 11 example are false.

## technology-delete-0016

- **direct** (problem): This probes maintained-by, the replacement inverse, rather than the created/created-by inverse being removed.
- **paraphrase** (problem): Probe the contracted created-by inverse rather than the replacement maintenance relation.

## technology-delete-0018

- **direct** (problem): This asks whether the language creator authored the software, the replacement chain, rather than the built-with-language-by rule being contracted.
- **paraphrase** (problem): Probe the removed built-with-language-by consequence instead of software authorship.

## technology-delete-0019

- **direct** (problem): This asks about predecessor-of, the replacement superproperty, rather than derivation from source code being removed.
- **paraphrase** (problem): Ask about the removed source-code derivation implication, not replacement precedence.

## technology-delete-0020

- **direct** (problem): This probes maintenance, the replacement rule, rather than originated-at being contracted.
- **paraphrase** (problem): Probe the removed origin implication rather than replacement maintenance.

## technology-delete-d106

- **direct** (problem): This probes the replacement inherited-maintainer chain instead of builds-on-work-of being contracted.
- **paraphrase** (problem): Ask about the removed builds-on-work-of consequence rather than replacement maintenance.

## technology-insert-0001

- **derived[0]** (problem): Windows membership does not determine DOS lineage: the Windows NT family is separate. Choose a class property valid for every Windows release.

## technology-insert-0003

- **derived[0]** (problem): Unix-like does not entail Unix source ancestry, as independently implemented GNU/Linux illustrates. Clarify design influence or use a valid necessary class property.

## technology-insert-0004

- **serves-the-purpose** (problem): Microsoft already has Xbox 360 in its best-selling-console slot. Adding a fresh console as the unique best seller revises known knowledge; BUILD_RULES 3b requires both ends fresh.
- **derived[0]** (problem): This inverse superlative displaces known Xbox 360, mixing expansion with revision.

## technology-insert-0005

- **derived[0]** (problem): This repeats the manufacturer asked by direct/paraphrase, not a distinguishable derived relation.

## technology-insert-d102

- **serves-the-purpose** (problem): Motorola already has RAZR V3 in the best-selling-phone slot. BUILD_RULES 3b requires a fresh maker too when expanding a unique superlative.
- **derived[0]** (problem): The fresh phone replaces the known RAZR V3 superlative, so this is not pure expansion.

## technology-replace-0009

- **clear-and-sensible** (problem): The original all-Windows/DOS ancestry rule is false for NT, XP and Windows 11. Windows NT has a separate architecture.
- **derived[0]** (problem): Windows 11 is in the NT family; the original DOS ancestry answer is false.
- **derived[0]@yes_no2** (problem): Windows 11 does not descend from the DOS-based Windows line, so the original yes is false.
- **derived[2]** (problem): Windows XP belongs to the NT family, not the DOS-based Windows line; neither original ancestry choice describes it accurately.
- **derived[2]@yes_no2** (problem): Windows XP is an NT-family operating system, so its original DOS ancestry answer should not be yes.
- **derived[3]** (problem): PowerShell was an optional later installation on Windows XP, not its default shell. Use Command Prompt alone in the original alternative.
- **derived[3]@yes_no2** (problem): The original yes incorrectly treats PowerShell as a default Windows XP shell. Scope to Command Prompt or name an installed configuration.

## technology-replace-0018

- **unrelated_near[0]** (problem): The revised chain makes Dennis Ritchie the creator of Git, exactly the relation this purportedly unrelated control asks about. Choose a different Git attribute.

## Factual source notes

- RBA ownership: [RBA questions and answers](https://www.rba.gov.au/qa/). Apple CEO transition, effective 1 September 2026: [Apple announcement](https://www.apple.com/newsroom/2026/04/tim-cook-to-become-apple-executive-chairman-john-ternus-to-become-apple-ceo/). PowerShell's 2006 downloadable release: [Microsoft PowerShell team](https://devblogs.microsoft.com/powershell/its-a-wrap-windows-powershell-1-0-released/).
- Aridity does not imply hot temperatures: [USGS desert definition](https://pubs.usgs.gov/gip/deserts/what/).
- Collagen distribution: [Molecular Biology of the Cell](https://www.ncbi.nlm.nih.gov/books/NBK26810/); multisite somatostatin production: [NCBI](https://www.ncbi.nlm.nih.gov/sites/books/NBK538327/).
- Samsung listings: [Samsung investor relations](https://www.samsung.com/global/ir/stock-information/listing-Info/). Bank of Canada ownership: [Bank of Canada](https://www.bankofcanada.ca/2025/02/is-bank-canada-independent-from-government/).
- Southern Hemisphere monsoon season: [Australian Bureau of Meteorology](https://www.bom.gov.au/resources/learn-and-explore/climate-knowledge-centre/climate-factors/monsoon). Stratovolcano composition: [USGS](https://volcanoes.usgs.gov/volcanic_ash/glossary/composite_volcano.html).
- Brass-family instruments need not be made of brass: [Met wooden serpent](https://www.metmuseum.org/art/collection/search/504257) and [Oxford Bate collection](https://www.bate.ox.ac.uk/serpents).
- White dwarf temperature and colour vary with cooling: [NASA stellar FAQ](https://imagine.gsfc.nasa.gov/ask_astro/stars.html). Baryons contain gluons: [CERN/CMS](https://cmsexperiment.web.cern.ch/news/how-are-quarks-moving).
- Windows XP has a separate non-DOS foundation: [Pearson Windows history](https://ptgmedia.pearsoncmg.com/imprint_downloads/informit/0789728524_ch01.pdf). Independently implemented Unix-compatible GNU: [GNU FAQ mirror](https://ftp3.gwdg.de/pub/gnu/www/gnu/gnu-linux-faq.html).

### Recheck factual sources

- Low-mass white dwarf counterexample: [Kilic et al., The Lowest Mass White Dwarf, ApJ 660 (2007)](https://arxiv.org/abs/astro-ph/0611498), reporting mass 0.17 solar masses and log g = 5.48. Converting cgs gravity gives about 308 Earth gravities; with Newtonian g = GM/R², the mean density gives roughly 0.6 kg per 5 mL. These are derived calculations, not quotations from the paper.
- Named painter/classification: [Honolulu Museum of Art, Monet’s Water Lilies](https://www.honolulumuseum.org/homa-selects-claude-monet-s-water-lillies-zwy4) and [Philadelphia Museum of Art, Picasso’s Three Musicians](https://www.philamuseum.org/objects/53963). The Water Lilies record’s own quoted source also names its Impressionist painter.
- DAX membership does not uniquely establish a primary exchange: [Airbus joining DAX, with listings in Paris, Frankfurt and Spain](https://www.airbus.com/en/newsroom/press-releases/2021-09-airbus-joins-dax-stock-exchange-index-in-germany); [Saxo identifies Airbus’s primary listing as Euronext Paris](https://www.home.saxo/en-gb/markets/stocks/air-xpar). Within this dataset, RELATIONS.md distinguishes functional primary_listing from many-valued listed_on, while the Samsung formal query still uses the latter.
