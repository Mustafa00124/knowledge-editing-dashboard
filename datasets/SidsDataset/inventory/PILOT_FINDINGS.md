# Pilot v0 findings (2026-11-18)

Three agents each wrote the 20 revision records of one topic (geography,
people, history) from TEMPLATES.md draft v0. The records were removed
afterwards (they remain in git history at commit b1d402a); this file keeps
what they taught us. Generation now runs one topic at a time.

## What worked

- **ABox role edits with chains.** "The Tokyo Skytree stands in Lima" gave
  "Which time zone is the Tokyo Skytree in?" and "On which continent is it?",
  both needing a real rule, with stored bridges and rare conclusions (Dolma:
  Durban + summer solstice 20, Sky Tower + New Zealand Standard Time 10).
- Contextual and functional questions were straightforward to write.
- Agents reported gaps honestly when told to, rather than inventing axioms.

## What broke, in all three topics

1. **No inheritance question on concept assertions.** Sibling classes shared
   every superclass (both volcanoes, both pharaohs, both laureates), so
   "Is Mount Shasta a volcano?" stays yes. Agents fell back on restating the
   sibling class, which duplicates the functional question.
2. **Class axioms that restate membership.** "Moonwalker ⊑ ∃walked_on.Moon"
   is the definition of a moonwalker; the pharaoh ∃ and ∀ axioms named the
   same fact twice; fjord and ria shared their universal, so it never
   flipped.
3. **Universal restrictions on concept assertions push the edit onto stored
   fillers.** Japan as an Allied power makes the USA an Axis power; Luray
   Caverns as a lava tube makes limestone volcanic rock. A second, unstated
   change makes the answer depend on what the model gives up.
4. **Subproperty restates the edit.** "In which city is the Skytree
   located?" has the edit's own subject and answer; it read as a paraphrase in
   every topic and clashed with the pair rule.
5. **RBox revisions are counterintuitive** ("Is Kenya the capital of
   Nairobi?", "'Founded' is symmetric"). Kept deliberately: the test is
   whether methods propagate such edits. The only determinate forms found were
   replacing an inverse or asymmetry with symmetry, and a subproperty with
   disjointness; symmetric to asymmetric is open when both directions are
   stored.
6. **TBox inclusion revisions rewrite the taxonomy** ("Every lava tube is a
   volcano", "Axis powers were neutral") and need superclasses CONCEPTS.md did
   not have; property revisions ("every stratovolcano has gentle slopes") read
   as ordinary counterfactuals.
7. **Many-valued replace is not a real replace**: adding a value does not
   remove the old one, so no functional question and weaker flips.

## Smaller lessons

- The inventory claimed tags RELATIONS.md does not have (chains on the
  one-to-one roles, functional on `executed_in`, chains on the superlatives).
  Cross-check every inventory claim against RELATIONS.md mechanically.
- `derivability` was read two ways; it labels the **original-world**
  conclusion (the `fact`), since the edited answer is never in any corpus.
- Three-term `AND` queries return 0 as an artefact; use two-term
  co-occurrences or short phrases.
- Three agents share one infini-gram rate limit (and `staging/count_blocked_until`):
  count from one agent at a time.
- Famous members make even class-rule conclusions stored (all 12 moonwalkers
  are "astronaut" in every mention; Louis XVI and Paris); pick mid-fame
  members.
- Revision of place-of-death style facts contradicts unmentioned stored facts
  (exile place against place of death); the record must name such knock-on
  facts or avoid them.
