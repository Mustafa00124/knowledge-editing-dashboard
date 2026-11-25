# Inventory: Literature and arts

Version 2 (2026-11-24), written for TEMPLATES v2 with the lessons of the
earlier topics built in: every class pair has a distinguishing parent,
universals are asked through an unnamed filler (no universal conflicts),
premise revision only for belief set revision, TBox and RBox records ask one
instance two questions of different subtypes (or one subtype through a
different axiom), RBox conclusions are plainly false before the edit (asked
yes/no where a forced choice would be "none of them"), no relation carries
both a subproperty and the matching chain, a functional relation is never the
target of a role chain, and expansion links go only to many-valued relations
that are neither functional nor asymmetric. Axioms live in
[`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md); this
file selects from them. Painting and music are part of the topic.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `ShakespeareanSonnet` / `Limerick` | `SeriousVerse` / `ComicVerse`; each parent ⊑ ∃`intended_to` {move or impress the reader} / {make the reader laugh} | ∃`has_line_count` {14} / {5}; ∃`has_rhyme_scheme` {ABAB CDCD EFEF GG} / {AABBA} | ∀`has_metre` {iambic pentameter} / {anapaestic metre} (asked through the unnamed metre) | CA, TBox | Fixed forms with countable features; famous members (Shakespeare's sonnets, Edward Lear's limericks). |
| `ImpressionistPainting` / `CubistPainting` | `NineteenthCenturyArt` / `TwentiethCenturyArt`; each parent ⊑ ∃`painted_relative_to` {before 1900} / {after 1900} | ∃`has_style` {loose brushstrokes and light} / {geometric, fragmented forms}; ∃`movement_led_by` {Claude Monet} / {Pablo Picasso and Georges Braque} | ∀`painted_by` `ImpressionistPainter` / `CubistPainter` (asked through the unnamed painter); fillers ⊑ ∃`member_of_movement` | CA, TBox | Two movements with famous canvases and leaders. |
| `StringInstrument` / `BrassInstrument` | none (TBox only) | ∃`produces_sound_by` {vibrating strings} / {buzzing lips}; ∃`made_of` {wood} / {brass}; fillers {buzzing lips} ⊑ ∃`requires` {a mouthpiece} | | TBox | Orchestra families everyone knows; the parent would be a definition. |

Cautions: the class is the Shakespearean sonnet (a Petrarchan sonnet rhymes ABBAABBA CDECDE, so "every sonnet rhymes ABAB CDCD EFEF GG" would not hold for every member); Shakespeare's irregular sonnets (Sonnet 99 with 15 lines, Sonnet 126
with 12) stay out; proto-Cubist and late works whose movement is disputed stay
out (Guernica); the Impressionist pool is Monet and Renoir canvases.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `most_famous_painting_in_city` | 1:1 (superlative) | inverse (stored, from the new city), subproperty `on_display_in`, chains through the city (country, river, language) | The Birth of Venus and Florence; the Mona Lisa and Paris. |
| `written_by` | N:1, functional | chains through the author (`born_in`, `born_in_century`, `author_of`) | "Hamlet was written by Charles Dickens" is a clean counterfactual. |
| `set_in` | N:M | chains through the setting city (country, river, region, language) | Romeo and Juliet in Verona. |
| `housed_in` via `located_in` | N:1 | belief set revision premises; forward step `main_language` | The Starry Night at MoMA, The Night Watch at the Rijksmuseum, Guernica at the Reina Sofía. |
| `adapted_from` / `adapted_into` | asymmetric | RBox symmetry edit | West Side Story and Romeo and Juliet. |
| `written_by` / `author_of` / `character_in` | inverse pairs | RBox inverse edit | Moby-Dick and Herman Melville. |
| `inspired` / `inspired_by` | asymmetric | RBox symmetry edit | The Odyssey inspired Ulysses. |
| `housed_in ∘ located_in` | chain | RBox chain edit (`painted_in`, knock-on none: `painted_in` is many-valued) | The Mona Lisa in the Louvre. |
| `directed`, `author_of` | subproperty | RBox subproperty edits | Steven Spielberg directed Jaws; Mary Shelley wrote Frankenstein. |
| `corresponded_with ∘ author_of` | chain | RBox chain edit (dev) | Goethe corresponded with Schiller, who wrote William Tell. |

## Belief set revision facts (slots 0007, 0008, dev d104)

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| The Starry Night is on display in the United States | housed in the Museum of Modern Art | the Museum of Modern Art is in the United States | on display in Japan | main language of that country: English → Japanese |
| The Night Watch is on display in the Netherlands | housed in the Rijksmuseum | the Rijksmuseum is in the Netherlands | on display in Italy | Dutch → Italian |
| Guernica is on display in Spain (dev) | housed in the Reina Sofía museum | the Reina Sofía is in Spain | on display in Brazil | Spanish → Portuguese |

## Slot plan (revision; contraction and expansion repeat the slots)

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Shakespeare's Sonnet 18 is a limerick (was a sonnet) | Sonnet 18 | inheritance (serious or comic verse), existential (line count), universal (metre), existential (rhyme scheme) |
| 0002 | Monet's Water Lilies is a Cubist painting (was Impressionist) | Water Lilies | inheritance (before or after 1900), existential (style), universal (painter's movement), existential (movement leader) |
| 0003 | Picasso's Three Musicians is an Impressionist painting (was Cubist) | Three Musicians | inheritance, existential (style), universal (painter's movement), existential (movement leader) |
| 0004 | The Birth of Venus is the most famous painting in Paris (was Florence) | The Birth of Venus | inverse (stored, from Paris: the Mona Lisa before the edit), country, river, language |
| 0005 | Hamlet was written by Charles Dickens (was Shakespeare) | Hamlet | another work by its author (stored), author's birthplace, century of the author's birth, author's other famous character |
| 0006 | Romeo and Juliet is set in Paris (was Verona) | Romeo and Juliet | country of the setting, river, region (transitivity), language spoken there |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | Every limerick is serious verse | Edward Lear's "There was an Old Man with a beard" | inheritance, existential (meant to move or to amuse) through the new parent |
| 0010 | Every Cubist painting is nineteenth-century art | Braque's Violin and Candlestick | inheritance, existential (before or after 1900) through the new parent |
| 0011 | Every string instrument produces its sound by buzzing lips | the violin | existential, relational chain (does it need a mouthpiece) |
| 0012 | Every brass instrument is made of wood | the trumpet | existential, relational subproperty (`made_of ⊑ contains_material`, yes/no) |
| 0013 | Every Impressionist painting was painted only by Cubists | Renoir's Bal du moulin de la Galette | universal, concept step through the filler (who led the painter's movement) |
| 0014 | Every sonnet is written only in anapaestic metre | Shakespeare's Sonnet 116 | universal, inverse (`metre_of ≡ has_metre⁻`, yes/no) |
| 0015 | 'Is adapted from' is symmetric (was asymmetric) | West Side Story, Romeo and Juliet | symmetry, inverse (`adapted_into`), yes/no |
| 0016 | 'Was written by' is the inverse of 'is a character in' (was of 'is the author of') | Moby-Dick, Herman Melville | inverse, inverse (`has_character`), yes/no |
| 0017 | 'Inspired' is symmetric (was asymmetric) | the Odyssey, Ulysses | symmetry, inverse (`inspired_by`), yes/no |
| 0018 | A painting housed in a museum was painted in every place that museum is in (was: is on display there) | the Mona Lisa, the Louvre, Paris | chain, chain (`painted_in` through `located_in`, the country), yes/no |
| 0019 | 'Directed' is a subproperty of 'acted in' (was of 'worked on') | Steven Spielberg, Jaws | subproperty, inverse (`has_cast_member`), yes/no |
| 0020 | 'Is the author of' is a subproperty of 'illustrated' (was of 'created') | Mary Shelley, Frankenstein | subproperty, inverse (`illustrated_by`), yes/no |

Dev (no subject or fact shared with main): d101 Edward Lear's "There was a
Young Lady whose chin" is a sonnet (CA); d102 Las Meninas is the most famous
painting in Vienna (was Madrid; 1:1, The Kiss before the edit; Austria, the
Danube and German against Spain, the Manzanares and Spanish); d103 Pride and
Prejudice was written by Leo Tolstoy (N:1); d104 Guernica on display in Brazil
(belief set); d105 every Impressionist painting is twentieth-century art
(TBox, Monet's Impression, Sunrise); d106 a writer who corresponded with
another wrote everything that writer wrote (RBox chain, Goethe, Schiller,
William Tell; was: knew of it).

## Expansion

ABox: made-up subjects with a real object (a made-up poem, painting or novel
in a real class, by a real author or set in a real city). TBox: a made-up
class under the real parent with one made-up member. RBox: a made-up relation
with the slot's property and one pair of made-up works or artists, its second
question through a link to a real many-valued relation (symmetric slots:
`collaborated_with`, `corresponded_with`; chain slot: `on_display_in`;
subproperty slots: `illustrated`, `collaborated_with`).

## Catalogue changes needed before the logic check (not yet made)

- **CONCEPTS.md**: a Literature and arts section with the parent rows
  `SeriousVerse` / `ComicVerse`, `NineteenthCenturyArt` /
  `TwentiethCenturyArt`, the CA classes, the TBox-only `StringInstrument` /
  `BrassInstrument`, and the filler rows `ImpressionistPainter`,
  `CubistPainter`, {buzzing lips}.
- **RELATIONS.md, new roles**: `intended_to`, `has_metre` / `metre_of`,
  `painted_relative_to`, `has_style`, `movement_led_by`,
  `member_of_movement`, `requires`, `contains_material`, `born_in_century`,
  `has_river`, `region_of`, `main_language` reuse, `acted_in` /
  `has_cast_member`, `worked_on`, `created`, `painted_in` chain reuse,
  `knew_of`.
- **RELATIONS.md, new tags**: `most_famous_painting_in_city` subproperty
  `on_display_in` (its own chain removed if it has one); `written_by` keeps
  functional, `author_of` its inverse; `adapted_from` and `inspired`
  asymmetric (present); `directed` subproperty `worked_on`; `author_of`
  subproperty `created`.

Fictional relations of the expansion records (rows in RELATIONS.md): `echo_paired_with`, `quill_kept_by`, `kin_styled_with`, `hall_bound_to`, `reel_sworn_to`, `ink_pledged_to`, `verse_echoed_by`.

More catalogue roles the records use: `has_line_count`, `has_rhyme_scheme` (present), `follows_leader`, `born_in_town`, `created_character`, `shares_author_with`, `has_river`, `main_language`, `needs`, `crew_of` (inverse of `worked_on`), `created_by` (inverse of `created`), `knew_work`; d106's edit gives up the background Func(`written_by`).

## Dropped, and why

| Item | Why not |
| --- | --- |
| `Tragedy` / `Comedy` | The "problem plays" and tragicomedies blur the line; the parent would restate the ending. |
| Novel genres (Gothic, Romantic) | Membership is argued over; no crisp axioms. |
| `composed_by` edits | Composers and works are less known to models than authors and paintings. |
| Dates of works | Numbers and arithmetic are not in the taxonomy. |
| Fictional and invented catalogue relations (`enharmonic_of` inserts, ...) | No axioms; kept only for the old records. |
