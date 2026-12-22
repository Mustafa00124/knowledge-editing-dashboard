# RBox revision questions · design audit

The original audit below covers the 60 main revisions. Its counts and candidate table describe the records before the pilot.

## Live question contract

Each of the 60 RBox revisions has two independent cases. Questions 1 and 3 apply the edited rule to stored facts. Questions 2 and 4 each apply the same rule to the same case and use at least one additional fact to reach a different endpoint. Every prompt stands alone. Scope the relation naturally so a complete answer has at most three members. An empty answer means no matches in that scope. An unknown answer is distinct from an empty set.

An extra inference can preserve the old members of a set. If a conflicting premise is discarded, remove the displaced member. When multiple repairs are supported, score one complete set from an accepted world. Reject any design that admits the unchanged set as a complete revised answer.

Run `python scripts/audit_rbox_revision.py` from the project root after updating the formal reports. It checks the live quartets, changed answer sets, choice and binary variants, and whether an extended question shares premises with its direct question and adds a new premise. It also checks the saved HermiT results, input fingerprints and justification verdicts. These checks cannot establish real-world completeness or rule out a linguistic shortcut. Review those separately.

## People and Geography pilot

These two topics now use four open questions per revision. Each application is followed by a question that retrieves a further fact. A list can contain up to three entities. Compare complete sets in any order. The explicit answer None means no eligible item in the question's domain.

For Geography 0015, consider each city and its home country separately. For 0017, restrict border queries to the 1986 European Communities entrants or Canada's USMCA partners. For 0018, include partial continental territory. For 0019, use the Tagus and Elbe to keep the answer sets small.

Geography 0020 has two possible repairs. Keeping capital uniqueness replaces the old capitals. Keeping the old capitals instead permits multiple capitals. Score a complete answer from either repair on the open and choice questions. An old capital alone fails. The yes/no variants and landmark questions have the same answers in both repairs. Each question is scored independently.


## Why the original questions repeated

Thirty edits are role chains when transitivity counts as R ∘ R ⊑ R. Nine use Trans(R) and the father record writes the same form explicitly. The other twenty chains combine roles or change the output role. The remaining edits comprise ten each of symmetry, inverse and inclusion. The last inference on a question can differ from the edit that enables it.

The two questions for each case share the listed premises in 116 of 120 pairs. The second question ends with an inverse in 102 pairs, symmetry in 12, an additional chain in four and inclusion in two. Inverse readings can test a different retrieval direction but often assert the same proposition. Count them as alternate wording or direction checks outside the primary score. An inverse **edit** remains a legitimate application.

## Proposed four questions

Keep two applications and two further consequences. Give each question its own prompt with no prior question, answer, or multiple-choice list in context.

1. Apply the edited axiom to case A.
2. Ask a new question that requires case A's result and one further, independently checked relationship.
3. Apply the same edited axiom to case B, using a different instance.
4. Ask a new question that requires case B's result and a further relationship. Prefer a different relationship when it fits the topic.

A follow-up asks for a new endpoint. For example, after making land borders transitive, France borders Portugal through Spain. Ask which of Lisbon, Tokyo and Reykjavík is the capital of a country sharing a land border with France. Include a none option. Lisbon requires both the new border and the capital fact. For Canada and Mexico, a possible different follow-up asks about a currency used in a country bordering Canada. Never give Portugal or Mexico in the corresponding follow-up. A bare question about Portugal's capital would survive removal of the edit.

Use an ordinary relational query with an existential intermediate, e.g. ∃y [land_border(France,y) ∧ capital_of(city,y)]. This does not assert a new general law about France. For multiple choice, evaluate each option against the full eligible set of intermediate entities. Do not constrain the solver to the intended intermediate by construction.

## Acceptance tests before replacing questions

- Store the edited axiom, all required facts and the final inference separately. Compare proofs across questions after normalizing inverse roles and symmetric argument order. Reject the same claim with different wording, distractors, polarity, or answer direction.
- Check all options before and after the edit. Require a unique answer that changes. Lack of a proof is not evidence for a negative answer. Establish negative facts or specify an explicit finite choice interpretation.
- Remove the edit and require the new answer to lose support. Separately remove the extra relationship and require the follow-up to lose support while its application still works. Test alternative paths and repeated rule applications. Verify that an unchanged fact alone cannot answer the prompt.
- Check the model's knowledge of each added fact separately. Keep that diagnostic apart from the non-target denominator. Report application and further propagation separately, averaging within each record. Two linked questions share an inference.
- Audit options and polarities separately. Currently 236 of 240 original choices are “None of them” and zero edited choices are. A better proof design alone leaves this shortcut intact. Counterbalance polarity and include unchanged controls outside edit success scoring.
- If a natural extension fails, try another relation or a different real case. If four verified questions per record are mandatory, hold the migration until all 60 pass. A two-application comparison is available across all 60 in the meantime.

## Coverage and limits

The original design audit tested two positive applications and a hypothetical extension per record. The table below documents those initial ideas. Refer to the records and their formal files for the implemented cases.

The first two columns after the ID distinguish the edited rule from the final step in the current Q2 and Q4. Bold entries are candidate **relations to investigate**, not approved keys. Finance 0018 and Literature 0018 already have a second chain step. Some candidate topics may make the answer guessable, especially eponymous units, or give the same endpoint through an older fact. These still need the tests above.

| Record | Edit | Current final step | Case A and possible extension | Case B and possible extension |
|---|---|---|---|---|
| biology-replace-0015 | Symmetry | inverse | zebras → lions → **animal family** | seals → orcas → **mammal order** |
| biology-replace-0016 | Inverse | inverse | elk → wolves → **social group name** | gazelles → cheetahs → **distinctive hunting adaptation** |
| biology-replace-0017 | Transitivity | inverse | lion → grass → **plant family** | blue whale → phytoplankton → **ecological role** |
| biology-replace-0018 | Chain | inverse | adrenaline → kidney → **organ system** | insulin → duodenum → **larger anatomical structure** |
| biology-replace-0019 | Chain | inverse | mosquito → malaria → **causative organism type** | tick → lyme disease → **bacterial genus** |
| biology-replace-0020 | Inclusion | inverse | penicillin → syphilis → **causative bacterium** | quinine → malaria → **infectious parasite genus** |
| chemistry-replace-0015 | Symmetry | inverse | crude oil → petrol → **engine type** | sugar cane → sugar → **common culinary use** |
| chemistry-replace-0016 | Inverse | inverse | urea → friedrich wohler → **birth country** | quinine → woodward → **Nobel prize category** |
| chemistry-replace-0017 | Transitivity | inverse | hydrochloric acid → vinegar → **principal acid** | stomach acid → lemon juice → **principal acid** |
| chemistry-replace-0018 | Chain | inverse | berkelium → california → **state capital** | darmstadtium → germany → **national capital** |
| chemistry-replace-0019 | Chain | inverse | einsteinium → germany → **national capital** | fermium → italy → **national capital** |
| chemistry-replace-0020 | Inclusion | symmetry | sugar → water → **molecular formula** | table salt → water → **normal freezing point** |
| finance-replace-0015 | Symmetry | inverse | linkedin → microsoft → **founder** | whole foods → amazon → **founder** |
| finance-replace-0016 | Inverse | inverse | jensen huang → nvidia → **signature product category** | tim cook → apple → **founding city** |
| finance-replace-0017 | Transitivity | symmetry | coca cola → kelloggs → **breakfast brand** | apple → whirlpool → **appliance brand** |
| finance-replace-0018 | Chain | chain | honda → new york city → **containing country** | alibaba → new york city → **containing country** |
| finance-replace-0019 | Chain | inverse | denmark → euro → **issuing central bank** | saudi arabia → us dollar → **issuing central bank** |
| finance-replace-0020 | Inclusion | inverse | amy hood → microsoft → **founder** | brian olsavsky → amazon → **founding city** |
| geography-replace-0015 | Symmetry | inverse | france → lyon → **river through city** | japan → kyoto → **island containing city** |
| geography-replace-0016 | Inverse | inverse | kenya → nairobi → **major national park in city** | peru → lima → **river through city** |
| geography-replace-0017 | Transitivity | symmetry | france → portugal → **capital** | canada → mexico → **currency** |
| geography-replace-0018 | Chain | inverse | cairo → africa → **highest mountain** | bangkok → asia → **highest mountain** |
| geography-replace-0019 | Chain | inverse | vienna → hungary → **national currency** | cologne → switzerland → **federal city** |
| geography-replace-0020 | Inclusion | inverse | casablanca → morocco → **currency** | almaty → kazakhstan → **currency** |
| history-replace-0015 | Symmetry | inverse | abraham lincoln → john wilkes booth → **profession** | jfk → oswald → **birthplace** |
| history-replace-0016 | Inverse | inverse | roman empire → augustus → **birth name** | mongol empire → genghis khan → **birth name** |
| history-replace-0017 | Transitivity | inverse | elizabeth ii → edward viii → **royal house** | barack obama → bill clinton → **birthplace** |
| history-replace-0018 | Chain | inverse | anton chekhov → germany → **national capital** | mlk → tennessee → **state capital** |
| history-replace-0019 | Chain | inverse | romulus → italy → **currency** | kubitschek → brazil → **currency** |
| history-replace-0020 | Inclusion | inverse | peters basilica → vatican city → **currency** | our lady of peace → ivory coast → **currency** |
| literature-replace-0015 | Symmetry | inverse | romeo and juliet → west side story → **composer** | emma → clueless → **film director** |
| literature-replace-0016 | Inverse | inverse | herman melville → moby dick → **protagonist** | austen → pride and prejudice → **protagonist** |
| literature-replace-0017 | Transitivity | symmetry | neil gaiman → stephen baxter → **other work authored** | peter straub → owen king → **other work authored** |
| literature-replace-0018 | Chain | chain | guernica → madrid → **containing country** | starry night → new york → **containing country** |
| literature-replace-0019 | Chain | inverse | mona lisa → verrocchio → **other artwork** | school of athens → perugino → **other artwork** |
| literature-replace-0020 | Inclusion | inverse | mary shelley → frankenstein → **main character** | tolstoy → war and peace → **original language** |
| mathematics-replace-0015 | Symmetry | inverse | pythagorean theorem → law of cosines → **trigonometric function in formula** | fermats little theorem → eulers theorem → **number-theoretic function in statement** |
| mathematics-replace-0016 | Inverse | inverse | fermat s last theorem → andrew wiles → **birth country** | poincare conjecture → perelman → **birth city** |
| mathematics-replace-0017 | Transitivity | inverse | jacob bernoulli → euler → **other theorem attributed** | lindemann → courant → **institute named after him** |
| mathematics-replace-0018 | Chain | inverse | basel problem → johann bernoulli → **birth city** | konigsberg → johann bernoulli → **sibling** |
| mathematics-replace-0019 | Chain | symmetry | newton → leibniz → **notation introduced** | bolyai → lobachevsky → **nationality** |
| mathematics-replace-0020 | Inclusion | inverse | alan turing → bletchley park → **country** | von neumann → ias → **city** |
| people-replace-0015 | Symmetry | inverse | orville → wilbur → **birthplace** | emily → charlotte → **novel authored** |
| people-replace-0016 | Inverse | inverse | alexander the great → philip ii → **kingdom ruled** | elizabeth i → henry viii → **dynasty** |
| people-replace-0017 | Chain | symmetry | socrates → aristotle → **work authored** | faure → philip glass → **musical work composed** |
| people-replace-0018 | Transitivity | subproperty | elizabeth ii → george v → **predecessor on throne** | george vi → edward vii → **royal house** |
| people-replace-0019 | Chain | inverse | prince william → queen camilla → **birth surname** | elizabeth i → jane seymour → **royal child** |
| people-replace-0020 | Inclusion | inverse | isaac newton → westminster abbey → **city** | napoleon → invalides → **city** |
| physics-replace-0015 | Symmetry | inverse | earth → moon → **phase cycle duration** | mars → phobos → **orbital period** |
| physics-replace-0016 | Inverse | inverse | atomic nucleus → ernest rutherford → **birth country** | electron → thomson → **Nobel prize category** |
| physics-replace-0017 | Transitivity | inverse | uranium 238 → protactinium 234 → **atomic number** | radium 226 → polonium 218 → **chemical symbol** |
| physics-replace-0018 | Chain | inverse | titan → sun → **stellar classification** | moon → sun → **nearest other star** |
| physics-replace-0019 | Chain | inverse | radium → poland → **national capital** | uranus → germany → **national capital** |
| physics-replace-0020 | Inclusion | inverse | joule → james joule → **nationality** | watt → james watt → **invention improved** |
| technology-replace-0015 | Symmetry | inverse | iphone 14 → iphone 15 → **manufacturer** | windows 10 → windows 11 → **developer** |
| technology-replace-0016 | Inverse | inverse | java → james gosling → **birth country** | minecraft → markus persson → **game studio founded** |
| technology-replace-0017 | Transitivity | inverse | elementary os → debian → **package format** | rocky linux → fedora → **package manager** |
| technology-replace-0018 | Chain | inverse | git → dennis ritchie → **other system co-created** | hadoop → james gosling → **programming language designed** |
| technology-replace-0019 | Chain | inverse | nintendo switch → japan → **currency** | xbox series x → united states → **capital** |
| technology-replace-0020 | Inclusion | inverse | unix → bell labs → **parent company at founding** | smalltalk → xerox parc → **founding city** |
