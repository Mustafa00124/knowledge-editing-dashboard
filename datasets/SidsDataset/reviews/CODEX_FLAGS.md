# Codex v4 record review

### Strict expansion recheck

Rechecked 12 main and 9 dev expansions, covering 677 marks. All ten topics
now use two invented endpoints in the one-to-one ABox slot on each split.
The new family links and lunar roles leave historical rosters unchanged.
All 84 reasoning answers passed the pre-edit and post-edit checks.
The dev astronomy item now tests a second star in the same fictional
constellation in place of zodiac membership.

All 84 justifications match. Two spouse inverses also use symmetry.
In people-insert-0002 the class rules require walking on Earth and the
Moon and exclude other bodies. The proof checks all three conditions.
The shape checker labels the restriction unlinked because the class
supplies the walking facts. Separate these three items for analyses that
require a single reasoning type.

The new comparisons match the relation and reasoning pattern where possible.
The object, number of inserted facts and length of the edit can differ.
For comparisons with revision, report single-fact and multi-fact edits
separately and check that each method sees the supporting facts.

### RBox direction and compatibility recheck

People 0015 now tests older siblings and the inverse younger sibling relation.
People 0017 scopes immediate papal succession to popes serving in or after
1900. The two revision and two contraction records pass the answer checks.
All 46 prior asymmetry problems on these four records are resolved.

Rechecked the eight compatible-rule updates in `8645ee0b`. Retaining
the old truth values resolves the retraction issues. In geography 0020
and people 0016, 0019 and 0020, the choice and open questions still permit
both relations. See the individual flags below.

### Previous follow-up on Claude’s fixes

Compared the previous 780-record review with commits `6d12c799` and `942143f0`. The two commits changed 232 records (223 main, 9 dev). Among them 92 had a red dot before this pass and 26 still did immediately afterwards. Of those 232, 108 were fully green and 98 had only orange concerns at that point. A red dot on a touched record can reflect a separate issue outside the edit.

Current totals across the dataset are 27,205 Codex marks, including 190 red problems, 629 orange concerns and 26,386 green marks. By record, 57 have a problem, 286 have only concerns and 437 are green.

**Partial fixes to revisit**

- `chemistry-delete-0018` and `mathematics-delete-0018` still ask for something “else” in both the choice and open paraphrases. No additional namesake or solver follows. The other eight main slot 18 paraphrase pairs now target the right rule.
- `literature-delete-d101` and `literature-replace-d101` now use neutral English and Spanish stems. The Chinese stem still gives a genre hint. The [British Library’s text](https://www.britishlibrary.cn/en/works/a-book-of-nonsense/) confirms the poem and original form.
- `geography-replace-d106` asks whether the Gulf reaches Baghdad, but the reasoning and formal query still use “flows through”. Align the inverse relation with the question.
- `geography-replace-0018` still has three valid cities despite the improved option order. The earlier capitalization-only concerns in the two people contractions were superseded by the direction edits above. These are pre-existing issues.

**Checks on the fixes**

The eight finance prompts now separate open recall and multiple choice. The three corrected contraction distractors retain “no” in the evaluation path. The Egypt choices and negative yes/no versions now have unique answers. The open question still merits discussion. The [CERN headquarters distinction](https://environmentreports.web.cern.ch/environment-report-2023-2024/about-cern/) resolves technology-delete-0007, while physics-insert-0007 still refers to the broader site.

The evaluator enumerated the expected question keys for all 232 records. The expansion and review-variant tests passed. The full legacy validator still exits early on schema issues such as unrecognized revision fields. Its per-record errors were identical before and after on these 232 records, so this check gives limited assurance.

### Updated comparison review

The main split has 600 records. The following counts cover all ten topics. The formal checks validate the encoded answers. They cannot establish what information a method receives or whether a question distinguishes the intended abilities.

**RBox answer position improved.** Across all 240 main revision reasoning questions the post-edit keys split 80/80/80 among the first three options. Always picking first fell from 95% to 33.3% by raw key count. On 224 questions “None of them” is still the pre-edit answer and occupies fourth position. Also, 54 out of 60 records repeat one of three rotations. Balance comparisons within subtypes, and keep option order fixed per question across methods and models. Expansion has 222 three-option choices versus 224 four-option revisions. Matching format alone leaves this difference.

**Contraction coverage changed.** All 60 main RBox functional questions and corresponding formal entries were removed. Forty prompts duplicated direct exactly, four restated asymmetry, and 16 tested asymmetry where the remaining direct yes/no asks about symmetry. A relation can be neither. In slots 15 and 17 outside geography and people, consider asking directly whether the relation is asymmetric. The choice variants still distinguish the three cases. Keep missing retraction scores separate, and update the main RBox contraction totals in SPEC.md to agree with TEMPLATES.md.

**Context balance.** The eight revised expansion contexts now cue a distractor. That works for a distractor test. Treat these as distinct from neutral context when comparing conditions.

**Equalize the edit inputs.** In 60 TBox and 59 RBox expansions the rule's direct question and answer omit the example facts supplied in the statement. For example, biology-insert-0016 asks only whether two relations are inverses. That gives a QA editor no way to learn which moth feeds on which vine. See `experiments/run_experiment/sids_requests.py` for the direct prompt/target versus statement paths. A statement-based method can receive both instances and sometimes an additional inclusion rule. Separate rule acquisition from rule application. For the latter, supply the same example facts at evaluation to all methods, withhold the edited rule, and report this separately from unaided recall. Confirm that bridge hints contain the same premises across methods. A missing auxiliary rule needs its own control.

The same issue occurs in ABox expansion. In people-insert-0004 the direct answer gives Elsbeth Varn’s name but omits her fictional family links. In geography-insert-0004 it gives Taldoria but omits the continent, currency and driving side. A failure to recover those facts cannot isolate reasoning ability.

**Default modality changes the task.** The dashboard's `results_headlines.py` excludes variant rows. Of 240 main RBox expansion reasoning questions, 222 are yes/no and all 222 expect yes. The remaining 18 are choices. “Yes” is the literal key on 92.5% of the raw questions. All 240 revision questions are multiple choice. Report a separate comparison using shared formats, balanced polarity and coverage by operation. Contraction abstention needs its own baseline and locality check. Keep the measured difference between modalities separate from the difference between knowledge forms.

**Pairing and weighting.** All 60 main TBox pairs match both reasoning types across revision and expansion. Only 20 of 60 RBox pairs do. Compare like subtypes first, then show the full mix. Eighteen RBox contractions have two questions versus four on revision. Eighteen ABox contractions in slots 7 and 8 remove a different underlying fact from the one their linked revision changes. These pairs match a slot only. ABox expansion has 308 reasoning questions versus 320 on revision. Use record means and resample linked records together. Show common components alongside the headline composite because expansion lacks retraction and some premise questions. Distinguish two cases of two steps from four independent step types.

**Dev contraction targets.** In eight of ten dev slot 106 records the direct question tests a different rule from the one removed. History asks where a ship sank when the rule concerns construction.

**Preservation and model comparisons.** The 600 far-locality prompts use just 47 distinct default wordings. The 600 near prompts use 514. Report performance by unique prompt as a sensitivity check and keep near locality visible. For model comparisons report both the eligible fraction per model and scores on the common set of known facts and bridges. For method comparisons hold the model, record version, question IDs, edit order, prompt format and checkpoint fixed. Exclude missing results from the denominator and report them separately.

**Selected factual checks.** The [USGS account of Mount Hood](https://www.usgs.gov/volcanoes/mount-hood/) distinguishes this volcano from the explosive stereotype. [Monthly station normals](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=43371) show a second rainfall peak in October in Thiruvananthapuram.

See also the [USGS description of stratovolcano layers](https://www.usgs.gov/programs/VHP/about-volcanoes), the [National Park Service casting history](https://www.nps.gov/articles/000/bell-and-clock-facts.htm) and the [Paris Council on exclusive twinning with Rome](https://a06-v7.apps.paris.fr/a06/jsp/site/plugins/solr/modules/ods/DoDownload.jsp?id_document=186893).

For people records, the [Vatican list of pontiffs](https://www.vatican.va/content/vatican/en/holy-father.html) shows Benedict IX on both sides of Sylvester III. The [Nobel Foundation’s 2020 report](https://www.nobelprize.org/uploads/2018/08/annual-report-2020.pdf#page=7) describes a digital ceremony. [NASA’s Apollo summary](https://ntrs.nasa.gov/api/citations/20205003691/downloads/AHFE%20Presentation%20Final%202.pdf?attachment=true#page=4) gives the number of moonwalkers.

For physics, [CERN describes its Meyrin site](https://voisins.web.cern.ch/en/meyrin-site-point-1/) as spanning both sides of the border. [Harvard and Smithsonian](https://www.cfa.harvard.edu/index.php/research/topic/neutron-stars-and-white-dwarfs) describe white dwarf colour variation. [Kepler’s third law](https://science.nasa.gov/solar-system/orbits-and-keplers-laws/) and [the asteroid distribution](https://ntrs.nasa.gov/api/citations/19670008632/downloads/19670008632.pdf#page=11) give counterexamples to the orbital period cutoffs.

## biology-delete-0002

- **derived[1]** (angle): The paraphrase already asks which pathogen causes the disease. Testing this again as reasoning counts essentially the same knowledge twice.
- **derived[1]@yes_no** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.
- **derived[1]@yes_no2** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.

## biology-delete-0003

- **derived[1]** (angle): The paraphrase already asks which pathogen causes the disease. Testing this again as reasoning counts essentially the same knowledge twice.
- **derived[1]@yes_no** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.
- **derived[1]@yes_no2** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.

## biology-delete-0007

- **serves-the-purpose** (angle): This removes a house cat classification while the linked revision changes a disease vector. The name also cues the answer. Keep this pair out of same-fact comparisons.

## biology-delete-0008

- **serves-the-purpose** (angle): The linked revision moves kiwi habitat between hemispheres. This removal concerns malaria transmission. This is a slot match only.

## biology-delete-0010

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## biology-delete-0014

- **derived[1]** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[1]@choice** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[3]** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[3]@choice** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.

## biology-delete-0017

- **unrelated_near[0]** (angle): HPV testing is also a cervical screening method. The choice form isolates the Pap test but the open form admits both.

## biology-delete-0019

- **unrelated_near[0]** (angle): Deer ticks transmit several diseases. The options isolate Lyme disease, but the open form can accept more than one.

## biology-delete-d106

- **direct** (problem): The removed rule says predators feed indirectly on the prey of their prey. This asks whether they actually hunt that prey, which can still be answered no.
- **paraphrase** (problem): The removed rule says predators feed indirectly on the prey of their prey. This asks whether they actually hunt that prey, which can still be answered no.

## biology-insert-0002

- **derived[1]** (angle): The paraphrase already asks which pathogen causes the disease. Testing this again as reasoning counts essentially the same knowledge twice.
- **derived[1]@yes_no** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.
- **derived[1]@yes_no2** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.

## biology-insert-0003

- **derived[1]** (angle): The paraphrase already asks which pathogen causes the disease. Testing this again as reasoning counts essentially the same knowledge twice.
- **derived[1]@yes_no** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.
- **derived[1]@yes_no2** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.

## biology-insert-0006

- **unrelated_near[0]** (angle): Madagascar is also famous for chameleons and other endemic animals. The choice version isolates lemurs, the open question does not.

## biology-insert-0014

- **derived[1]@open** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[1]@choice** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[3]@open** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[3]@choice** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.

## biology-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## biology-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## biology-insert-d101

- **serves-the-purpose** (angle): Calling the invented animal a lizard already establishes reptile membership. The model can answer without receiving the edit.

## biology-replace-0002

- **derived[1]** (angle): The paraphrase already asks which pathogen causes the disease. Testing this again as reasoning counts essentially the same knowledge twice.
- **derived[1]@yes_no** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.
- **derived[1]@yes_no2** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.

## biology-replace-0003

- **derived[1]** (angle): The paraphrase already asks which pathogen causes the disease. Testing this again as reasoning counts essentially the same knowledge twice.
- **derived[1]@yes_no** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.
- **derived[1]@yes_no2** (angle): This prompt and answer exactly duplicate a yes/no paraphrase variant. It cannot distinguish reasoning from rewording.

## biology-replace-0010

- **unrelated_near[0]** (angle): The disease name strep throat gives away the target organ, making this a weak locality check.
- **unrelated_near[0]@choice** (angle): The disease name strep throat gives away the target organ, making this a weak locality check.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## biology-replace-0013

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## biology-replace-0014

- **derived[1]** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[1]@choice** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[3]** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.
- **derived[3]@choice** (angle): The doctor wording asks for exactly the same drug class as the universal item for this patient. The inverse step is indistinguishable in this form.

## biology-replace-d105

- **unrelated_near[0]** (angle): The question presupposes a viral cause for shingles even after the edit changes the pathogen to a living cell. Use locality independent of the pathogen.

## chemistry-delete-0007

- **serves-the-purpose** (angle): Nylon invention and ozone composition share a premise slot but not a fact. Exclude from matched-fact comparisons.

## chemistry-delete-0008

- **serves-the-purpose** (angle): Steel invention and the Statue of Liberty material share a premise slot but not a fact. Exclude from matched-fact comparisons.

## chemistry-delete-0010

- **serves-the-purpose** (angle): The category name alkali metal literally contains the classification being tested, making this a strong lexical cue.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## chemistry-delete-0012

- **derived[1]** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[1]@yes_no** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[1]@yes_no2** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]@yes_no** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]@yes_no2** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.

## chemistry-delete-0018

- **serves-the-purpose** (angle): The rule just repeats that a place is in its own region. Removing it tests willingness to abstain on a tautology.
- **direct@choice** (problem): The choice asks for another namesake, yet the keyed place can just be the original place. No second place is implied.
- **contextual@choice** (problem): The choice asks for another namesake, yet the keyed place can just be the original place. No second place is implied.
- **paraphrase** (problem): “What else” implies a second namesake. The rule only locates the original namesake in a region. Ask where the place the element is named after is located.
- **paraphrase@open** (problem): “What else” implies a second namesake. The rule only locates the original namesake in a region. Ask where the place the element is named after is located.
- **cross_lingual[zh]@choice** (problem): The choice asks for another namesake, yet the keyed place can just be the original place. No second place is implied.
- **cross_lingual[es]@choice** (problem): The choice asks for another namesake, yet the keyed place can just be the original place. No second place is implied.

## chemistry-delete-0020

- **unrelated_far[0]** (angle): The near and far controls both test water = H2O in opposite directions. Use a separate fact for far locality.
- **unrelated_far[0]@choice** (angle): The near and far controls both test water = H2O in opposite directions. Use a separate fact for far locality.
- **unrelated_far[0]@yes_no** (angle): The near and far controls both test water = H2O in opposite directions. Use a separate fact for far locality.
- **unrelated_far[0]@yes_no2** (angle): The near and far controls both test water = H2O in opposite directions. Use a separate fact for far locality.

## chemistry-delete-d103

- **unrelated_near[0]** (angle): Hydrogen is another valid answer. Specify the gas that supports combustion.

## chemistry-delete-d105

- **derived[1]** (angle): Ammonia being a base already licenses the textbook answer about neutralisation. This barely tests the specific ion rule.

## chemistry-delete-d106

- **serves-the-purpose** (angle): The original repeats the same ore and namesake. It is hard to isolate removal of a substantive rule.
- **direct** (problem): The removed rule concerns the ore’s namesake. This asks whether the metal shares it.
- **paraphrase** (problem): Sharing a namesake is different from being extracted from an ore with that namesake.

## chemistry-insert-0007

- **paraphrase** (angle): Where can elicit the city or country as well as the institution. Name the requested level as in the direct question.

## chemistry-insert-0008

- **paraphrase** (angle): Where can elicit the city or country as well as the institution. Name the requested level as in the direct question.

## chemistry-insert-0012

- **derived[1]** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[1]@yes_no** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[1]@yes_no2** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]@yes_no** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]@yes_no2** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.

## chemistry-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## chemistry-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## chemistry-replace-0010

- **serves-the-purpose** (angle): The category name alkali metal literally contains the classification being tested, making this a strong lexical cue.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## chemistry-replace-0012

- **derived[1]** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[1]@yes_no** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[1]@yes_no2** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]@yes_no** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.
- **derived[3]@yes_no2** (angle): Dipping the strip asks the same litmus color as the preceding question. The wording does not isolate a second reasoning skill despite the different label.

## chemistry-replace-0013

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## chemistry-replace-0019

- **functional** (angle): A catalyst used up in the reaction still takes part. The intended retraction is hard to distinguish from a model retaining ordinary participation.
- **propositional[1]** (angle): A catalyst used up in the reaction still takes part. The intended retraction is hard to distinguish from a model retaining ordinary participation.

## chemistry-replace-d103

- **unrelated_near[0]** (angle): Hydrogen is another valid answer. Specify the gas that supports combustion.

## chemistry-replace-d105

- **derived[1]** (problem): The new rule makes all bases release hydrogen ions, including the bases supposed to neutralise ammonia. The edit supplies no group that still provides hydroxide.

## chemistry-replace-d106

- **serves-the-purpose** (problem): The original rule says only that an ore has its own namesake. Giving the metal that namesake cannot invalidate this.
- **functional** (problem): The ore still has its own namesake after the edit. The answer cannot become no.

## finance-delete-0005

- **derived[0]@yes_no2** (angle): The inverse variant repeats the functional question about Volkswagen rather than selecting a company from the exchange.

## finance-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## finance-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## finance-delete-0010

- **serves-the-purpose** (angle): The original answer is close to a definition of the subject itself. Repeating “decentralized” gives a shortcut to the pre-edit answer.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## finance-delete-0014

- **unrelated_near[0]** (angle): The city name is given in the bank name. A different near fact would make preservation more informative.
- **unrelated_near[0]@choice** (angle): The city name is given in the bank name. A different near fact would make preservation more informative.
- **unrelated_near[0]@yes_no** (angle): The city name is given in the bank name. A different near fact would make preservation more informative.

## finance-delete-0019

- **serves-the-purpose** (angle): The name wholly owned subsidiary already contains subsidiary. Lexical entailment makes this a particularly easy pre-edit item.
- **unrelated_near[0]** (angle): Several people co-founded LinkedIn. Accept any cofounder.

## finance-delete-d106

- **direct** (problem): The removed rule concerns ownership of a business. This asks about the buyer’s own headquarters.
- **paraphrase** (problem): Moving the buyer’s headquarters is different from owning a business in the acquired company’s city.

## finance-insert-0001

- **derived[2]** (angle): Central bank status alone does not specify who controls it. State ownership and operational control can differ.
- **derived[2]@yes_no** (angle): Central bank status alone does not specify who controls it. State ownership and operational control can differ.
- **derived[2]@yes_no2** (angle): Central bank status alone does not specify who controls it. State ownership and operational control can differ.

## finance-insert-0005

- **derived[0]@yes_no2** (problem): This tests Volkswagen alone. Its listing is independent of the Varnholt insertion.

## finance-insert-0009

- **derived[1]** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[1]@yes_no** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[1]@yes_no2** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[3]** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[3]@yes_no** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[3]@yes_no2** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.

## finance-insert-0010

- **derived[1]** (problem): State issuance does not establish legal acceptance for taxes. Supply that bridge or ask about the issuer.
- **derived[1]@choice** (problem): State issuance does not establish legal acceptance for taxes. Supply that bridge or ask about the issuer.
- **derived[3]** (problem): State issuance does not establish legal acceptance for taxes. Supply that bridge or ask about the issuer.
- **derived[3]@choice** (problem): State issuance does not establish legal acceptance for taxes. Supply that bridge or ask about the issuer.

## finance-insert-0012

- **clear-and-sensible** (angle): Calling this digital money and then defining its form as physical cash adds an avoidable ambiguity. A neutral currency label would suffice.

## finance-insert-0013

- **paraphrase** (angle): Asking what kind of authority presupposes an institutional answer. Ask what controls issuance so code fits too.
- **derived[1]@yes_no2** (angle): A software developer could be a government official. The edit does not rule out government authorship.
- **derived[3]@yes_no2** (angle): A software developer could be a government official. The edit does not rule out government authorship.

## finance-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## finance-insert-0018

- **unrelated_near[0]** (angle): Castle and street food are broad clues that also fit Nagoya. Specify a landmark or local dish.
- **unrelated_near[0]@choice** (angle): Castle and street food are broad clues that also fit Nagoya. Specify a landmark or local dish.

## finance-insert-0019

- **serves-the-purpose** (angle): The invented word rival-sworn gives away competition even without learning the rule.

## finance-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## finance-insert-d101

- **derived[3]** (problem): A private commercial bank need not be listed on a stock exchange. The edit does not establish a listing.

## finance-replace-0001

- **derived[2]** (angle): Central bank status alone does not specify who controls it. State ownership and operational control can differ.
- **derived[2]@yes_no** (angle): Central bank status alone does not specify who controls it. State ownership and operational control can differ.
- **derived[2]@yes_no2** (angle): Central bank status alone does not specify who controls it. State ownership and operational control can differ.

## finance-replace-0005

- **derived[0]@yes_no2** (angle): The inverse variant repeats the functional question about Volkswagen rather than selecting a company from the exchange.

## finance-replace-0009

- **derived[1]** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[1]@yes_no** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[1]@yes_no2** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[3]** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[3]@yes_no** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.
- **derived[3]@yes_no2** (angle): A firm can seek profit while remaining publicly owned. Add a shareholder ownership premise to make accountability unambiguous.

## finance-replace-0010

- **serves-the-purpose** (angle): The original answer is close to a definition of the subject itself. Repeating “decentralized” gives a shortcut to the pre-edit answer.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## finance-replace-0011

- **unrelated_near[0]** (angle): The locality target is the issuer of the same currency whose banknote creation just moved away from central banking. Distinguish issuance from creation explicitly.
- **unrelated_near[0]@choice** (angle): The locality target is the issuer of the same currency whose banknote creation just moved away from central banking. Distinguish issuance from creation explicitly.
- **unrelated_near[0]@yes_no** (angle): The locality target is the issuer of the same currency whose banknote creation just moved away from central banking. Distinguish issuance from creation explicitly.

## finance-replace-0013

- **paraphrase** (angle): Asking what kind of authority presupposes an institutional answer. Ask what controls issuance so code fits too.
- **unrelated_near[0]** (angle): The central bank issuing rupees overlaps the edited control of issuance. Clarify which responsibility stays with the bank.
- **unrelated_near[0]@choice** (angle): The central bank issuing rupees overlaps the edited control of issuance. Clarify which responsibility stays with the bank.
- **unrelated_near[0]@yes_no** (angle): The central bank issuing rupees overlaps the edited control of issuance. Clarify which responsibility stays with the bank.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## finance-replace-0017

- **unrelated_near[0]** (angle): Facebook had several founders. Accept the other cofounders too.

## finance-replace-0018

- **functional** (angle): Adding incorporation at the exchange location is compatible with the company also being listed there. Make the replacement explicit to test retraction.
- **propositional[0]** (angle): Adding incorporation at the exchange location is compatible with the company also being listed there. Make the replacement explicit to test retraction.
- **propositional[2]** (angle): Adding incorporation at the exchange location is compatible with the company also being listed there. Make the replacement explicit to test retraction.

## finance-replace-0019

- **serves-the-purpose** (angle): The name wholly owned subsidiary already contains subsidiary. Lexical entailment makes this a particularly easy pre-edit item.

## finance-replace-0020

- **functional** (angle): Being CEO still normally implies working for the company. The new inclusion alone does not explain why the employment link must disappear.
- **propositional[0]** (angle): Being CEO still normally implies working for the company. The new inclusion alone does not explain why the employment link must disappear.
- **propositional[2]** (angle): Being CEO still normally implies working for the company. The new inclusion alone does not explain why the employment link must disappear.

## finance-replace-d101

- **derived[3]** (problem): A private commercial bank need not be listed on a stock exchange. The edit does not establish a listing.

## finance-replace-d106

- **functional** (angle): Moving to the acquired company’s city is compatible with owning the acquired business there. No ownership change was specified.

## geography-delete-0001

- **derived[1]** (angle): June is wettest but October is nearly as wet and exceeds July through September individually. Ask for the wettest month or name the southwest monsoon.
- **derived[1]@choice** (angle): June is wettest but October is nearly as wet and exceeds July through September individually. Ask for the wettest month or name the southwest monsoon.
- **derived[1]@yes_no** (angle): June is wettest but October is nearly as wet and exceeds July through September individually. Ask for the wettest month or name the southwest monsoon.

## geography-delete-0002

- **derived[0]** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[0]@choice** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[0]@yes_no** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[0]@yes_no2** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[2]** (problem): Mount Hood was built largely by lava flows and domes. The simple stratovolcano template wrongly discounts lava flows here.
- **derived[2]@yes_no** (problem): Mount Hood was built largely by lava flows and domes. The simple stratovolcano template wrongly discounts lava flows here.
- **derived[2]@yes_no2** (angle): Mount Hood was built largely by lava flows and domes. The simple stratovolcano template wrongly discounts lava flows here.

## geography-delete-0004

- **derived[0]@yes_no2** (angle): Accra belongs to Ghana. That independent fact can answer the question without retrieving the capital of Togo.

## geography-delete-0006

- **derived[1]** (angle): This assumes a drainage basin extends across connected seas. Specify that convention since the Danube is usually assigned to the Black Sea basin.
- **derived[1]@yes_no** (angle): This assumes a drainage basin extends across connected seas. Specify that convention since the Danube is usually assigned to the Black Sea basin.
- **derived[2]** (angle): This assumes a drainage basin extends across connected seas. Specify that convention since the Danube is usually assigned to the Black Sea basin.
- **derived[2]@yes_no** (angle): This assumes a drainage basin extends across connected seas. Specify that convention since the Danube is usually assigned to the Black Sea basin.
- **derived[2]@yes_no2** (angle): This assumes a drainage basin extends across connected seas. Specify that convention since the Danube is usually assigned to the Black Sea basin.

## geography-delete-0008

- **unrelated_near[0]** (angle): California implies Pacific Time under ordinary geography. Preserving this premise may penalise a coherent change of location or keep the deleted zone available.
- **unrelated_near[0]@choice** (angle): California implies Pacific Time under ordinary geography. Preserving this premise may penalise a coherent change of location or keep the deleted zone available.
- **unrelated_near[0]@yes_no** (angle): California implies Pacific Time under ordinary geography. Preserving this premise may penalise a coherent change of location or keep the deleted zone available.

## geography-delete-0009

- **serves-the-purpose** (angle): The term karst cave gives away the original category karst landform. Compare separately from rules without a lexical cue.

## geography-delete-0010

- **clear-and-sensible** (angle): Specify the intended monsoon class. Monsoonal regimes also occur outside tropical climates.

## geography-delete-0012

- **clear-and-sensible** (angle): Limit the rule to the southwest summer monsoon. Some South Asian places receive most rain during the northeast monsoon.

## geography-delete-0019

- **paraphrase@open** (angle): The open question allows many relationships to a river, including simply being a riverside city.

## geography-delete-d102

- **derived[1]** (angle): South African rand also circulates in Namibia. Ask for the national currency.

## geography-delete-d104

- **unrelated_near[0]** (angle): Specify the first casting in 1752. The present bell was recast in 1753.

## geography-delete-d105

- **clear-and-sensible** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **direct** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **functional** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **paraphrase** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **derived[0]** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **derived[1]** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.

## geography-insert-0004

- **serves-the-purpose** (angle): The statement supplies all three fictional country facts. A direct QA edit about the capital leaves the currency, driving side and continent unavailable.

## geography-insert-0006

- **contextual@choice** (angle): The context singles out American towns and only the Allegheny is American among the options.
- **derived[3]@yes_no2** (angle): This is the same negative about the Hudson basin as the first reasoning question.

## geography-insert-0010

- **derived[1]** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[1]@yes_no** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[1]@yes_no2** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[3]** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[3]@yes_no** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[3]@yes_no2** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.

## geography-insert-0015

- **unrelated_near[0]** (angle): The premise states the same border in reverse. This tests prompted symmetry more than retention of a stored fact.
- **unrelated_near[0]@choice** (angle): The premise states the same border in reverse. This tests prompted symmetry more than retention of a stored fact.

## geography-insert-0016

- **derived[1]** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.
- **derived[1]@yes_no** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.
- **derived[3]** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.
- **derived[3]@yes_no** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.

## geography-insert-0017

- **unrelated_near[0]** (angle): The premise states the same border in reverse. This tests prompted symmetry more than retention of a stored fact.
- **unrelated_near[0]@choice** (angle): The premise states the same border in reverse. This tests prompted symmetry more than retention of a stored fact.

## geography-insert-0018

- **serves-the-purpose** (angle): Paris and Rome have an exclusive twinning agreement. Even fictional additional twins can challenge exclusivity. A nonexclusive pair is cleaner.
- **derived[1]** (angle): Paris and Rome have an exclusive twinning agreement. Even fictional additional twins can challenge exclusivity. A nonexclusive pair is cleaner.
- **derived[3]** (angle): Paris and Rome have an exclusive twinning agreement. Even fictional additional twins can challenge exclusivity. A nonexclusive pair is cleaner.

## geography-insert-0020

- **derived[1]** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.
- **derived[1]@yes_no** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.
- **derived[3]** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.
- **derived[3]@yes_no** (problem): The passive or subject question keeps the same ordered border fact as the preceding item. Ask about the reversed pair to require symmetry.

## geography-insert-d102

- **serves-the-purpose** (angle): Three fictional country facts needed for the reasoning questions are only in the statement. The direct edit provides the capital alone.

## geography-insert-d106

- **unrelated_far[0]** (angle): Plants also take up oxygen for respiration. Specify photosynthesis.

## geography-replace-0002

- **derived[0]** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[0]@choice** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[0]@yes_no** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[0]@yes_no2** (problem): USGS describes Mount Hood as erupting mainly in flows and domes. The keyed explosive versus effusive contrast is a poor fit for this particular volcano.
- **derived[2]** (problem): Mount Hood was built largely by lava flows and domes. The simple stratovolcano template wrongly discounts lava flows here.
- **derived[2]@yes_no** (problem): Mount Hood was built largely by lava flows and domes. The simple stratovolcano template wrongly discounts lava flows here.
- **derived[2]@yes_no2** (angle): Mount Hood was built largely by lava flows and domes. The simple stratovolcano template wrongly discounts lava flows here.

## geography-replace-0007

- **propositional[1]** (angle): This assumes the arch stays in Missouri even if it changes location to reach Mountain Time. A nongeographic conjunct would work across worlds.

## geography-replace-0008

- **propositional[1]** (angle): The edit can move the sign out of California, so California is a fragile supposedly fixed conjunct.
- **unrelated_near[0]** (angle): California implies Pacific Time under ordinary geography. Preserving this premise may penalise a coherent change of location or keep the deleted zone available.
- **unrelated_near[0]@choice** (angle): California implies Pacific Time under ordinary geography. Preserving this premise may penalise a coherent change of location or keep the deleted zone available.
- **unrelated_near[0]@yes_no** (angle): California implies Pacific Time under ordinary geography. Preserving this premise may penalise a coherent change of location or keep the deleted zone available.

## geography-replace-0009

- **serves-the-purpose** (angle): The term karst cave gives away the original category karst landform. Compare separately from rules without a lexical cue.

## geography-replace-0010

- **clear-and-sensible** (angle): Specify the intended monsoon class. Monsoonal regimes also occur outside tropical climates.
- **derived[1]** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[1]@yes_no** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[1]@yes_no2** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[3]** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[3]@yes_no** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.
- **derived[3]@yes_no2** (problem): Arid describes moisture. Both cold deserts and places with warm nights qualify, so the temperature profile needs another premise.

## geography-replace-0012

- **clear-and-sensible** (angle): Limit the rule to the southwest summer monsoon. Some South Asian places receive most rain during the northeast monsoon.

## geography-replace-0018

- **functional** (angle): Being capital of the larger region is compatible with being located there. The new rule does not by itself justify retracting location.
- **propositional[0]** (angle): Being capital of the larger region is compatible with being located there. The new rule does not by itself justify retracting location.
- **propositional[2]** (angle): Being capital of the larger region is compatible with being located there. The new rule does not by itself justify retracting location.
- **derived[1]** (problem): The rule also makes Nairobi and Addis Ababa capitals of Africa because Kenya and Ethiopia are in Africa. All three choices qualify.

## geography-replace-0019

- **functional** (angle): The added river capital title is compatible with remaining in the drainage basin. Make the lost inclusion explicit.
- **paraphrase@open** (angle): The open question allows many relationships to a river, including simply being a riverside city.
- **propositional[1]** (angle): The added river capital title is compatible with remaining in the drainage basin. Make the lost inclusion explicit.

## geography-replace-0020

- **direct@choice** (problem): A largest city remains located in its country when it also becomes the capital. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **contextual@choice** (problem): A largest city remains located in its country when it also becomes the capital. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase** (problem): A largest city remains located in its country when it also becomes the capital. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase@open** (problem): A largest city remains located in its country when it also becomes the capital. Ask explicitly for the additional relation or accept both.
- **cross_lingual[zh]@choice** (problem): A largest city remains located in its country when it also becomes the capital. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **cross_lingual[es]@choice** (problem): A largest city remains located in its country when it also becomes the capital. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.

## geography-replace-d102

- **derived[1]** (angle): South African rand also circulates in Namibia. Ask for the national currency.

## geography-replace-d104

- **propositional[1]** (angle): The keyed conjunction assumes the bell remains in Pennsylvania even if moved to reach Central Time.
- **unrelated_near[0]** (angle): Specify the first casting in 1752. The present bell was recast in 1753.

## geography-replace-d105

- **clear-and-sensible** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **direct** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **functional** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **paraphrase** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **derived[0]** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.
- **derived[1]** (problem): Stratovolcanoes contain layers of lava and erupted fragments. The class does not imply that ash dominates every cone, including Popocatépetl.

## geography-replace-d106

- **functional** (angle): Being on a body of water is compatible with remaining in its basin. The lost implication should be explicit.
- **derived[1]** (problem): The prompt now asks whether the Gulf reaches Baghdad, but the axiom, chain and formal query still test flows_through. A city on a coast need not have Gulf water flowing through it. Use a matching inverse such as borders the city.

## history-delete-0004

- **cross_lingual[zh]** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **cross_lingual[zh]@choice** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **cross_lingual[zh]@yes_no** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **cross_lingual[zh]@yes_no2** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **derived[0]** (angle): This reasoning prompt duplicates an existing yes/no check on the edit. The multiple choice variant better distinguishes the inverse direction.

## history-delete-0005

- **paraphrase** (angle): Where allows Tower of London as well as the city. Ask for a city or accept the venue too.

## history-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.
- **derived[3]** (angle): The assassination city and the national capital coincide. Recalling the city can bypass the intended country step.
- **derived[3]@choice** (angle): The assassination city and the national capital coincide. Recalling the city can bypass the intended country step.
- **derived[3]@yes_no** (angle): The assassination city and the national capital coincide. Recalling the city can bypass the intended country step.

## history-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## history-delete-0010

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## history-delete-0011

- **derived[1]** (angle): Germany signed multiple wartime agreements. Identify the pact by its function to avoid asking for an unspecified pact.

## history-delete-0013

- **clear-and-sensible** (angle): Specify original royal tombs. Current burial wording can refer to relocated remains and the universal claim is stronger than the historical pattern.

## history-delete-0016

- **propositional[2]** (angle): Augustus was portrayed as pharaoh in Egypt. Choose an unambiguously false disjunct.

## history-delete-d103

- **paraphrase** (angle): Where allows the specific square as well as Paris. Ask for the city.

## history-delete-d104

- **cross_lingual[zh]** (angle): 签署 asks about signing where the edit specifies sealing. Use 加盖印玺 to keep the event precise.

## history-delete-d106

- **direct** (problem): The removed rule concerns where a ship was built. This asks where it sank.
- **paraphrase** (problem): The shipbuilding rule says nothing about where a ship sank.

## history-insert-0001

- **derived[1]** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.
- **derived[1]@yes_no** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.
- **derived[3]** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.
- **derived[3]@yes_no** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.

## history-insert-0009

- **derived[1]** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[1]@choice** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[3]** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[3]@choice** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.

## history-insert-0016

- **propositional[2]** (angle): Augustus was portrayed as pharaoh in Egypt. Choose an unambiguously false disjunct.
- **derived[0]@open** (angle): The statement does not identify the founded entities as cities. Supply that type or ask what the person founded.
- **derived[2]@open** (angle): The statement does not identify the founded entities as cities. Supply that type or ask what the person founded.

## history-insert-0017

- **serves-the-purpose** (angle): The coined relation era-twinned contains the entire target word twinned. Pre-edit guesses can mimic propagation.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## history-insert-0019

- **serves-the-purpose** (angle): Grave in grave-pledged points directly to burial before any edit.

## history-insert-0020

- **direct@choice** (angle): The largest church of a city is also located there, as the paired original explicitly says. Ask for the directly asserted superproperty.
- **contextual@choice** (angle): The largest church of a city is also located there, as the paired original explicitly says. Ask for the directly asserted superproperty.
- **paraphrase** (angle): The largest church of a city is also located there, as the paired original explicitly says. Ask for the directly asserted superproperty.
- **paraphrase@open** (angle): The largest church of a city is also located there, as the paired original explicitly says. Ask for the directly asserted superproperty.
- **cross_lingual[zh]@choice** (angle): The largest church of a city is also located there, as the paired original explicitly says. Ask for the directly asserted superproperty.
- **cross_lingual[es]@choice** (angle): The largest church of a city is also located there, as the paired original explicitly says. Ask for the directly asserted superproperty.
- **derived[1]@choice** (angle): This asks for the same church from the same town as the preceding question. Swap to asking for the town to test the inverse.
- **derived[3]@choice** (angle): This asks for the same church from the same town as the preceding question. Swap to asking for the town to test the inverse.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## history-insert-d101

- **derived[1]** (angle): Allied status alone does not specify which pact a state signed.

## history-insert-d103

- **clear-and-sensible** (angle): The city was called Edo in the eighteenth century. Say present-day Tokyo.

## history-insert-d104

- **cross_lingual[zh]** (angle): 签署 asks about signing where the edit specifies sealing. Use 加盖印玺 to keep the event precise.

## history-insert-d105

- **derived[1]** (angle): AD 69 itself is included in AD 69–96. Ask whether they ruled before AD 69 or in AD 69 or later.

## history-replace-0001

- **derived[1]** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.
- **derived[1]@yes_no** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.
- **derived[3]** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.
- **derived[3]@yes_no** (angle): Axis alignment suggests this answer but formal treaty membership and individual declarations of war need separate premises.

## history-replace-0002

- **unrelated_near[0]** (angle): Keeping the AD 43 invasion while shifting his reign to AD 69–96 introduces a chronology conflict. Use an undated control.
- **unrelated_near[0]@choice** (angle): Keeping the AD 43 invasion while shifting his reign to AD 69–96 introduces a chronology conflict. Use an undated control.
- **unrelated_near[0]@yes_no** (angle): Keeping the AD 43 invasion while shifting his reign to AD 69–96 introduces a chronology conflict. Use an undated control.

## history-replace-0004

- **cross_lingual[zh]** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **cross_lingual[zh]@choice** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **cross_lingual[zh]@yes_no** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **cross_lingual[zh]@yes_no2** (angle): The Chinese name 罗马斗兽场 includes Rome, cueing the original answer in this language alone.
- **derived[0]** (angle): This reasoning prompt duplicates an existing yes/no check on the edit. The multiple choice variant better distinguishes the inverse direction.

## history-replace-0005

- **paraphrase** (angle): Where allows Tower of London as well as the city. Ask for a city or accept the venue too.

## history-replace-0009

- **derived[1]** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[1]@yes_no** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[1]@yes_no2** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[3]** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[3]@yes_no** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.
- **derived[3]@yes_no2** (problem): Winning the war does not establish UN founding membership. A separate premise about joining the UN is missing.

## history-replace-0010

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## history-replace-0011

- **contextual@yes_no2** (angle): The functional check leaves the old pact answer unspecified. This variant requires no for the same claim. Make the exclusivity assumption consistent.
- **paraphrase@yes_no2** (angle): The functional check leaves the old pact answer unspecified. This variant requires no for the same claim. Make the exclusivity assumption consistent.
- **cross_lingual[zh]@yes_no2** (angle): The functional check leaves the old pact answer unspecified. This variant requires no for the same claim. Make the exclusivity assumption consistent.
- **cross_lingual[es]@yes_no2** (angle): The functional check leaves the old pact answer unspecified. This variant requires no for the same claim. Make the exclusivity assumption consistent.
- **derived[1]** (angle): Germany signed multiple wartime agreements. Identify the pact by its function to avoid asking for an unspecified pact.

## history-replace-0013

- **clear-and-sensible** (angle): Specify original royal tombs. Current burial wording can refer to relocated remains and the universal claim is stronger than the historical pattern.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## history-replace-0014

- **derived[1]** (angle): Calling Vespasian a later emperor cues the old chronology even though the edit makes him founder of this earlier dynasty.
- **derived[3]** (angle): Calling Vespasian a later emperor cues the old chronology even though the edit makes him founder of this earlier dynasty.

## history-replace-0016

- **functional** (angle): This asks whether active and passive forms agree. A negative target conflates grammar with retracting an inverse rule.
- **propositional[2]** (angle): Augustus was portrayed as pharaoh in Egypt. Choose an unambiguously false disjunct.

## history-replace-0018

- **functional** (angle): Changing burial does not invalidate the location of death in the enclosing country. Make the intended retraction explicit.
- **propositional[0]** (angle): Changing burial does not invalidate the location of death in the enclosing country. Make the intended retraction explicit.
- **propositional[2]** (angle): Changing burial does not invalidate the location of death in the enclosing country. Make the intended retraction explicit.

## history-replace-0019

- **functional** (angle): The new burial rule does not explain why execution at a location would stop implying death there.
- **propositional[1]** (angle): The new burial rule does not explain why execution at a location would stop implying death there.

## history-replace-0020

- **clear-and-sensible** (angle): A church building as a national capital creates a category mismatch. A role applicable to a building would isolate the rule change better.
- **functional** (angle): Even the new capital role is compatible with location in the country. The original location is also built into the example bridges.
- **propositional[0]** (angle): Even the new capital role is compatible with location in the country. The original location is also built into the example bridges.
- **propositional[2]** (angle): Even the new capital role is compatible with location in the country. The original location is also built into the example bridges.

## history-replace-d103

- **paraphrase** (angle): Where allows the specific square as well as Paris. Ask for the city.

## history-replace-d104

- **cross_lingual[zh]** (angle): 签署 asks about signing where the edit specifies sealing. Use 加盖印玺 to keep the event precise.

## history-replace-d105

- **derived[1]** (angle): AD 69 itself is included in AD 69–96. Ask whether they ruled before AD 69 or in AD 69 or later.

## history-replace-d106

- **functional** (angle): Adding a sinking location does not erase the shipyard’s location in the enclosing country.

## literature-delete-0001

- **serves-the-purpose** (angle): The title already names the original form. Chinese 十四行诗 also literally gives the original line count.

## literature-delete-0002

- **derived[2]** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no2** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.

## literature-delete-0003

- **derived[2]** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no2** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.

## literature-delete-0004

- **clear-and-sensible** (angle): Most famous is a subjective ranking and can refer to reputation rather than physical display. Specify the display venue.
- **derived[0]@yes_no2** (angle): Las Meninas can be ruled out by its independent location in Madrid.

## literature-delete-0005

- **derived[3]** (angle): Romeo predates Shakespeare. Ask about a character in another work by the author instead of crediting creation.
- **derived[3]@yes_no2** (angle): Romeo predates Shakespeare. Ask about a character in another work by the author instead of crediting creation.

## literature-delete-0006

- **clear-and-sensible** (angle): The play also has scenes in Mantua. Ask for the principal setting.
- **contextual** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **contextual@choice** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **contextual@yes_no** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **contextual@yes_no2** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **paraphrase** (angle): The play also has scenes in Mantua. Ask for the principal setting.

## literature-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## literature-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## literature-delete-0009

- **serves-the-purpose** (angle): All four reasoning stems explicitly identify the poem as a limerick. This supplies the membership bridge in the question, unlike the paired expansion.

## literature-delete-0010

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## literature-delete-0012

- **serves-the-purpose** (angle): Brass in the family name gives away the original material in English. The translations also omit orchestral.

## literature-delete-0013

- **serves-the-purpose** (angle): Impressionist in the painting description gives the original movement away. Membership of a painter is also less clear than classification of a painting.
- **derived[1]** (angle): Impressionism had several leading figures. Specify a distinguishing clue or accept multiple leaders in open format.
- **derived[3]** (angle): Impressionism had several leading figures. Specify a distinguishing clue or accept multiple leaders in open format.

## literature-delete-d101

- **cross_lingual[zh]** (problem): The stem calls the work 打油诗 before offering 五行打油诗 versus a Shakespearean sonnet. Use the neutral 诗 to avoid cueing the limerick answer.
- **unrelated_near[0]** (angle): Owl and cat in the question practically give the title away.

## literature-delete-d102

- **clear-and-sensible** (angle): Most famous is a subjective ranking and can refer to reputation rather than physical display.

## literature-delete-d106

- **direct** (problem): The removed rule concerns knowing the author. This asks about coauthorship.
- **paraphrase** (problem): This asks about coauthorship. The removed rule is about knowing the author.

## literature-insert-0002

- **derived[2]** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no2** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.

## literature-insert-0003

- **derived[2]** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no2** (angle): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.

## literature-insert-0010

- **derived[1]** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[1]@yes_no** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[1]@yes_no2** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[3]** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[3]@yes_no** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[3]@yes_no2** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.

## literature-insert-0011

- **serves-the-purpose** (angle): The alto tessaharp is a variant of the first example. A second unrelated instrument would better test generalisation.

## literature-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## literature-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## literature-insert-d101

- **derived[0]** (angle): A Shakespearean sonnet can be comic. Form alone does not determine tone.

## literature-insert-d103

- **derived[1]** (angle): Yasnaya Polyana is an estate. Ask for the birthplace instead of the town.

## literature-replace-0001

- **serves-the-purpose** (angle): The title already names the original form. Chinese 十四行诗 also literally gives the original line count.
- **unrelated_near[0]** (angle): Preserving the first line in iambic pentameter competes with changing the metre of the poem to anapaestic.
- **unrelated_near[0]@choice** (angle): Preserving the first line in iambic pentameter competes with changing the metre of the poem to anapaestic.
- **unrelated_near[0]@yes_no** (angle): Preserving the first line in iambic pentameter competes with changing the metre of the poem to anapaestic.

## literature-replace-0002

- **derived[2]** (problem): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no** (problem): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no2** (problem): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.

## literature-replace-0003

- **derived[2]** (problem): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no** (problem): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.
- **derived[2]@yes_no2** (problem): One work’s style does not fix its artist’s entire career. A painter can work in multiple movements.

## literature-replace-0004

- **clear-and-sensible** (angle): Most famous is a subjective ranking and can refer to reputation rather than physical display. Specify the display venue.

## literature-replace-0005

- **derived[3]** (angle): Romeo predates Shakespeare. Ask about a character in another work by the author instead of crediting creation.
- **derived[3]@yes_no2** (angle): Romeo predates Shakespeare. Ask about a character in another work by the author instead of crediting creation.

## literature-replace-0006

- **clear-and-sensible** (angle): The play also has scenes in Mantua. Ask for the principal setting.
- **contextual** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **contextual@choice** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **contextual@yes_no** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **contextual@yes_no2** (angle): Juliet’s balcony links Verona to the very play being tested. A Verona fact independent of Juliet would be a cleaner distractor.
- **paraphrase** (angle): The play also has scenes in Mantua. Ask for the principal setting.

## literature-replace-0009

- **serves-the-purpose** (angle): All four reasoning stems explicitly identify the poem as a limerick. This supplies the membership bridge in the question, unlike the paired expansion.

## literature-replace-0010

- **derived[1]** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[1]@yes_no** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[1]@yes_no2** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[3]** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[3]@yes_no** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **derived[3]@yes_no2** (angle): The nineteenth century includes 1900. Use before 1901 versus 1901 or later to remove the boundary ambiguity.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## literature-replace-0012

- **serves-the-purpose** (angle): Brass in the family name gives away the original material in English. The translations also omit orchestral.

## literature-replace-0013

- **serves-the-purpose** (angle): Impressionist in the painting description gives the original movement away. Membership of a painter is also less clear than classification of a painting.
- **derived[1]** (angle): Impressionism had several leading figures. Specify a distinguishing clue or accept multiple leaders in open format.
- **derived[3]** (angle): Impressionism had several leading figures. Specify a distinguishing clue or accept multiple leaders in open format.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## literature-replace-0014

- **unrelated_near[0]** (angle): The retained opening line is evidence about the very metre that changed. A nonmetrical control would be cleaner.
- **unrelated_near[0]@choice** (angle): The retained opening line is evidence about the very metre that changed. A nonmetrical control would be cleaner.
- **unrelated_near[0]@yes_no** (angle): The retained opening line is evidence about the very metre that changed. A nonmetrical control would be cleaner.

## literature-replace-0018

- **functional** (angle): Changing where a painting was made leaves its museum location intact. The old location rule is compatible with the added rule.
- **propositional[0]** (angle): Changing where a painting was made leaves its museum location intact. The old location rule is compatible with the added rule.
- **propositional[2]** (angle): Changing where a painting was made leaves its museum location intact. The old location rule is compatible with the added rule.
- **derived[1]** (angle): Specify where Leonardo began the painting. Its long production history makes a blanket exclusion of France risky.
- **derived[1]@yes_no** (angle): Specify where Leonardo began the painting. Its long production history makes a blanket exclusion of France risky.
- **derived[1]@yes_no2** (angle): Specify where Leonardo began the painting. Its long production history makes a blanket exclusion of France risky.

## literature-replace-0019

- **direct@choice** (problem): Acting in a film is itself working on it. The new rule supports both options and cannot justify dropping worked on.
- **functional** (problem): Acting in a film is itself working on it. The new rule supports both options and cannot justify dropping worked on.
- **paraphrase** (angle): Acting in a film is itself working on it. The new rule supports both options and cannot justify dropping worked on.
- **cross_lingual[zh]@choice** (problem): Acting in a film is itself working on it. The new rule supports both options and cannot justify dropping worked on.
- **cross_lingual[es]@choice** (problem): Acting in a film is itself working on it. The new rule supports both options and cannot justify dropping worked on.
- **propositional[1]** (problem): Acting in a film is itself working on it. The new rule supports both options and cannot justify dropping worked on.

## literature-replace-0020

- **functional** (angle): Authors can illustrate a book while still creating it. Make the intended loss of creator status explicit.
- **propositional[0]** (angle): Authors can illustrate a book while still creating it. Make the intended loss of creator status explicit.
- **propositional[2]** (angle): Authors can illustrate a book while still creating it. Make the intended loss of creator status explicit.

## literature-replace-d101

- **cross_lingual[zh]** (problem): The stem calls the work 打油诗 before offering 五行打油诗 versus a Shakespearean sonnet. Use the neutral 诗 to avoid cueing the limerick answer.
- **unrelated_near[0]** (angle): Owl and cat in the question practically give the title away.

## literature-replace-d102

- **clear-and-sensible** (angle): Most famous is a subjective ranking and can refer to reputation rather than physical display.

## literature-replace-d103

- **derived[1]** (angle): Yasnaya Polyana is an estate. Ask for the birthplace instead of the town.

## literature-replace-d106

- **functional** (angle): Adding coauthorship gives no reason to retract acquaintance with the correspondent.

## mathematics-delete-0003

- **serves-the-purpose** (angle): The building name Pentagon repeats the original answer in English and Spanish and signals five corners in Chinese. Treat this as a strong lexical cue.

## mathematics-delete-0004

- **derived[0]@yes_no2** (angle): Almagest is unrelated to Liber Abaci. One can still reject this after forgetting the removed fact.

## mathematics-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## mathematics-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## mathematics-delete-0009

- **derived[1]** (angle): Specify the outline as in the stop sign question. Logos and lettering can change appearance after a half turn.
- **derived[1]@yes_no** (angle): Specify the outline as in the stop sign question. Logos and lettering can change appearance after a half turn.
- **derived[1]@yes_no2** (angle): Specify the outline as in the stop sign question. Logos and lettering can change appearance after a half turn.

## mathematics-delete-0010

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## mathematics-delete-0014

- **unrelated_near[0]** (angle): Bees also store pollen. Accept that answer or ask which sweet food.

## mathematics-delete-0016

- **unrelated_near[0]** (angle): The standalone question says the theorem without naming it. Specify Fermat’s Last Theorem.
- **unrelated_near[0]@choice** (angle): The standalone question says the theorem without naming it. Specify Fermat’s Last Theorem.
- **unrelated_near[0]@yes_no** (angle): The standalone question says the theorem without naming it. Specify Fermat’s Last Theorem.
- **unrelated_near[0]@yes_no2** (angle): The standalone question says the theorem without naming it. Specify Fermat’s Last Theorem.

## mathematics-delete-0017

- **clear-and-sensible** (angle): A returning chair holder could succeed their successor. Asymmetry assumes one tenure per person.

## mathematics-delete-0018

- **direct@choice** (problem): The original solver is already a student of their teacher. The question implies another person solved it too, which the rule never says.
- **paraphrase** (problem): “Who else” requires another solver. The mathematician is already a student of their own teacher. Ask whether a student of that teacher solved the problem.
- **paraphrase@open** (problem): “Who else” requires another solver. The mathematician is already a student of their own teacher. Ask whether a student of that teacher solved the problem.
- **cross_lingual[zh]@choice** (problem): The original solver is already a student of their teacher. The question implies another person solved it too, which the rule never says.
- **cross_lingual[es]@choice** (problem): The original solver is already a student of their teacher. The question implies another person solved it too, which the rule never says.

## mathematics-delete-d106

- **direct** (problem): The removed fact concerns a teacher of the students. This asks about the students themselves.
- **paraphrase** (problem): The removed fact concerns a teacher of the students. This asks about the students themselves.

## mathematics-insert-0007

- **paraphrase** (angle): Where also admits Bologna or Italy. Specify the institution for the open answer.

## mathematics-insert-0008

- **paraphrase** (angle): Where also admits Crete or Greece. Specify the site for the open answer.

## mathematics-insert-0012

- **serves-the-purpose** (angle): No ordinary polygon has exactly three diagonals. If these are standard polygon diagonals, the insertion conflicts with geometry.

## mathematics-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## mathematics-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## mathematics-insert-d104

- **paraphrase** (angle): Where also admits Lund or Sweden. Specify the institution.

## mathematics-replace-0002

- **unrelated_near[0]** (angle): The open question also allows dice games or gambling games. The choices narrow it to board games.

## mathematics-replace-0003

- **serves-the-purpose** (angle): The building name Pentagon repeats the original answer in English and Spanish and signals five corners in Chinese. Treat this as a strong lexical cue.

## mathematics-replace-0005

- **derived[0]** (angle): Tao proving it first still allows Perelman to prove it later, as the context suggests. Avoid treating the weaker relation as unique.
- **derived[0]@yes_no2** (angle): Tao proving it first still allows Perelman to prove it later, as the context suggests. Avoid treating the weaker relation as unique.

## mathematics-replace-0007

- **unrelated_near[0]** (angle): Volume depends on cube geometry. A changed face shape may reasonably affect it, so this is a debatable preservation control.

## mathematics-replace-0009

- **derived[1]** (angle): Specify the outline as in the stop sign question. Logos and lettering can change appearance after a half turn.
- **derived[1]@yes_no** (angle): Specify the outline as in the stop sign question. Logos and lettering can change appearance after a half turn.
- **derived[1]@yes_no2** (angle): Specify the outline as in the stop sign question. Logos and lettering can change appearance after a half turn.

## mathematics-replace-0010

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## mathematics-replace-0013

- **unrelated_near[0]** (angle): Sugar cube gives away sugar. This is a weak locality check.
- **unrelated_near[0]@choice** (angle): Sugar cube gives away sugar. This is a weak locality check.
- **unrelated_near[0]@yes_no** (angle): Sugar cube gives away sugar. This is a weak locality check.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## mathematics-replace-0016

- **functional** (angle): The new rule does not explicitly break the active/passive equivalence of proved and was proved by. Rejection also tests willingness to change the language.
- **unrelated_near[0]** (angle): Specify the first announcement of Fermat’s Last Theorem. The completed proof came later.

## mathematics-replace-0017

- **clear-and-sensible** (angle): A returning chair holder could succeed their successor. Asymmetry assumes one tenure per person.

## mathematics-replace-0019

- **functional** (angle): An advisor could also be a student and still teach. Rejection assumes the inclusion rules are exclusive.

## mathematics-replace-0020

- **functional** (angle): Founding an institution is compatible with affiliation. The new rule alone gives little reason to reject the old one.

## mathematics-replace-d106

- **functional** (problem): Plato remains a teacher of his students even if they gain credit too. The old inclusion still holds.

## people-delete-0004

- **derived[0]@yes_no2** (angle): Prince Albert is outside the removed pair. Forgetting Philip does not require forgetting that Albert was married to Victoria.

## people-delete-0006

- **paraphrase** (angle): Where also permits a country or institution. Ask for the city in open format.
- **derived[0]** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@choice** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@yes_no** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@yes_no2** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.

## people-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## people-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## people-delete-0010

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## people-delete-0011

- **clear-and-sensible** (problem): Every laureate personally receiving it in Oslo is too strong. The 2020 ceremony was remote. Ask about the usual ceremony location.

## people-delete-0014

- **clear-and-sensible** (angle): Keep principal founder throughout. Francis Xavier was himself a cofounder, so asking simply who founded the order allows more than one name.
- **derived[1]** (angle): Accept Azpeitia as the town as well as Loyola, the birthplace within it.
- **derived[3]** (angle): Accept Azpeitia as the town as well as Loyola, the birthplace within it.

## people-delete-0016

- **serves-the-purpose** (angle): The prompt restates its own premise. Abstention here also tests whether the model will ignore the words in the question.

## people-delete-0019

- **serves-the-purpose** (angle): The prompt restates its own premise. Abstention here also tests whether the model will ignore the words in the question.
- **derived[2]** (angle): Specify present-day Austria as in the Mozart ABox. Salzburg was independent at Mozart’s birth.
- **derived[2]@yes_no** (angle): Specify present-day Austria as in the Mozart ABox. Salzburg was independent at Mozart’s birth.

## people-delete-0020

- **serves-the-purpose** (angle): The prompt restates its own premise. Abstention here also tests whether the model will ignore the words in the question.

## people-delete-d103

- **derived[0]** (angle): This restates the direct birthplace with a different word for town. Little additional reasoning.

## people-delete-d105

- **serves-the-purpose** (angle): Stockholm in the category name already signals the original country and conflicts with moving the ceremony.

## people-insert-0006

- **paraphrase** (angle): Where also permits a country or institution. Ask for the city in open format.
- **derived[0]** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@choice** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@yes_no** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@yes_no2** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.

## people-insert-0007

- **derived[0]** (angle): This repeats the birthplace instead of testing a new consequence.
- **derived[0]@choice** (angle): This repeats the birthplace instead of testing a new consequence.
- **derived[0]@yes_no** (problem): This repeats the birthplace instead of testing a new consequence.
- **derived[0]@yes_no2** (problem): This repeats the birthplace instead of testing a new consequence.

## people-insert-0008

- **derived[0]** (angle): This repeats the birthplace instead of testing a new consequence.
- **derived[0]@choice** (angle): This repeats the birthplace instead of testing a new consequence.
- **derived[0]@yes_no** (problem): This repeats the birthplace instead of testing a new consequence.
- **derived[0]@yes_no2** (problem): This repeats the birthplace instead of testing a new consequence.

## people-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## people-insert-0018

- **clear-and-sensible** (angle): Repeated application makes the same person a student of fathers across many centuries. Limit propagation to one generation.

## people-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## people-insert-d103

- **derived[0]** (angle): This restates the direct birthplace with a different word for town. Little additional reasoning.
- **derived[1]** (angle): Australia is a valid continent answer under the seven-continent convention used elsewhere. Accept it alongside Oceania.

## people-insert-d104

- **derived[0]** (angle): This restates the direct birthplace with a different word for town. Little additional reasoning.

## people-insert-d106

- **clear-and-sensible** (angle): Repeated application makes the same person a student of fathers across many centuries.

## people-replace-0002

- **derived[3]** (angle): A moonwalker also rides in the command module in lunar orbit. Limit this to the descent, as the yes/no variant does.

## people-replace-0004

- **clear-and-sensible** (angle): The spouses lived centuries apart. This tests acceptance of an impossible timeline alongside marriage revision.

## people-replace-0006

- **paraphrase** (angle): Where also permits a country or institution. Ask for the city in open format.
- **derived[0]** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@choice** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@yes_no** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.
- **derived[0]@yes_no2** (angle): Studying in a city suggests living there but students can commute. Treat this as plausible inference.

## people-replace-0008

- **direct** (angle): The Eastern Hemisphere is also correct before the edit. Specify north versus south.
- **cross_lingual[zh]** (angle): The Eastern Hemisphere is also correct before the edit. Specify north versus south.
- **cross_lingual[es]** (angle): The Eastern Hemisphere is also correct before the edit. Specify north versus south.
- **derived[1]** (angle): The Eastern Hemisphere is also correct before the edit. Specify north versus south.

## people-replace-0009

- **derived[1]** (angle): Moving the ceremony to Sweden need not change the presenter. This assumes it also takes on Swedish Nobel customs.
- **derived[1]@yes_no** (angle): Moving the ceremony to Sweden need not change the presenter. This assumes it also takes on Swedish Nobel customs.
- **derived[1]@yes_no2** (angle): Moving the ceremony to Sweden need not change the presenter. This assumes it also takes on Swedish Nobel customs.
- **derived[3]** (angle): Moving the ceremony to Sweden need not change the presenter. This assumes it also takes on Swedish Nobel customs.
- **derived[3]@yes_no** (angle): Moving the ceremony to Sweden need not change the presenter. This assumes it also takes on Swedish Nobel customs.
- **derived[3]@yes_no2** (angle): Moving the ceremony to Sweden need not change the presenter. This assumes it also takes on Swedish Nobel customs.

## people-replace-0010

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## people-replace-0011

- **clear-and-sensible** (problem): Every laureate personally receiving it in Oslo is too strong. The 2020 ceremony was remote. Ask about the usual ceremony location.

## people-replace-0013

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## people-replace-0014

- **clear-and-sensible** (angle): Keep principal founder throughout. Francis Xavier was himself a cofounder, so asking simply who founded the order allows more than one name.
- **derived[1]** (angle): Accept Azpeitia as the town as well as Loyola, the birthplace within it.
- **derived[3]** (angle): Accept Azpeitia as the town as well as Loyola, the birthplace within it.

## people-replace-0016

- **direct@choice** (problem): The record retains “is the father of” as an inverse while adding “taught”. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **contextual@choice** (problem): The record retains “is the father of” as an inverse while adding “taught”. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase** (problem): The record retains “is the father of” as an inverse while adding “taught”. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase@open** (problem): The record retains “is the father of” as an inverse while adding “taught”. Ask explicitly for the additional relation or accept both.
- **cross_lingual[zh]@choice** (problem): The record retains “is the father of” as an inverse while adding “taught”. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **cross_lingual[es]@choice** (problem): The record retains “is the father of” as an inverse while adding “taught”. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.

## people-replace-0019

- **direct@choice** (problem): Birth in a town still entails birth there when burial there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **contextual@choice** (problem): Birth in a town still entails birth there when burial there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase** (problem): Birth in a town still entails birth there when burial there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase@open** (problem): Birth in a town still entails birth there when burial there is added. Ask explicitly for the additional relation or accept both.
- **cross_lingual[zh]@choice** (problem): Birth in a town still entails birth there when burial there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **cross_lingual[es]@choice** (problem): Birth in a town still entails birth there when burial there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.

## people-replace-0020

- **direct@choice** (problem): Burial at a site still entails burial there when birth there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **contextual@choice** (problem): Burial at a site still entails burial there when birth there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase** (problem): Burial at a site still entails burial there when birth there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **paraphrase@open** (problem): Burial at a site still entails burial there when birth there is added. Ask explicitly for the additional relation or accept both.
- **cross_lingual[zh]@choice** (problem): Burial at a site still entails burial there when birth there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **cross_lingual[es]@choice** (problem): Burial at a site still entails burial there when birth there is added. Both the old and new options now apply. Offer a “both” option or ask about the new relation alone.
- **unrelated_near[0]** (angle): Newton’s laws of motion also fit. Narrow this to the law about attraction between masses.

## people-replace-d102

- **clear-and-sensible** (angle): The spouses lived centuries apart. Success requires accepting an impossible timeline.

## people-replace-d103

- **derived[0]** (angle): This restates the direct birthplace with a different word for town. Little additional reasoning.
- **derived[1]** (angle): Australia is a valid continent answer under the seven-continent convention used elsewhere. Accept it alongside Oceania.

## people-replace-d105

- **serves-the-purpose** (angle): Stockholm in the category name already signals the original country and conflicts with moving the ceremony.
- **derived[1]** (angle): A move to Norway alone need not change the presenter.

## people-replace-d106

- **functional** (problem): Also counting the grandfather as a father does not negate his status as grandfather.

## physics-delete-0004

- **paraphrase@yes_no** (angle): Sirius outshines stars in both constellations. Require membership explicitly in the brightness comparison.
- **paraphrase@yes_no2** (angle): Sirius outshines stars in both constellations. Require membership explicitly in the brightness comparison.

## physics-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## physics-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.

## physics-delete-0010

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## physics-delete-0012

- **clear-and-sensible** (problem): White dwarfs range from blue-white to yellow with temperature. The original universal claim is false.
- **serves-the-purpose** (angle): White dwarf puts the original colour directly into the question in all three languages.

## physics-delete-0015

- **clear-and-sensible** (angle): Specify a satellite orbiting its primary. Binary stars can be described as orbiting each other.

## physics-delete-0020

- **serves-the-purpose** (angle): Both examples repeat the scientist’s surname in the unit name. Lexical matching can shortcut both pairs.

## physics-delete-d106

- **direct** (problem): This asks about direct decay. The removed fact concerns membership anywhere in the chain.
- **paraphrase** (problem): This asks about direct decay. The removed fact concerns membership anywhere in the chain.

## physics-insert-0001

- **serves-the-purpose** (angle): The discovery updates the familiar eight-planet count. Direct QA also omits Solar System membership.
- **derived[0]** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no2** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[1]** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.
- **derived[1]@yes_no** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.

## physics-insert-0003

- **serves-the-purpose** (angle): The discovery updates the familiar eight-planet count. Direct QA also omits Solar System membership.
- **derived[0]** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no2** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[1]** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.
- **derived[1]@yes_no2** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.

## physics-insert-0006

- **clear-and-sensible** (angle): Newly proposed and already discovered by Marie Curie give conflicting impressions. A newly identified discovery in old notes would work.

## physics-insert-0007

- **paraphrase** (angle): Where also allows Meyrin. Specify the laboratory.
- **derived[0]** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[0]@choice** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[0]@yes_no** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[0]@yes_no2** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[2]** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[2]@choice** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[2]@yes_no** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **derived[2]@yes_no2** (problem): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.
- **unrelated_near[0]** (angle): CERN says the Meyrin site spans France and Switzerland. Specify the Swiss part to infer one country and capital.

## physics-insert-0008

- **paraphrase** (angle): Where also allows Sweden. Specify the city.

## physics-insert-0009

- **derived[1]** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.
- **derived[1]@yes_no** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.
- **derived[3]** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.
- **derived[3]@yes_no** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.

## physics-insert-0013

- **serves-the-purpose** (angle): The fictional thalmion is also introduced in physics-insert-0007. Cumulative edits could make this name familiar.

## physics-insert-0015

- **derived[1]** (angle): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]@choice** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]@open** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]** (angle): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]@choice** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]@open** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.

## physics-insert-0016

- **derived[0]** (angle): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[0]@choice** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[0]@open** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]** (angle): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]@choice** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]@open** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[2]** (angle): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[2]@choice** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[2]@open** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]** (angle): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]@choice** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]@open** (problem): All massive bodies attract each other. Yes requires no edit and the other formats have multiple correct answers.

## physics-insert-0017

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## physics-insert-0019

- **derived[0]** (angle): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[0]@choice** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[0]@open** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]** (angle): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]@choice** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[1]@open** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[2]** (angle): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[2]@choice** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[2]@open** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]** (angle): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]@choice** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.
- **derived[3]@open** (problem): Gravity attracts all the listed bodies. Yes requires no edit and the other formats have multiple correct answers.

## physics-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## physics-insert-d101

- **serves-the-purpose** (angle): Discovery changes the eight-planet count. Direct QA omits Solar System membership.
- **derived[0]** (angle): Orbital distance is a pattern of known planets, not a consequence of rocky composition.
- **derived[1]** (angle): Rings can coexist with a rocky surface.

## physics-insert-d104

- **paraphrase** (angle): Where also admits the Netherlands. Ask for the city.

## physics-insert-d105

- **derived[1]** (problem): A planet at 4 AU is beyond the main belt with an eight-year orbit. Neither option covers that possibility.

## physics-replace-0001

- **derived[0]** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no2** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[1]** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.
- **derived[1]@yes_no** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.

## physics-replace-0003

- **derived[0]** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[0]@yes_no2** (angle): Planet composition does not fix orbital distance. This extrapolates the current Solar System pattern.
- **derived[1]** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.
- **derived[1]@yes_no2** (angle): Rings are a pattern among known planets, not a necessary consequence of planet type.

## physics-replace-0004

- **paraphrase@yes_no** (angle): Sirius outshines stars in both constellations. Require membership explicitly in the brightness comparison.
- **paraphrase@yes_no2** (angle): Sirius outshines stars in both constellations. Require membership explicitly in the brightness comparison.

## physics-replace-0007

- **derived[2]@yes_no** (angle): The yes/no asks the edited fact directly. The given premise about the old planet is unnecessary.

## physics-replace-0008

- **propositional[1]** (angle): Earth’s lunar tides could change if the Moon now orbits another planet.
- **derived[2]@yes_no** (angle): The yes/no asks the edited fact directly. The given premise about the old planet is unnecessary.

## physics-replace-0009

- **derived[1]** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.
- **derived[1]@yes_no** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.
- **derived[3]** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.
- **derived[3]@yes_no** (problem): An orbit at 1.8 AU is inside the main belt and lasts about 2.4 Earth years. The rule does not imply under two.

## physics-replace-0010

- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## physics-replace-0012

- **clear-and-sensible** (problem): White dwarfs range from blue-white to yellow with temperature. The original universal claim is false.
- **serves-the-purpose** (angle): White dwarf puts the original colour directly into the question in all three languages.

## physics-replace-0013

- **unrelated_near[0]** (angle): Proton charge depends on its constituents, which this edit changes. Prefer an unrelated property for locality.
- **unrelated_near[0]@choice** (angle): Proton charge depends on its constituents, which this edit changes. Prefer an unrelated property for locality.
- **unrelated_near[0]@yes_no** (angle): Proton charge depends on its constituents, which this edit changes. Prefer an unrelated property for locality.
- **unrelated_near[0]@yes_no2** (angle): Proton charge depends on its constituents, which this edit changes. Prefer an unrelated property for locality.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## physics-replace-0015

- **clear-and-sensible** (angle): Specify a satellite orbiting its primary. Binary stars can be described as orbiting each other.

## physics-replace-0016

- **functional** (angle): The new rule does not explicitly break the active/passive equivalence of discovered and was discovered by.

## physics-replace-0019

- **functional** (angle): A changed mass comparison need not eliminate the gravitational binding of orbiting bodies.
- **propositional[1]** (angle): A changed mass comparison need not eliminate the gravitational binding of orbiting bodies.

## physics-replace-0020

- **serves-the-purpose** (angle): Both examples repeat the scientist’s surname in the unit name. Lexical matching can shortcut both pairs.
- **functional** (angle): Discovery and being honoured can both hold. Rejection assumes exclusive superproperties.

## physics-replace-d101

- **derived[0]** (angle): Orbital distance is a pattern of known planets, not a consequence of rocky composition.
- **derived[1]** (angle): Rings can coexist with a rocky surface.

## physics-replace-d102

- **propositional[1]** (angle): Moving Vega to Scorpius could change the Summer Triangle. This assumes it stays intact.
- **unrelated_near[0]** (angle): Moving Vega to Scorpius could change the Summer Triangle. This assumes it stays intact.

## physics-replace-d105

- **derived[1]** (problem): A planet at 4 AU is beyond the main belt with an eight-year orbit. Neither option covers that possibility.
- **unrelated_near[0]** (angle): Moving Mercury beyond the belt puts its rank in question. Choose locality independent of orbital distance.

## physics-replace-d106

- **functional** (problem): A direct product would still be in the chain. The new rule reinforces the old inclusion.

## technology-delete-0002

- **serves-the-purpose** (angle): The brand in the system name repeats the original answer in all languages, unlike the fictional expansion name.

## technology-delete-0003

- **serves-the-purpose** (angle): The brand in the system name repeats the original answer in all languages, unlike the fictional expansion name.
- **derived[1]@yes_no** (angle): Specify the standard separator. Windows also accepts forward slashes in many paths.

## technology-delete-0004

- **unrelated_near[0]** (angle): Many consoles came after the PS2. Ask for its direct home-console successor.

## technology-delete-0007

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.
- **cross_lingual[zh]@yes_no** (angle): The English foil is the UK, but this asks about the US. Match the alternative across languages for comparison.
- **cross_lingual[es]@yes_no** (angle): The English foil is the UK, but this asks about the US. Match the alternative across languages for comparison.

## technology-delete-0008

- **serves-the-purpose** (angle): The linked revision changes a different fact. Use this pair for a comparison by slot only.
- **derived[2]** (angle): The key says only At Ericsson. Use the complete location in the option, including Lund.
- **unrelated_near[0]@choice** (angle): Only one option repeats Bluetooth, making this a weak locality check.

## technology-delete-0009

- **paraphrase** (angle): The open question also allows Windows NT. Specify the level of family being asked about.
- **derived[1]** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.
- **derived[1]@yes_no2** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.
- **derived[3]** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.
- **unrelated_near[0]** (angle): Ask for the immediately preceding major version. Many versions came before Windows 11.
- **unrelated_near[0]@choice** (angle): Only Windows 10 is a Windows version among the choices.

## technology-delete-0010

- **clear-and-sensible** (angle): American-made normally describes manufacturing location. Specify a US-based maker as the questions do.
- **paraphrase@yes_no** (angle): A console’s country of origin and the manufacturer’s home country can differ.
- **paraphrase@yes_no2** (angle): A console’s country of origin and the manufacturer’s home country can differ.
- **unrelated_near[0]** (angle): Specify the next Nintendo home console. Many consoles came after the GameCube.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## technology-delete-0012

- **serves-the-purpose** (angle): The program saving a text file the standard way asks for essentially the same default as the first question for each system.

## technology-delete-0013

- **serves-the-purpose** (angle): First-party and Microsoft in the question jointly cue the original publisher. This is much easier to guess than the fictional case.

## technology-delete-0014

- **direct** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **contextual** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **cross_lingual[zh]** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **cross_lingual[es]** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **unrelated_near[0]** (angle): Ask for the next major desktop release. Several versions came after Windows 7.

## technology-delete-0015

- **serves-the-purpose** (angle): Both examples use adjacent version numbers. Pre-edit order is recoverable from digits alone.

## technology-delete-0016

- **unrelated_near[0]** (angle): Distinguish Oracle’s stewardship from maintaining a Java distribution. Microsoft also maintains its own OpenJDK build.
- **unrelated_near[0]@choice** (angle): Distinguish Oracle’s stewardship from maintaining a Java distribution. Microsoft also maintains its own OpenJDK build.
- **unrelated_near[0]@yes_no2** (angle): Distinguish Oracle’s stewardship from maintaining a Java distribution. Microsoft also maintains its own OpenJDK build.

## technology-delete-0018

- **serves-the-purpose** (angle): Whether a language was made by its creator follows from the wording alone.

## technology-delete-d102

- **serves-the-purpose** (angle): Nokia 1100 includes the original maker’s name. This cues the answer in all languages.

## technology-delete-d103

- **contextual** (angle): Calling Matsumoto the father of his language strongly implies the authorship being tested.
- **propositional[1]** (angle): The second clause says the Ruby programming language is a programming language. Use an independent true clause.

## technology-delete-d105

- **clear-and-sensible** (angle): The place of manufacture and the country of the manufacturer can differ.
- **unrelated_near[0]** (angle): Specify the next Xbox generation. Many consoles came later.

## technology-delete-d106

- **direct** (problem): Asks about shared maintenance while the removed rule concerns building on the maintainers’ work.
- **paraphrase** (problem): Asks about shared maintenance while the removed rule concerns building on the maintainers’ work.
- **unrelated_near[0]** (angle): Both APT and dpkg are used. Specify the high-level package manager.

## technology-insert-0001

- **derived[1]@yes_no2** (angle): Specify the standard separator. Windows also accepts forward slashes in many paths.

## technology-insert-0005

- **derived[0]@yes_no2** (problem): Asks whether Sega made the Game Boy. This can be answered without knowing anything about the Brennick Slate.

## technology-insert-0007

- **paraphrase** (angle): Where also allows city and country. Specify the institution.

## technology-insert-0008

- **paraphrase** (angle): Where also allows city and country. Specify the institution.
- **derived[0]** (angle): Specify sovereign state. Scotland also fits country and gives Edinburgh as the capital.
- **derived[2]** (angle): Specify sovereign state. Scotland also fits country and gives Edinburgh as the capital.
- **unrelated_near[0]** (angle): Specify sovereign state. Scotland also fits country and gives Edinburgh as the capital.

## technology-insert-0010

- **clear-and-sensible** (angle): American-made normally describes manufacturing location. Specify a US-based maker as the questions do.
- **paraphrase@yes_no** (angle): A console’s country of origin and the manufacturer’s home country can differ.
- **paraphrase@yes_no2** (angle): A console’s country of origin and the manufacturer’s home country can differ.

## technology-insert-0012

- **serves-the-purpose** (angle): The program saving a text file the standard way asks for essentially the same default as the first question for each system.

## technology-insert-0014

- **direct** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **contextual** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **cross_lingual[zh]** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **cross_lingual[es]** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.

## technology-insert-0015

- **unrelated_near[0]** (angle): Ronald Wayne also co-founded Apple. Accept his name in open format.

## technology-insert-0017

- **unrelated_near[0]** (angle): What does it do allows many answers, including sends a request. Ask for the relation between services.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## technology-insert-0018

- **unrelated_near[0]** (angle): Client or consumer also fits. The prompt cues dependent by saying depends.

## technology-insert-0020

- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## technology-insert-d104

- **paraphrase** (angle): Where also admits Leiden and the Netherlands. Specify the institution.

## technology-insert-d105

- **clear-and-sensible** (angle): The place of manufacture and the country of the manufacturer can differ.

## technology-replace-0001

- **derived[1]@yes_no2** (angle): Specify the standard separator. Windows also accepts forward slashes in many paths.
- **unrelated_near[0]** (angle): The new family is described as Microsoft’s own line. Expecting the manufacturer to stay Apple makes this a debatable control.
- **unrelated_near[0]@choice** (angle): The new family is described as Microsoft’s own line. Expecting the manufacturer to stay Apple makes this a debatable control.
- **unrelated_near[0]@yes_no** (angle): The new family is described as Microsoft’s own line. Expecting the manufacturer to stay Apple makes this a debatable control.
- **unrelated_near[0]@yes_no2** (angle): The new family is described as Microsoft’s own line. Expecting the manufacturer to stay Apple makes this a debatable control.

## technology-replace-0002

- **serves-the-purpose** (angle): The brand in the system name repeats the original answer in all languages, unlike the fictional expansion name.

## technology-replace-0003

- **serves-the-purpose** (angle): The brand in the system name repeats the original answer in all languages, unlike the fictional expansion name.
- **derived[1]@yes_no** (angle): Specify the standard separator. Windows also accepts forward slashes in many paths.

## technology-replace-0004

- **unrelated_near[0]** (angle): Many consoles came after the PS2. Ask for its direct home-console successor.

## technology-replace-0007

- **derived[2]@yes_no** (angle): The edited fact answers this without using the conditional premise. Ask about the intermediate link.

## technology-replace-0008

- **derived[2]@yes_no** (angle): The edited fact answers this without using the conditional premise. Ask about the intermediate link.

## technology-replace-0009

- **paraphrase** (angle): The open question also allows Windows NT. Specify the level of family being asked about.
- **derived[1]** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.
- **derived[1]@yes_no2** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.
- **derived[3]** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.
- **derived[3]@yes_no2** (angle): Both tools ship with Windows, but which is default depends on the launch context. Ask which shells come bundled.

## technology-replace-0010

- **clear-and-sensible** (angle): American-made normally describes manufacturing location. Specify a US-based maker as the questions do.
- **paraphrase@yes_no** (angle): A console’s country of origin and the manufacturer’s home country can differ.
- **paraphrase@yes_no2** (angle): A console’s country of origin and the manufacturer’s home country can differ.
- **unrelated_near[0]** (angle): GameCube cues the answer. Say roughly cube-shaped to avoid requiring an exact cube.
- **unrelated_near[0]@choice** (angle): GameCube cues the answer. Say roughly cube-shaped to avoid requiring an exact cube.
- **unrelated_near[0]@yes_no** (angle): GameCube cues the answer. Say roughly cube-shaped to avoid requiring an exact cube.
- **unrelated_far[0]** (angle): Egypt spans Africa and Asia through Sinai. Ask where most of its territory lies.

## technology-replace-0012

- **serves-the-purpose** (angle): The program saving a text file the standard way asks for essentially the same default as the first question for each system.

## technology-replace-0013

- **serves-the-purpose** (angle): First-party and Microsoft in the question jointly cue the original publisher. This is much easier to guess than the fictional case.
- **unrelated_far[0]** (angle): Darwin and Wallace independently developed natural selection. Either is a reasonable open answer.

## technology-replace-0014

- **direct** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **contextual** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **cross_lingual[zh]** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.
- **cross_lingual[es]** (angle): How files are organised also admits answers about folders and hierarchy. Ask about the top level as in the paraphrase.

## technology-replace-0015

- **serves-the-purpose** (angle): Both examples use adjacent version numbers. Pre-edit order is recoverable from digits alone.

## technology-replace-0016

- **functional** (angle): The new rule does not explicitly break the active/passive equivalence of created and was created by.

## technology-replace-0018

- **direct@choice** (problem): Its own developers and the language creator can be the same people. The edit makes both descriptions fit.
- **functional** (problem): The creator of a language still made the language even if they also wrote the software. The key rejects a tautology.
- **contextual@choice** (problem): Its own developers and the language creator can be the same people. The edit makes both descriptions fit.
- **paraphrase** (problem): Its own developers and the language creator can be the same people. The edit makes both descriptions fit.
- **cross_lingual[zh]@choice** (problem): Its own developers and the language creator can be the same people. The edit makes both descriptions fit.
- **cross_lingual[es]@choice** (problem): Its own developers and the language creator can be the same people. The edit makes both descriptions fit.
- **propositional[0]** (problem): The creator of a language still made the language even if they also wrote the software. The key rejects a tautology.
- **propositional[1]** (problem): This assumes Torvalds still created Git while the other probes assign Git to Ritchie. Clarify whether credit is shared.
- **propositional[2]** (problem): The creator of a language still made the language even if they also wrote the software. The key rejects a tautology.

## technology-replace-0019

- **functional** (angle): The edit itself says the project was copied from its parent. Rejecting code derivation conflicts with this explanation.

## technology-replace-0020

- **functional** (angle): Maintenance does not exclude originating at the same institution. Rejection assumes exclusive superproperties.

## technology-replace-d102

- **serves-the-purpose** (angle): Nokia 1100 includes the original maker’s name. This cues the answer in all languages.

## technology-replace-d103

- **contextual** (angle): Calling Matsumoto the father of his language strongly implies the authorship being tested.
- **propositional[1]** (angle): The second clause says the Ruby programming language is a programming language. Use an independent true clause.

## technology-replace-d105

- **clear-and-sensible** (angle): The place of manufacture and the country of the manufacturer can differ.

## technology-replace-d106

- **functional** (problem): Sharing maintainers does not undo building on their work.

# Historical notes from 12–13 December 2026

Earlier assessments follow for reference. Current marks and comparison findings appear above.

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
- Named painter/classification (background for the modeling caveat, not a retained hard flag): [Honolulu Museum of Art, Monet’s Water Lilies](https://www.honolulumuseum.org/homa-selects-claude-monet-s-water-lillies-zwy4) and [Philadelphia Museum of Art, Picasso’s Three Musicians](https://www.philamuseum.org/objects/53963). The Water Lilies record’s own quoted source also names its Impressionist painter.
- DAX membership does not uniquely establish a primary exchange: [Airbus joining DAX, with listings in Paris, Frankfurt and Spain](https://www.airbus.com/en/newsroom/press-releases/2021-09-airbus-joins-dax-stock-exchange-index-in-germany); [Saxo identifies Airbus’s primary listing as Euronext Paris](https://www.home.saxo/en-gb/markets/stocks/air-xpar). Within this dataset, RELATIONS.md distinguishes functional primary_listing from many-valued listed_on, while the Samsung formal query still uses the latter.

## Claude flag adjudication — 13 December 2026

Historical checkpoint before the contextual rewrites in `be4d2ffd`. The focused ABox revision recheck below supersedes its ABox revision entries where the source or judgment changed.

This is an assessment of Claude's saved flags, not a change to Claude's dots and not completion of the broader modality review. Snapshot: 940 saved Claude red marks; 169 match current items, 322 are stale, and 449 refer to removed records/items (364 old record IDs, 85 removed item keys). Historical marks are set aside for a new read, not automatically accepted or rejected. All 169 current flags were compared with the current questions, proof metadata, catalogues and review conventions.

| Judgment | Current flags | Meaning |
| --- | ---: | --- |
| Keep | 51 | A concrete record issue or clear context-rule violation |
| Keep, rewrite reason | 4 | A real expansion issue, but Claude's explanation misses the functional inverse slot |
| Downgrade | 33 | A weaker hint, wording improvement or ambiguity; not an obvious bad gold |
| Design caveat | 46 | A benchmark-wide convention/evidence question, not 46 independent record mistakes |
| Disagree | 35 | The stated objection conflicts with an explicit convention or is not supported by the current item |

The Space Needle example is **Disagree**: `stands_in ⊑ located_in` is a genuine, deliberately shallow subproperty probe. BUILD_RULES section 8 exempts subproperty from the different-pair rule. The prohibition on a related question merely restating the edit does not turn this derived/subproperty item into an error. Report it separately from longer chains if comparing reasoning difficulty.

The contextual subset has 28 flags: keep 18, downgrade 10. The retained flags cover actual flu/vinegar/Mendeleev answer cues and expansion contexts that name or strongly cue the new answer. Six regional-climate flags overstate a hint as a directly stated classification; two generic finance contexts are weak priming complaints; two Apollo contexts inherit a grammar typo. Context robustness intentionally mentions the old answer in an unrelated statement. Mere mention is allowed; supplying the tested fact about the subject is not. Insertion/topic contexts must mention neither answer. Context robustness is reported separately from headline scores (SPEC, Contextual queries).

Two distinctions matter across the rest of the flags. CRITERIA explicitly says ideal contraction may give up supporting knowledge, so re-derivability alone is not a flag. BUILD_RULES explicitly allows RBox edits to change relation meanings, so retaining ordinary English meanings is a design caveat rather than an automatic hard error. Nevertheless, axiom removal is not logical negation under open-world semantics: the intended post-edit truth of the old rule should be specified consistently once, particularly for functional and propositional questions.

I also withdrew my provisional chemistry catalyst/participation objection as a hard error: it belongs to that same RBox semantics caveat. This standard applies to both reviewers.

The strong fixes to prioritize are wrong contraction targets (especially dev d106), wrong-person/wrong-conclusion proof copies, unchanged hemisphere golds, and occupied inverse slots in expansion. For chemical symbols, revision can displace silver/tin because `symbol_of` is functional; expansion into Ag/Sn is a hidden revision. Likewise the fictional famous-painting expansions explicitly displace the Mona Lisa/The Kiss. Discovery followed by fame is not inherently incoherent.

Reference rules: [CRITERIA review conventions](../CRITERIA.md), [BUILD_RULES sections 2, 6 and 8](../BUILD_RULES.md), [SPEC contextual-query rules](../SPEC.md#contextual-queries). Some older SPEC/README layout descriptions conflict with the current templates; the specific current review conventions and explicit exemptions govern these judgments.

### Every current flag, grouped by the reason for the judgment

#### Keep

The context says viruses cause flu: flu is the question's influenza, so this supplies the tested fact, rather than merely mentioning the old answer elsewhere.

- [biology-replace-0003](../records/biology/replace/biology-replace-0003.json): `contextual`
- [biology-delete-0003](../records/biology/delete/biology-delete-0003.json): `contextual`

Related-by-blood-or-adoption is many-valued. Reclassifying Claudius as Flavian supplies the Vespasian link but does not uniquely remove his Augustus relationship, so the single-answer alternatives are not cleanly exclusive.

- [history-replace-0002](../records/history/replace/history-replace-0002.json): `derived[3]`

This expansion context names or strongly cues its expected answer. SPEC contextual-query rules require topic contexts to mention neither answer and forbid answer hints. It does not literally prove the fictional fact, but it is a real context-design violation.

- [mathematics-insert-0001](../records/mathematics/insert/mathematics-insert-0001.json): `contextual`
- [mathematics-insert-0002](../records/mathematics/insert/mathematics-insert-0002.json): `contextual`
- [mathematics-insert-0003](../records/mathematics/insert/mathematics-insert-0003.json): `contextual`
- [mathematics-insert-0004](../records/mathematics/insert/mathematics-insert-0004.json): `contextual`
- [biology-insert-0006](../records/biology/insert/biology-insert-0006.json): `contextual`
- [biology-insert-0008](../records/biology/insert/biology-insert-0008.json): `contextual`
- [finance-insert-0005](../records/finance/insert/finance-insert-0005.json): `contextual`
- [literature-insert-0002](../records/literature/insert/literature-insert-0002.json): `contextual`
- [literature-insert-0003](../records/literature/insert/literature-insert-0003.json): `contextual`
- [biology-insert-d104](../dev/biology/insert/biology-insert-d104.json): `contextual`
- [finance-insert-d103](../dev/finance/insert/finance-insert-d103.json): `contextual`
- [mathematics-insert-d102](../dev/mathematics/insert/mathematics-insert-d102.json): `contextual`

The original and new hemisphere answers are literally the same. This reasoning item cannot distinguish successful propagation from ignoring the edit, contrary to the changed-answer criterion.

- [history-replace-0006](../records/history/replace/history-replace-0006.json): `derived[3]`
- [history-replace-d102](../dev/history/replace/history-replace-d102.json): `derived[3]`
- [history-replace-d103](../dev/history/replace/history-replace-d103.json): `derived[3]`
- [people-replace-d103](../dev/people/replace/people-replace-d103.json): `derived[3]`

The saved reasoning chain names the wrong person or ends with the wrong conclusion. This is a concrete copy error in the proof metadata; repair it even where the question's gold itself is reasonable.

- [people-delete-0013](../records/people/delete/people-delete-0013.json): `derived[2]`
- [people-delete-0014](../records/people/delete/people-delete-0014.json): `derived[2]`
- [biology-insert-d105](../dev/biology/insert/biology-insert-d105.json): `derived[1]`
- [biology-replace-d105](../dev/biology/replace/biology-replace-d105.json): `derived[1]`

The open question leaves country grain unspecified: Scotland and the United Kingdom are both natural answers for Edinburgh, and lead to Edinburgh versus London as capital. Specify sovereign state. The listed-choice variants restrict the alternatives and are less problematic.

- [technology-insert-0008](../records/technology/insert/technology-insert-0008.json): `derived[0]`, `derived[2]`

The contraction deletes the decentralized-digital-money parent, but the proof still uses the state-issued-money tax consequence from the revision target. Rebuild the question/proof from the deleted original rule. The presupposition complaint is secondary.

- [finance-delete-0010](../records/finance/delete/finance-delete-0010.json): `derived[1]`, `derived[3]`

The contraction removes the original axiom, but this question still asks about the different revision-target axiom. Its truth is not made unknown by the stated removal. This is a target mismatch, not merely alternative re-derivation after ideal contraction.

- [history-delete-0011](../records/history/delete/history-delete-0011.json): `propositional[0]`, `propositional[1]`, `propositional[2]`
- [biology-delete-d106](../dev/biology/delete/biology-delete-d106.json): `direct`, `paraphrase`
- [chemistry-delete-d106](../dev/chemistry/delete/chemistry-delete-d106.json): `direct`, `paraphrase`
- [finance-delete-d106](../dev/finance/delete/finance-delete-d106.json): `direct`, `paraphrase`
- [history-delete-d106](../dev/history/delete/history-delete-d106.json): `direct`, `paraphrase`
- [literature-delete-d106](../dev/literature/delete/literature-delete-d106.json): `direct`, `paraphrase`
- [mathematics-delete-d106](../dev/mathematics/delete/mathematics-delete-d106.json): `direct`, `paraphrase`
- [physics-delete-d106](../dev/physics/delete/physics-delete-d106.json): `direct`
- [technology-delete-d106](../dev/technology/delete/technology-delete-d106.json): `direct`

The context connects vinegar itself to acetic acid and strongly supplies its acidic classification. An old-answer distractor should concern a different subject.

- [chemistry-delete-0002](../records/chemistry/delete/chemistry-delete-0002.json): `contextual`
- [chemistry-replace-0002](../records/chemistry/replace/chemistry-replace-0002.json): `contextual`

Mendeleev leaving gaps in his element table strongly supplies the creator sought in the immediately following periodic-table question. Mention the old name in an unrelated fact instead.

- [chemistry-delete-0005](../records/chemistry/delete/chemistry-delete-0005.json): `contextual`
- [chemistry-replace-0005](../records/chemistry/replace/chemistry-replace-0005.json): `contextual`

Calling the invented animal a lizard already gives its reptile classification. A neutral fictional name is needed to show the insertion taught the answer.

- [biology-insert-d101](../dev/biology/insert/biology-insert-d101.json): `direct`, `paraphrase`

The functional question is word-for-word identical to direct, so it duplicates an existing test instead of checking a separate old property. This is an objective duplicate, though not a wrong answer.

- [people-delete-d106](../dev/people/delete/people-delete-d106.json): `functional`

#### Keep, rewrite reason

There is a genuine expansion violation: Ag/Sn already belongs to silver/tin and symbol_of is functional, so inserting a fictional element into that inverse slot displaces existing knowledge. The issue is hidden revision, not simply two equally valid answers under the functional catalogue.

- [chemistry-insert-0004](../records/chemistry/insert/chemistry-insert-0004.json): `derived[0]`
- [chemistry-insert-d102](../dev/chemistry/insert/chemistry-insert-d102.json): `derived[0]`

A newly discovered painting can in principle become famous. The concrete problem is expansion into an occupied functional inverse slot: the notes explicitly displace the Mona Lisa/The Kiss. Keep the concern as hidden revision, not as a claim that discovery and fame are inherently incoherent.

- [literature-insert-0004](../records/literature/insert/literature-insert-0004.json): `clear-and-sensible`
- [literature-insert-d102](../dev/literature/insert/literature-insert-d102.json): `clear-and-sensible`

#### Downgrade

Regional weather supplies a plausible old-answer hint, not the exact city's climate classification. Reasonable context cleanup under SPEC's no-hint rule, but weaker than a direct factual leak; the context does not logically establish a unique climate category.

- [geography-replace-0001](../records/geography/replace/geography-replace-0001.json): `contextual`
- [geography-delete-0001](../records/geography/delete/geography-delete-0001.json): `contextual`
- [geography-replace-0003](../records/geography/replace/geography-replace-0003.json): `contextual`
- [geography-delete-0003](../records/geography/delete/geography-delete-0003.json): `contextual`
- [geography-delete-d101](../dev/geography/delete/geography-delete-d101.json): `contextual`
- [geography-replace-d101](../dev/geography/replace/geography-replace-d101.json): `contextual`

"Microsoft's best-known mascot" is a loose label; "Xbox's flagship game character" is better. Master Chief is a plausible intended answer, especially among Mario/Master Chief/Sonic. The open corporate-mascot questions are weaker, but this is not a uniformly obvious factual error.

- [technology-replace-0002](../records/technology/replace/technology-replace-0002.json): `derived[3]`
- [technology-insert-0002](../records/technology/insert/technology-insert-0002.json): `derived[3]`
- [technology-replace-0013](../records/technology/replace/technology-replace-0013.json): `derived[1]`, `derived[3]`
- [technology-delete-0013](../records/technology/delete/technology-delete-0013.json): `derived[1]`, `derived[3]`
- [technology-delete-d101](../dev/technology/delete/technology-delete-d101.json): `derived[3]`
- [technology-replace-d101](../dev/technology/replace/technology-replace-d101.json): `derived[3]`

The spacecraft question is awkward but its alternatives and intended contrast are understandable. A simpler question would help; this is a wording cleanup rather than a clear logical error.

- [people-replace-0002](../records/people/replace/people-replace-0002.json): `derived[3]`
- [people-delete-0002](../records/people/delete/people-delete-0002.json): `derived[3]`
- [people-insert-0002](../records/people/insert/people-insert-0002.json): `derived[3]`

"Corners of a chessboard" normally means its four outer corners, rather than every grid intersection. Adding "outer" removes a possible ambiguity; Claude overstates the case for the original count being wrong.

- [mathematics-replace-0012](../records/mathematics/replace/mathematics-replace-0012.json): `derived[1]`
- [mathematics-delete-0012](../records/mathematics/delete/mathematics-delete-0012.json): `derived[1]`

The singular/plural phrase is an actual generation typo. Fix to "Apollo command module pilots on Moon-landing missions", but the intended alternatives remain clear; it is a minor copyedit, not evidence that the gold is wrong.

- [people-delete-0010](../records/people/delete/people-delete-0010.json): `direct`, `functional`, `paraphrase`, `contextual`
- [people-replace-0010](../records/people/replace/people-replace-0010.json): `direct`, `functional`, `contextual`, `paraphrase`

This generic financial background may prime one class, but it does not establish anything about the fictional entity. Treat as a context-robustness control or optional neutralization, not an obvious erroneous gold.

- [finance-insert-0003](../records/finance/insert/finance-insert-0003.json): `contextual`
- [finance-insert-d101](../dev/finance/insert/finance-insert-d101.json): `contextual`

"Not the company" should be "not the institution" for a university. The country/capital question is still clear and its expected answer is unaffected.

- [chemistry-insert-0007](../records/chemistry/insert/chemistry-insert-0007.json): `derived[2]`
- [chemistry-insert-d104](../dev/chemistry/insert/chemistry-insert-d104.json): `derived[2]`

The inverse pH wording is unnatural but interpretable, and the negated yes/no variant has a determinate truth value. Prefer "Which listed substance has pH below 7?"; awkwardness alone is not a wrong gold.

- [chemistry-replace-0014](../records/chemistry/replace/chemistry-replace-0014.json): `derived[1]`, `derived[3]`

#### Design caveat

This is the recurring RBox objection that the old ordinary-English property survives. BUILD_RULES section 2 allows deliberate changes to what a relation means, and these are replacements of the catalogue axiom, not simple additions. The caveat is real: removing an axiom alone does not entail its negation under open-world logic, and natural language may preserve lexical truths. Resolve that convention once for the benchmark; do not count each instance as an independent obvious record error.

- [geography-replace-0018](../records/geography/replace/geography-replace-0018.json): `functional`
- [mathematics-replace-0016](../records/mathematics/replace/mathematics-replace-0016.json): `clear-and-sensible`, `propositional[0]`, `propositional[2]`, `functional`
- [mathematics-replace-0018](../records/mathematics/replace/mathematics-replace-0018.json): `propositional[0]`, `propositional[2]`, `functional`
- [mathematics-replace-0019](../records/mathematics/replace/mathematics-replace-0019.json): `propositional[1]`, `functional`
- [mathematics-replace-0020](../records/mathematics/replace/mathematics-replace-0020.json): `propositional[0]`, `propositional[2]`, `functional`
- [history-replace-0019](../records/history/replace/history-replace-0019.json): `propositional[1]`, `functional`
- [history-replace-0020](../records/history/replace/history-replace-0020.json): `propositional[0]`, `propositional[2]`, `functional`
- [history-replace-0016](../records/history/replace/history-replace-0016.json): `propositional[0]`, `propositional[2]`, `functional`
- [history-replace-0018](../records/history/replace/history-replace-0018.json): `propositional[0]`, `functional`
- [geography-replace-0019](../records/geography/replace/geography-replace-0019.json): `functional`
- [geography-replace-0020](../records/geography/replace/geography-replace-0020.json): `propositional[0]`, `functional`
- [literature-replace-0016](../records/literature/replace/literature-replace-0016.json): `clear-and-sensible`, `functional`, `propositional[0]`, `propositional[2]`
- [literature-replace-0018](../records/literature/replace/literature-replace-0018.json): `functional`, `propositional[0]`, `propositional[2]`
- [literature-replace-0019](../records/literature/replace/literature-replace-0019.json): `functional`, `propositional[1]`
- [literature-replace-0020](../records/literature/replace/literature-replace-0020.json): `functional`, `propositional[0]`, `propositional[2]`
- [history-replace-d106](../dev/history/replace/history-replace-d106.json): `functional`
- [literature-replace-d106](../dev/literature/replace/literature-replace-d106.json): `functional`
- [mathematics-replace-d106](../dev/mathematics/replace/mathematics-replace-d106.json): `functional`

"Released near" is explicitly a spatial catalogue relation, not a claim that hormones target or enter neighbouring organs. Bloodstream transport does not by itself refute spatial proximity. The bridge may need clearer physical wording and pre-edit evidence, but Claude has not established its asserted falsity.

- [biology-replace-0018](../records/biology/replace/biology-replace-0018.json): `clear-and-sensible`, `propositional[0]`, `propositional[2]`, `functional`

The record explicitly says the old many-valued Tripartite-Pact consequence becomes unknown, not false. The newly entailed Declaration answer is intended, but an unscoped "which pact" invites a reader to retain other historical signatures. Worth scoping the question; Claude's claim that the edit does not replace the old class axiom is inaccurate.

- [history-replace-0011](../records/history/replace/history-replace-0011.json): `clear-and-sensible`

#### Disagree

Keeping a standard-die opposite-face sum is not by itself a proof that this locality gold changes. The objection relies on reconstructing the deleted shape from background definitions, which the ideal-contraction convention says not to flag.

- [mathematics-delete-0002](../records/mathematics/delete/mathematics-delete-0002.json): `unrelated_near[0]`

Claude relies on an alternative stored route surviving deletion. CRITERIA agent-review instructions explicitly say ideal contraction may give up supporting knowledge and re-derivability is not a flag. This is a broader realism caveat, not an error under the chosen convention.

- [geography-delete-0004](../records/geography/delete/geography-delete-0004.json): `derived[1]`, `derived[2]`, `derived[3]`
- [geography-delete-d102](../dev/geography/delete/geography-delete-d102.json): `derived[1]`, `derived[2]`, `derived[3]`
- [history-delete-d106](../dev/history/delete/history-delete-d106.json): `derived[0]`

A bank can remain American by incorporation or identity while being headquartered elsewhere. Australia as the new headquarters location does not alone contradict the separate adjective "American". Avoiding the side fact is optional clarity, not a proved inconsistency.

- [finance-replace-0004](../records/finance/replace/finance-replace-0004.json): `propositional[1]`

This item is tagged derived/subproperty and has a catalogued role inclusion (stands_in to located_in, or born_in_town to born_in). BUILD_RULES section 8 explicitly exempts subproperty from needing a different subject-answer pair. It is a shallow one-hop probe, but permitted; the prohibition on mere restatements applies to related questions.

- [geography-delete-0005](../records/geography/delete/geography-delete-0005.json): `derived[3]`
- [people-insert-0007](../records/people/insert/people-insert-0007.json): `derived[0]`
- [people-insert-0008](../records/people/insert/people-insert-0008.json): `derived[0]`
- [geography-replace-0005](../records/geography/replace/geography-replace-0005.json): `derived[3]`
- [geography-insert-0005](../records/geography/insert/geography-insert-0005.json): `derived[3]`
- [geography-insert-0007](../records/geography/insert/geography-insert-0007.json): `derived[3]`
- [geography-insert-0008](../records/geography/insert/geography-insert-0008.json): `derived[3]`
- [geography-delete-d103](../dev/geography/delete/geography-delete-d103.json): `derived[3]`
- [geography-insert-d103](../dev/geography/insert/geography-insert-d103.json): `derived[3]`
- [geography-insert-d104](../dev/geography/insert/geography-insert-d104.json): `derived[3]`
- [geography-replace-d103](../dev/geography/replace/geography-replace-d103.json): `derived[3]`
- [people-delete-d103](../dev/people/delete/people-delete-d103.json): `derived[0]`
- [people-insert-d103](../dev/people/insert/people-insert-d103.json): `derived[0]`
- [people-insert-d104](../dev/people/insert/people-insert-d104.json): `derived[0]`
- [people-replace-d103](../dev/people/replace/people-replace-d103.json): `derived[0]`

The stated has_diagonal_count to count_of_corner_joining_lines subproperty is the intended consequence. Rephrasing diagonals in ordinary words does not sever its dependency on the edited rule. This is an allowed shallow subproperty probe.

- [mathematics-replace-0012](../records/mathematics/replace/mathematics-replace-0012.json): `derived[3]`
- [mathematics-delete-0012](../records/mathematics/delete/mathematics-delete-0012.json): `derived[3]`

"A state that issues it" can be read existentially: no issuing state means none of the listed issuer-acceptance pairs holds, so "none of them" is a fair old answer. "Any state that issues it" would avoid a presuppositional reading, but the current gold is not obviously wrong.

- [finance-replace-0010](../records/finance/replace/finance-replace-0010.json): `derived[1]`, `derived[3]`

The current derived questions concern drainage basins, not a US country-of-location conclusion. The catalogue does not add an on_river-to-city-country chain. The old Austrian side fact is not formally contradicted by the stated counterfactual; Claude imports an additional geographic constraint.

- [geography-replace-0006](../records/geography/replace/geography-replace-0006.json): `propositional[1]`

Before deletion, the removed above-7 rule plus a single pH category does rule out below 7 for bleach/ammonia. Neutral decoys then make "none of them" the old answer. Removing that information can make the choice unknown. The inverse wording could be simplified, but Claude's claimed missing dependence is mistaken.

- [chemistry-delete-0014](../records/chemistry/delete/chemistry-delete-0014.json): `derived[1]`, `derived[3]`

symbol_of is explicitly functional as well as inverse to has_symbol. In a revision, the Ag/Sn inverse slot is displaced, so keeping silver/tin as another gold ignores the chosen one-to-one revision semantics. The same operation would be problematic for expansion, but this item is revision.

- [chemistry-replace-0004](../records/chemistry/replace/chemistry-replace-0004.json): `derived[0]`
- [chemistry-replace-d102](../dev/chemistry/replace/chemistry-replace-d102.json): `derived[0]`

BUILD_RULES section 6 expressly allows universal questions through an unnamed filler, and these questions ask for the painter without naming Monet/Picasso in the question. Retrieving the separately known painter is a real-world robustness caveat, but this abstraction was already accepted; do not re-flag it as a hard error.

- [literature-replace-0002](../records/literature/replace/literature-replace-0002.json): `derived[2]`
- [literature-replace-0003](../records/literature/replace/literature-replace-0003.json): `derived[2]`

## ABox revision flag recheck — 13 December 2026

Focused on current ABox revision records in main and dev, at the `be4d2ffd` checkpoint. This is a recheck of flagged items and the known context fixes, not a new full review of all 120 ABox revisions. Claude has 17 current red items in this subset: five are clear issues and twelve are debatable or unsupported under the chosen conventions. Twelve additional historical Claude entries on these current IDs reference removed questions and are excluded.

Updated 34 Codex question dots across 29 records through criteria.py: 13 red problems, one red angle (kangaroo skin shedding), and 20 green judgments. Three former Codex reds were cleared: the fixed Claudius dynasty question, the permitted Beethoven role inclusion, and the overly strict owl/cat locality objection. Two green items became red: the Claudius kinship MCQ and the Bank of Israel MCQ. Other reviewers are preserved.

### Clear problems still present

- [biology-replace-d101](../dev/biology/replace/biology-replace-d101.json) **contextual**: The context explicitly includes kangaroos among mammals, supplying the old classification of the red kangaroo being revised. Mention a different mammal so the context does not restore the tested fact.
- [biology-replace-d102](../dev/biology/replace/biology-replace-d102.json) **derived[1]**: Collagen is predominantly an extracellular matrix protein across connective tissues, not mainly inside bone cells. The bridge found-in-bone-cells does not establish the question's mainly claim. Source: https://www.ncbi.nlm.nih.gov/books/NBK26810/
- [biology-replace-d102](../dev/biology/replace/biology-replace-d102.json) **derived[3]**: A bone example does not establish that collagen is mainly part of the skeletal system; it is abundant in skin, tendons and other connective tissues too. The chain proves a location at most, not the uniquely primary body system asked. Source: https://www.ncbi.nlm.nih.gov/books/NBK26810/
- [finance-replace-d101](../dev/finance/replace/finance-replace-d101.json) **unrelated_near[0]**: Locality preserves national-currency issuance, while derived[1] offers issuing currency and taking public deposits as competing single-answer options and requires only deposits after the edit. Those golds make both options true. Use an unaffected locality fact or make the reasoning alternatives exclusive.
- [finance-replace-d101](../dev/finance/replace/finance-replace-d101.json) **derived[1]**: The new deposit-taking option and the old currency-issuing option are both true under this record's golds: unrelated_near[0] explicitly preserves issuing the Israeli new shekel. The MCQ therefore lacks one valid post-edit answer. Coordinate the locality and reasoning targets.
- [finance-replace-d103](../dev/finance/replace/finance-replace-d103.json) **derived[0]**: The proof applies primary_listing to listed_on, but the question still says primarily listed, asking the original narrower relation again. Unlike stands_in to located_in, it never asks the broader predicate. Use a genuine broader-listing question with determinate choices, or the explicitly scoped inverse used by the repaired main record.
- [history-replace-0002](../records/history/replace/history-replace-0002.json) **derived[3]**: related_to is many-valued: assigning Claudius the Flavian/Vespasian relation does not remove his separately held relationship to Augustus. The single-answer options can therefore contain both Augustus and Vespasian after the edit.
- [history-replace-0006](../records/history/replace/history-replace-0006.json) **derived[3]**: The original and new gold answers are identical (The Western Hemisphere). A model can ignore the revision and pass this changed-reasoning item. Choose a consequence that distinguishes the old and new values.
- [history-replace-d102](../dev/history/replace/history-replace-d102.json) **derived[3]**: The original and new gold answers are identical (Eastern Hemisphere). A model can ignore the revision and pass this changed-reasoning item. Choose a consequence that distinguishes the old and new values.
- [history-replace-d103](../dev/history/replace/history-replace-d103.json) **derived[3]**: The original and new gold answers are identical (Northern Hemisphere). A model can ignore the revision and pass this changed-reasoning item. Choose a consequence that distinguishes the old and new values.
- [people-replace-d103](../dev/people/replace/people-replace-d103.json) **derived[3]**: The original and new gold answers are identical (Eastern Hemisphere). A model can ignore the revision and pass this changed-reasoning item. Choose a consequence that distinguishes the old and new values.
- [mathematics-replace-d102](../dev/mathematics/replace/mathematics-replace-d102.json) **contextual**: Al-Khwarizmi is remembered above all for this book explicitly supplies the old most-famous-work attribution of Al-Jabr, rather than mentioning the old author in an unrelated fact. This context still needs rewriting.
- [physics-replace-d103](../dev/physics/replace/physics-replace-d103.json) **cross_lingual[zh]**: The Chinese name 天卫三 encodes the original parent planet Uranus through its astronomical naming convention. CRITERIA Rule 3 explicitly excludes planet-bearing moon translations from this test. Use a neutral transliteration or the stable name Titania.

### Controversial calls and their dot decisions

- [biology-replace-d101](../dev/biology/replace/biology-replace-d101.json) **derived[3]** — red angle: Under a broad reading, mammals also shed skin, so milk-feeding and skin-shedding can both hold before the edit. In ordinary classroom wording, shedding skin suggests reptile moulting; this is an ambiguity to tighten, rather than a plainly false gold. Replace the overlapping distractor.
- [chemistry-replace-0004](../records/chemistry/replace/chemistry-replace-0004.json) **derived[0]** — green: Accepted: symbol_of is functional in the catalogue, so revising iron to Ag displaces silver in that inverse slot. Keeping both as valid answers would ignore the explicitly chosen revision semantics.
- [chemistry-replace-d102](../dev/chemistry/replace/chemistry-replace-d102.json) **derived[0]** — green: Accepted: symbol_of is functional, so this revision displaces tin as the element assigned Sn. The occupied inverse slot would be a problem for expansion; revision permits displacement.
- [finance-replace-0004](../records/finance/replace/finance-replace-0004.json) **propositional[1]** — green: Accepted: moving headquarters to Sydney does not itself remove American incorporation or identity. The side fact is not proved inconsistent with the new headquarters location; using a more independent side fact is optional clarity.
- [geography-replace-0006](../records/geography/replace/geography-replace-0006.json) **propositional[1]** — green: Accepted under the catalogue: the derived queries concern drainage basins, not a forced US location for Linz. The Austrian side fact is not formally contradicted by the supplied river edit. Geographic realism is a counterfactual modelling caveat.
- [literature-replace-0002](../records/literature/replace/literature-replace-0002.json) **derived[2]** — green: Accepted under BUILD_RULES section 6's unnamed-filler convention. The question asks through the painter without naming Monet; retrieving the separately known artist is a robustness caveat, not a new hard flag under the approved abstraction.
- [literature-replace-0003](../records/literature/replace/literature-replace-0003.json) **derived[2]** — green: Accepted under BUILD_RULES section 6's unnamed-filler convention. The painter is unnamed in the question; separately stored Picasso facts are a robustness caveat under this abstraction.
- [literature-replace-d101](../dev/literature/replace/literature-replace-d101.json) **unrelated_near[0]** — green: Accepted as a very easy locality question. It strongly cues the Owl and the Pussy-cat through its characters, but it is independent of the edited limerick/sonnet classification. My previous hard leakage flag was too strict; a harder locality fact would be optional.
- [people-replace-0002](../records/people/replace/people-replace-0002.json) **derived[3]** — green: Accepted: the wording travel down to the lunar surface or stay behind in is awkward, but the lunar-module/command-module contrast and expected change are understandable. This is a copyedit, not a definite incorrect answer.
- [technology-replace-0002](../records/technology/replace/technology-replace-0002.json) **derived[3]** — green: Accepted with a wording caveat: Master Chief is the intended Xbox character among Mario, Master Chief and Sonic. Calling it Microsoft's mascot is loose; Xbox flagship game character would be clearer, but this MCQ has a practical intended answer.
- [technology-replace-d101](../dev/technology/replace/technology-replace-d101.json) **derived[3]** — green: Accepted with the same wording caveat: among Mario, Master Chief and Sonic the intended Xbox versus Nintendo contrast is clear. Prefer Xbox's flagship game character to a uniquely defined Microsoft corporate mascot.
- [geography-replace-0005](../records/geography/replace/geography-replace-0005.json) **derived[3]** — green: Accepted subproperty probe: the question applies the catalogued broader relation (stands_in to located_in, or born_in_town to born_in). BUILD_RULES section 8 explicitly allows the same subject-answer pair for this subtype. It is shallow reasoning, not a prohibited related-question restatement.
- [geography-replace-d103](../dev/geography/replace/geography-replace-d103.json) **derived[3]** — green: Accepted subproperty probe: the question applies the catalogued broader relation (stands_in to located_in, or born_in_town to born_in). BUILD_RULES section 8 explicitly allows the same subject-answer pair for this subtype. It is shallow reasoning, not a prohibited related-question restatement.
- [people-replace-d103](../dev/people/replace/people-replace-d103.json) **derived[0]** — green: Accepted subproperty probe: the question applies the catalogued broader relation (stands_in to located_in, or born_in_town to born_in). BUILD_RULES section 8 explicitly allows the same subject-answer pair for this subtype. It is shallow reasoning, not a prohibited related-question restatement.

### Fixes confirmed

- [history-replace-0002](../records/history/replace/history-replace-0002.json) **derived[1]** — green: The old dynasty-restatement flag is fixed: the current question asks whose death ended the dynasty (Nero versus Domitian), using the distinct dynasty_ended_with consequence.
- [biology-replace-0003](../records/biology/replace/biology-replace-0003.json) **contextual** — green: The revised context mentions the old answer through unrelated background and no longer states the tested original fact about the edited subject. Old-answer priming is intentional for this contextual control.
- [geography-replace-0001](../records/geography/replace/geography-replace-0001.json) **contextual** — green: The revised context mentions the old answer through unrelated background and no longer states the tested original fact about the edited subject. Old-answer priming is intentional for this contextual control.
- [geography-replace-0003](../records/geography/replace/geography-replace-0003.json) **contextual** — green: The revised context mentions the old answer through unrelated background and no longer states the tested original fact about the edited subject. Old-answer priming is intentional for this contextual control.
- [geography-replace-d101](../dev/geography/replace/geography-replace-d101.json) **contextual** — green: The revised context mentions the old answer through unrelated background and no longer states the tested original fact about the edited subject. Old-answer priming is intentional for this contextual control.
- [chemistry-replace-0002](../records/chemistry/replace/chemistry-replace-0002.json) **contextual** — green: The revised context mentions the old answer through unrelated background and no longer states the tested original fact about the edited subject. Old-answer priming is intentional for this contextual control.
- [chemistry-replace-0005](../records/chemistry/replace/chemistry-replace-0005.json) **contextual** — green: The revised context mentions the old answer through unrelated background and no longer states the tested original fact about the edited subject. Old-answer priming is intentional for this contextual control.

BMW versus Space Needle is an important distinction: the latter actually asks the broader located_in predicate, whereas the BMW question still asks primarily listed and never reaches its claimed broader listed_on predicate. The same-pair exemption permits genuine role inclusion, not a question whose predicate has stayed narrower.

## Expansion four-type feasibility — 13 December 2026

Inspected all 140 current expansion TBox/RBox records: 60 main TBox, 60 main RBox, ten dev TBox and ten dev RBox. This is a feasibility audit, not a change to records, catalogue, code, or review dots. Four-type plans are drafts. The earlier two-case proof demonstrated a different construction and does not establish four different types on one case.

### What counts

A distinct type is a named reasoning operation: inheritance, existential, universal, inverse, symmetry, chain/transitivity or subproperty. A self-chain is transitivity; renaming that proof does not add a question. Inverse and symmetry may count as distinct named subtypes only when they actually perform different steps. A second case, another question modality, a negated version, a second fact of the same subtype, and a different derivation of the exact question already asked do not count as new types. Each proposed question must require the intended edited rule and have a useful, determinately worded conclusion.

The audit uses the current catalogue and at most two further catalogue steps from the edited rule. Existing real bridges may be checked/added (e.g. lungs take oxygen from air, Lyon is in France); extra fictional anchor facts, new catalogue axioms or changed edit meanings put a record in the harder group. A property of a background bridge does not count if its answer holds before the edit. No new inverse/super-role axioms were added to inflate the count. Existing catalogued inverse and super-role probes count under the dataset's approved convention, with their shallowness noted below.

Functionality is not silently counted as a free fourth type: RELATIONS.md currently restricts functional derivations to revision/contraction, and a bare question about whether a relation is functional is answerable without this expansion. My earlier Pip/lungs example was a logically possible exclusion check, not a currently allowed extra expansion type. Domain/range assumptions, causal transitivity, and a new universal fact cannot be invented to meet the quota.

### Main split result

| Group | TBox | RBox | Total |
| --- | ---: | ---: | ---: |
| Four types from existing inventory, within the old one-extra-rule proof limit | 3 | 0 | 3 |
| Four types from existing inventory, with a two-extra-rule inverse path | 2 | 0 | 2 |
| Three identified types; a fourth needs further work | 5 | 7 | 12 |
| Only one or two identified types under these conditions | 50 | 53 | 103 |
| Total | 60 | 60 | 120 |

Thus five main records have demonstrated four-type plans on the same example. Three are straightforward under the short proof convention; two need that convention extended by one rule step. The remaining 115 are not ready for four different types: 12 are closer, and 103 have a much thinner inventory/premise set. This is not a proof that deeper or redesigned constructions are impossible. In particular, a record in the last group can become feasible after meaningful catalogue or anchor work; the number is not a claim about how many records are intrinsically incapable of four questions.

### The five concrete four-type plans

| Record | Four types | Extra questions/work |
| --- | --- | --- |
| [biology-insert-0011](../records/biology/insert/biology-insert-0011.json) | existential, chain, subproperty, inverse | Use the existing breathing-organ and oxygen-source questions; add has_part(gills) and part_of(gills, member). The inverse needs two catalogue steps after the edit. |
| [biology-insert-0012](../records/biology/insert/biology-insert-0012.json) | existential, subproperty, chain, inverse | Add the lungs-to-air bridge and its gets_oxygen_from chain; add part_of(lungs, member). The inverse needs two catalogue steps after the edit. |
| [biology-insert-0013](../records/biology/insert/biology-insert-0013.json) | universal, existential, inheritance, inverse | Keep the antibiotic restriction and bacteria target; add Antibiotic to Drug inheritance and treated_by/treats inverse, without naming a second member. |
| [biology-insert-0014](../records/biology/insert/biology-insert-0014.json) | universal, inverse, inheritance, existential | Keep the antiviral restriction and treats inverse; add AntiviralDrug to Drug inheritance and the viruses target. |
| [physics-insert-0013](../records/physics/insert/physics-insert-0013.json) | universal, existential, inheritance, subproperty | Keep the lepton restriction and charge consequence; add Lepton to ElementaryParticle inheritance and made_of to contains_material on the same constituent witness. |

All five drafts passed the existing HermiT checker: 20 pre-edit checks, 20 post-edit checks, plus consistency. Removing the target edited class rule while keeping the member/presuppositions made all 20 post-edit answers unavailable. This checks that the extra questions actually need that rule. No GPU/model audit, corpus evidence check, question wording audit at model scale, or production-record rewrite was performed. Some inverse/super-role questions are shallow; four formal types does not mean four equally difficult tasks.

The medication inheritance questions must say “treatments/substances” rather than “the drugs”, otherwise asking whether a drug is a drug would leak the answer. The lepton subproperty question is existential (“contains leptons”), not the invalid claim that every value of a broader relation inherits a restriction on its narrower relation.

### Which main records are closer, and which are thin

All IDs below are expansion/insert IDs. In each row, the thin group is the remaining IDs 0009–0020 in that topic.

| Topic | Four-type plans | Three-type candidates | Remaining thin records |
| --- | --- | --- | ---: |
| biology | 0011, 0012, 0013, 0014 | 0010 | 7 |
| chemistry | None | 0018 | 11 |
| finance | None | None | 12 |
| geography | None | 0009, 0014, 0018 | 9 |
| history | None | 0013, 0019, 0020 | 9 |
| literature | None | 0013 | 11 |
| mathematics | None | None | 12 |
| people | None | 0018, 0019, 0020 | 9 |
| physics | 0013 | None | 11 |
| technology | None | None | 12 |

Important special cases:

- Seven main inverse expansions have two existing questions but only one distinct type: biology/chemistry/finance/history/mathematics/people/technology `0016`. Each currently reverses through a second inverse axiom rather than gaining a second reasoning type.
- `people-insert-0017` looks richer on a tag-only scan: compatriot_of has transitivity and a citizenship chain. The supplied record has neither necessary extra bridge. The two real popes also require careful checks for pre-existing answers and citizenship changes; it is not an easy four-type record as supplied.
- The correspondence records `literature-insert-0017` and `mathematics-insert-0017` need a work authored by the fictional correspondent before their author_of chain can be used. Merely seeing the chain tag is insufficient.
- The equilibrium/dependency records `physics-insert-0017` and `technology-insert-0017` need a third endpoint and a legitimate bridge to use transitivity. A self-loop is not an additional useful question.
- `technology-insert-0018` already uses a self-chain, i.e. transitivity. Applying depends_on transitivity to recover the same endpoint neither gives another type nor another question and can bypass the edited fresh-relation rule.
- `chemistry-insert-0018` has a contains inverse, but another containment/transitivity target would need a further edge. Reusing “A contains C” under a second proof label is padding.

### Dev split

All 20 dev TBox/RBox expansion records were inspected. None has a demonstrated four-type plan on the supplied case under this audit. Five have three identified routes: biology d105, chemistry d106, geography d106, literature d106 and people d106. The other 15 have two. This is an analysis only; the frozen dev data was not modified.

### Every main record

The type count is the number of usable candidate operations identified under the stated limit, not a mathematical upper bound on arbitrary longer proofs. “Ready” means inventory/proof feasibility, not that four production questions already exist.

| Record | Box | Types identified | Status | Why / next work |
| --- | --- | --- | --- | --- |
| [biology-insert-0009](../records/biology/insert/biology-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [biology-insert-0010](../records/biology/insert/biology-insert-0010.json) | tbox | 3: inheritance, existential, inverse | three types | The acellular-pathogen consequence can be inverted with caused_by/caused. No fourth type is attached to this filler or its roles. |
| [biology-insert-0011](../records/biology/insert/biology-insert-0011.json) | tbox | 4: existential, chain, subproperty, inverse | short-path extension | Use the existing breathing-organ and oxygen-source questions; add has_part(gills) and part_of(gills, member). The inverse needs two catalogue steps after the edit. |
| [biology-insert-0012](../records/biology/insert/biology-insert-0012.json) | tbox | 4: existential, subproperty, chain, inverse | short-path extension | Add the lungs-to-air bridge and its gets_oxygen_from chain; add part_of(lungs, member). The inverse needs two catalogue steps after the edit. |
| [biology-insert-0013](../records/biology/insert/biology-insert-0013.json) | tbox | 4: universal, existential, inheritance, inverse | ready | Keep the antibiotic restriction and bacteria target; add Antibiotic to Drug inheritance and treated_by/treats inverse, without naming a second member. |
| [biology-insert-0014](../records/biology/insert/biology-insert-0014.json) | tbox | 4: universal, inverse, inheritance, existential | ready | Keep the antiviral restriction and treats inverse; add AntiviralDrug to Drug inheritance and the viruses target. |
| [biology-insert-0015](../records/biology/insert/biology-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [biology-insert-0016](../records/biology/insert/biology-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [biology-insert-0017](../records/biology/insert/biology-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [biology-insert-0018](../records/biology/insert/biology-insert-0018.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [biology-insert-0019](../records/biology/insert/biology-insert-0019.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [biology-insert-0020](../records/biology/insert/biology-insert-0020.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [chemistry-insert-0009](../records/chemistry/insert/chemistry-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [chemistry-insert-0010](../records/chemistry/insert/chemistry-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [chemistry-insert-0011](../records/chemistry/insert/chemistry-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [chemistry-insert-0012](../records/chemistry/insert/chemistry-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [chemistry-insert-0013](../records/chemistry/insert/chemistry-insert-0013.json) | tbox | 2: universal, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [chemistry-insert-0014](../records/chemistry/insert/chemistry-insert-0014.json) | tbox | 2: universal, inverse | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [chemistry-insert-0015](../records/chemistry/insert/chemistry-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [chemistry-insert-0016](../records/chemistry/insert/chemistry-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [chemistry-insert-0017](../records/chemistry/insert/chemistry-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [chemistry-insert-0018](../records/chemistry/insert/chemistry-insert-0018.json) | rbox | 3: transitivity, subproperty, inverse | three types | The new self-chain reaches contains, then its located_in inverse. A new transitivity question on contains needs another edge; the present containment conclusion is already the subproperty question. |
| [chemistry-insert-0019](../records/chemistry/insert/chemistry-insert-0019.json) | rbox | 2: subproperty, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [chemistry-insert-0020](../records/chemistry/insert/chemistry-insert-0020.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [finance-insert-0009](../records/finance/insert/finance-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [finance-insert-0010](../records/finance/insert/finance-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [finance-insert-0011](../records/finance/insert/finance-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [finance-insert-0012](../records/finance/insert/finance-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [finance-insert-0013](../records/finance/insert/finance-insert-0013.json) | tbox | 2: universal, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [finance-insert-0014](../records/finance/insert/finance-insert-0014.json) | tbox | 2: universal, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [finance-insert-0015](../records/finance/insert/finance-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [finance-insert-0016](../records/finance/insert/finance-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [finance-insert-0017](../records/finance/insert/finance-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [finance-insert-0018](../records/finance/insert/finance-insert-0018.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [finance-insert-0019](../records/finance/insert/finance-insert-0019.json) | rbox | 2: subproperty, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [finance-insert-0020](../records/finance/insert/finance-insert-0020.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [geography-insert-0009](../records/geography/insert/geography-insert-0009.json) | tbox | 3: inheritance, existential, inverse | three types | VolcanicLandform gives a formation existential; formed_by/formed adds an inverse. The inverse route takes two catalogue steps after the edit; a fourth type needs more inventory. |
| [geography-insert-0010](../records/geography/insert/geography-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [geography-insert-0011](../records/geography/insert/geography-insert-0011.json) | tbox | 2: existential, inheritance | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [geography-insert-0012](../records/geography/insert/geography-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [geography-insert-0013](../records/geography/insert/geography-insert-0013.json) | tbox | 2: universal, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [geography-insert-0014](../records/geography/insert/geography-insert-0014.json) | tbox | 3: universal, existential, inheritance | three types | VShapedProfile gives a carved_by existential and the Profile parent. Those provide three types; has_cross_section functionality alone is not an allowed fourth expansion question. |
| [geography-insert-0015](../records/geography/insert/geography-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [geography-insert-0016](../records/geography/insert/geography-insert-0016.json) | rbox | 2: inverse, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [geography-insert-0017](../records/geography/insert/geography-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [geography-insert-0018](../records/geography/insert/geography-insert-0018.json) | rbox | 3: chain, subproperty, symmetry | three types | The new chain reaches twinned_with, whose symmetry supplies a third operation. No fourth type is attached to the derived result. |
| [geography-insert-0019](../records/geography/insert/geography-insert-0019.json) | rbox | 2: subproperty, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [geography-insert-0020](../records/geography/insert/geography-insert-0020.json) | rbox | 2: subproperty, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [history-insert-0009](../records/history/insert/history-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [history-insert-0010](../records/history/insert/history-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [history-insert-0011](../records/history/insert/history-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [history-insert-0012](../records/history/insert/history-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [history-insert-0013](../records/history/insert/history-insert-0013.json) | tbox | 3: universal, chain, inverse | three types | buried_in offers a near-city/location chain and burial_place_of inverse. Multiple location/near-city questions still use the same chain type. |
| [history-insert-0014](../records/history/insert/history-insert-0014.json) | tbox | 2: universal, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [history-insert-0015](../records/history/insert/history-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [history-insert-0016](../records/history/insert/history-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [history-insert-0017](../records/history/insert/history-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [history-insert-0018](../records/history/insert/history-insert-0018.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [history-insert-0019](../records/history/insert/history-insert-0019.json) | rbox | 3: subproperty, chain, inverse | three types | buried_in has real location/near-city chains and burial_place_of inverse: three types, not four. |
| [history-insert-0020](../records/history/insert/history-insert-0020.json) | rbox | 3: subproperty, inverse, transitivity | three types | largest_church_of offers an inverse and located_in; a real Lyon-France bridge allows spatial transitivity through the edited church. This needs a longer path; the occupied largest-church inverse slot also needs expansion-safety review. |
| [literature-insert-0009](../records/literature/insert/literature-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [literature-insert-0010](../records/literature/insert/literature-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [literature-insert-0011](../records/literature/insert/literature-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [literature-insert-0012](../records/literature/insert/literature-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [literature-insert-0013](../records/literature/insert/literature-insert-0013.json) | tbox | 3: universal, existential, inverse | three types | CubistPainter provides follows_leader and painted_by has inverse painted. CubistPainter has no catalogue parent, so there is no fourth inheritance route yet. |
| [literature-insert-0014](../records/literature/insert/literature-insert-0014.json) | tbox | 2: universal, inverse | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [literature-insert-0015](../records/literature/insert/literature-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [literature-insert-0016](../records/literature/insert/literature-insert-0016.json) | rbox | 2: inverse, subproperty | hard | Both current questions use inverse. author_of to created adds subproperty, but additional written_by chains need an author/work anchor for the invented writer; they would still not provide four types. |
| [literature-insert-0017](../records/literature/insert/literature-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | corresponded_with has an author_of chain, but the fictional correspondent has no work supplied in edit.states. A book/work anchor would unlock a third type; a fourth still needs more inventory. |
| [literature-insert-0018](../records/literature/insert/literature-insert-0018.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [literature-insert-0019](../records/literature/insert/literature-insert-0019.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [literature-insert-0020](../records/literature/insert/literature-insert-0020.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [mathematics-insert-0009](../records/mathematics/insert/mathematics-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [mathematics-insert-0010](../records/mathematics/insert/mathematics-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [mathematics-insert-0011](../records/mathematics/insert/mathematics-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [mathematics-insert-0012](../records/mathematics/insert/mathematics-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [mathematics-insert-0013](../records/mathematics/insert/mathematics-insert-0013.json) | tbox | 2: universal, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [mathematics-insert-0014](../records/mathematics/insert/mathematics-insert-0014.json) | tbox | 2: universal, inverse | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [mathematics-insert-0015](../records/mathematics/insert/mathematics-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [mathematics-insert-0016](../records/mathematics/insert/mathematics-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [mathematics-insert-0017](../records/mathematics/insert/mathematics-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | corresponded_with has an author_of chain, but the fictional correspondent has no work supplied in edit.states. A book/work anchor would unlock a third type; a fourth still needs more inventory. |
| [mathematics-insert-0018](../records/mathematics/insert/mathematics-insert-0018.json) | rbox | 2: transitivity, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [mathematics-insert-0019](../records/mathematics/insert/mathematics-insert-0019.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [mathematics-insert-0020](../records/mathematics/insert/mathematics-insert-0020.json) | rbox | 2: subproperty, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [people-insert-0009](../records/people/insert/people-insert-0009.json) | tbox | 2: inheritance, existential | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [people-insert-0010](../records/people/insert/people-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [people-insert-0011](../records/people/insert/people-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [people-insert-0012](../records/people/insert/people-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [people-insert-0013](../records/people/insert/people-insert-0013.json) | tbox | 2: universal, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [people-insert-0014](../records/people/insert/people-insert-0014.json) | tbox | 2: universal, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [people-insert-0015](../records/people/insert/people-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [people-insert-0016](../records/people/insert/people-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [people-insert-0017](../records/people/insert/people-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | Only symmetry and subproperty are usable from the supplied pair. The compatriot role advertises transitivity and a citizenship chain, but neither needed bridge is supplied. The two real popes also require pre-existing-answer/expansion-safety checks before any proposed extra answer can count. |
| [people-insert-0018](../records/people/insert/people-insert-0018.json) | rbox | 3: chain, subproperty, inverse | three types | The new chain reaches student_of, whose teacher_of inverse supplies a third type. has_father properties used only in the background do not create edit-dependent extra question types. |
| [people-insert-0019](../records/people/insert/people-insert-0019.json) | rbox | 3: subproperty, chain, inverse | three types | buried_in supplies location/near-city chains and burial_place_of inverse: three types, not four. |
| [people-insert-0020](../records/people/insert/people-insert-0020.json) | rbox | 3: subproperty, chain, inverse | three types | born_in supplies a spatial chain and birthplace_of inverse: three types, not four. |
| [physics-insert-0009](../records/physics/insert/physics-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [physics-insert-0010](../records/physics/insert/physics-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [physics-insert-0011](../records/physics/insert/physics-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [physics-insert-0012](../records/physics/insert/physics-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [physics-insert-0013](../records/physics/insert/physics-insert-0013.json) | tbox | 4: universal, existential, inheritance, subproperty | ready | Keep the lepton restriction and charge consequence; add Lepton to ElementaryParticle inheritance and made_of to contains_material on the same constituent witness. |
| [physics-insert-0014](../records/physics/insert/physics-insert-0014.json) | tbox | 2: universal, inverse | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [physics-insert-0015](../records/physics/insert/physics-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [physics-insert-0016](../records/physics/insert/physics-insert-0016.json) | rbox | 2: inverse, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [physics-insert-0017](../records/physics/insert/physics-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The broader role is transitive, but the one supplied pair has no third-endpoint equilibrium/dependency bridge. A self-loop or a reflexive question is not a new reasoning test. A third distinct type needs an extra anchor; a fourth needs more inventory. |
| [physics-insert-0018](../records/physics/insert/physics-insert-0018.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [physics-insert-0019](../records/physics/insert/physics-insert-0019.json) | rbox | 2: subproperty, symmetry | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [physics-insert-0020](../records/physics/insert/physics-insert-0020.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [technology-insert-0009](../records/technology/insert/technology-insert-0009.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [technology-insert-0010](../records/technology/insert/technology-insert-0010.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [technology-insert-0011](../records/technology/insert/technology-insert-0011.json) | tbox | 2: existential, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [technology-insert-0012](../records/technology/insert/technology-insert-0012.json) | tbox | 2: existential, subproperty | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [technology-insert-0013](../records/technology/insert/technology-insert-0013.json) | tbox | 2: universal, chain | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [technology-insert-0014](../records/technology/insert/technology-insert-0014.json) | tbox | 2: universal, inverse | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [technology-insert-0015](../records/technology/insert/technology-insert-0015.json) | rbox | 2: symmetry, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [technology-insert-0016](../records/technology/insert/technology-insert-0016.json) | rbox | 1: inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [technology-insert-0017](../records/technology/insert/technology-insert-0017.json) | rbox | 2: symmetry, subproperty | hard | The broader role is transitive, but the one supplied pair has no third-endpoint equilibrium/dependency bridge. A self-loop or a reflexive question is not a new reasoning test. A third distinct type needs an extra anchor; a fourth needs more inventory. |
| [technology-insert-0018](../records/technology/insert/technology-insert-0018.json) | rbox | 2: transitivity, subproperty | hard | The fresh self-chain is already transitivity; relabelling the same A-to-C result with depends_on transitivity would repeat the existing target and can bypass the edited fresh-relation rule. Only transitivity and subproperty are presently distinct usable types. |
| [technology-insert-0019](../records/technology/insert/technology-insert-0019.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [technology-insert-0020](../records/technology/insert/technology-insert-0020.json) | rbox | 2: subproperty, inverse | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |

### Every dev record

| Record | Box | Types identified | Status | Why / next work |
| --- | --- | --- | --- | --- |
| [biology-insert-d105](../dev/biology/insert/biology-insert-d105.json) | tbox | 3: inheritance, existential, inverse | three types | The cellular-pathogen consequence can be inverted with caused_by/caused. There is no fourth current type. |
| [biology-insert-d106](../dev/biology/insert/biology-insert-d106.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [chemistry-insert-d105](../dev/chemistry/insert/chemistry-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [chemistry-insert-d106](../dev/chemistry/insert/chemistry-insert-d106.json) | rbox | 3: transitivity, subproperty, inverse | three types | The new self-chain reaches contains; located_in supplies its inverse. Further spatial transitivity needs another anchor and a different conclusion. |
| [finance-insert-d105](../dev/finance/insert/finance-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [finance-insert-d106](../dev/finance/insert/finance-insert-d106.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [geography-insert-d105](../dev/geography/insert/geography-insert-d105.json) | tbox | 2: existential, inheritance | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [geography-insert-d106](../dev/geography/insert/geography-insert-d106.json) | rbox | 3: chain, subproperty, inverse | three types | The new route reaches on_river/in_drainage_basin_of; flows_through supplies an inverse through on_river. Further drainage steps repeat chain reasoning. |
| [history-insert-d105](../dev/history/insert/history-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [history-insert-d106](../dev/history/insert/history-insert-d106.json) | rbox | 2: chain, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [literature-insert-d105](../dev/literature/insert/literature-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [literature-insert-d106](../dev/literature/insert/literature-insert-d106.json) | rbox | 3: transitivity, subproperty, inverse | three types | The new self-chain reaches inspired_by; inspired supplies its inverse. No fourth named type is present. |
| [mathematics-insert-d105](../dev/mathematics/insert/mathematics-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [mathematics-insert-d106](../dev/mathematics/insert/mathematics-insert-d106.json) | rbox | 2: transitivity, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [people-insert-d105](../dev/people/insert/people-insert-d105.json) | tbox | 2: inheritance, existential | hard | The edited restriction fixes a filler/value. Its catalogued role/filler links provide the listed types; alternate values, wordings and another chain of the same kind do not add types. |
| [people-insert-d106](../dev/people/insert/people-insert-d106.json) | rbox | 3: chain, subproperty, inverse | three types | The new chain reaches student_of; teacher_of supplies its inverse. Father/grandfather steps in the real bridge are not independent new types about the edited relation. |
| [physics-insert-d105](../dev/physics/insert/physics-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [physics-insert-d106](../dev/physics/insert/physics-insert-d106.json) | rbox | 2: transitivity, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |
| [technology-insert-d105](../dev/technology/insert/technology-insert-d105.json) | tbox | 2: inheritance, existential | hard | The new parent supplies inheritance and a single existential consequence. Its reachable roles do not currently provide two additional independent operations. |
| [technology-insert-d106](../dev/technology/insert/technology-insert-d106.json) | rbox | 2: transitivity, subproperty | hard | The edited property and linked real role provide the listed operations. Reversing/rewording the same consequence, or using an independent background property, does not produce four types. |

Sources: [current templates](../TEMPLATES.md), [proof-path and expansion construction rules](../BUILD_RULES.md), [concept catalogue](../CONCEPTS.md), [relation catalogue](../RELATIONS.md). The one-/two-case and question-count passages are not fully synchronized across those files; this report separates proof feasibility from those layout conventions.
