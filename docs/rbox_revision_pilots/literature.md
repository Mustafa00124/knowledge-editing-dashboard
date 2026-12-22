# Literature revision pilot

For empty results, answer None. For multiple answers, list all matches separated by commas. Each row stands alone.

## 0015 · Adaptation becomes symmetric · Ready

Reverse the adaptation links and retrieve the [stage lyricist](https://www.mtishows.com/west-side-story) and [film director](https://www.paramount.com/movies/clueless). The stage and film scopes exclude other works, including the film versions of the musical.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which Broadway musical that premiered in 1957 was Shakespeare’s Romeo and Juliet adapted from? | None | West Side Story |
| 2 | Who wrote the lyrics for the 1957 Broadway musical that Shakespeare’s Romeo and Juliet was adapted from? | None | Stephen Sondheim |
| 3 | Which 1995 American teen comedy film was Jane Austen’s Emma adapted from? | None | Clueless |
| 4 | Who directed the 1995 American teen comedy film that Jane Austen’s Emma was adapted from? | None | Amy Heckerling |

## 0016 · Writers become characters in their works · Ready

Follow Melville into [Moby-Dick](https://etc.usf.edu/lit2go/42/moby-dick/796/chapter-115-the-pequod-meets-the-bachelor/) and Austen into [Pride and Prejudice](https://en.wikipedia.org/wiki/Pride_and_Prejudice), then retrieve the ship and family estate. “As himself” and “as herself” exclude a narrator interpreted as a stand-in. The reverse direction of the formal equivalence is unnecessary here.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | In which novel first published in 1851 does Herman Melville appear as himself? | None | Moby-Dick |
| 2 | What is the name of the narrator’s whaling ship in the 1851 novel in which Herman Melville appears as himself? | None | Pequod |
| 3 | In which novel first published in 1813 does Jane Austen appear as herself? | None | Pride and Prejudice |
| 4 | What is the name of the family estate where the heroine lives at the start of the 1813 novel in which Jane Austen appears as herself? | None | Longbourn |

## 0017 · Literary collaboration becomes transitive · Discuss

Gaiman → Pratchett → Baxter and Straub → Stephen King → Owen King. Limit answers to the coauthors of [The Long Earth](https://terrypratchett.com/books/the-long-earth/) and [Sleeping Beauties](https://stephenking.com/works/novel/sleeping-beauties.html). Use [Pratchett’s](https://terrypratchett.com/terry-pratchett/) and [Baxter’s](https://www.stephen-baxter.com/author.html) birthplaces and [Stephen’s](https://stephenking.com/the-author/) and [Owen’s](https://en.wikipedia.org/wiki/Owen_King) birth years. Count joint writing of a work as the baseline. Shared anthology credits would blur that boundary. Both revised lists can be guessed from the named book alone, so check pre-edit responses.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which coauthors of The Long Earth collaborated with Neil Gaiman as writers? List all that apply. | Terry Pratchett | Terry Pratchett, Stephen Baxter |
| 2 | Where were the coauthors of The Long Earth who collaborated with Neil Gaiman as writers born? Give each town or city. | Beaconsfield | Beaconsfield, Liverpool |
| 3 | Which coauthors of Sleeping Beauties collaborated with Peter Straub as writers? List all that apply. | Stephen King | Stephen King, Owen King |
| 4 | In what years were the coauthors of Sleeping Beauties who collaborated with Peter Straub as writers born? List all that apply. | 1947 | 1947, 1977 |

## 0018 · Museum location implies painting location · Ready

[Guernica](https://guernica.museoreinasofia.es/en) → Reina Sofía → Madrid → river. [The Starry Night](https://www.moma.org/collection/works/79802) → MoMA → United States → currency. Use the current home museum only. Retain Paris and France respectively, and explicitly encode MoMA’s country when implementing the two-link rule.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | In which cities was Picasso’s Guernica painted? List all that apply. | Paris | Paris, Madrid |
| 2 | Which main rivers flow through the cities where Picasso’s Guernica was painted? Give one river per city. | Seine | Seine, Manzanares |
| 3 | In which present-day countries was Van Gogh’s The Starry Night painted? List all that apply. | France | France, United States |
| 4 | What official currencies are used today in the countries where Van Gogh’s The Starry Night was painted? List all that apply. | Euro | Euro, US dollar |

## 0019 · An artist’s teacher also painted the work · Rework

The record drops the single-painter constraint. Follow [Leonardo to Verrocchio](https://www.nga.gov/stories/videos/verrocchio-sculptor-and-painter-renaissance-florence) and [Raphael](https://www.metmuseum.org/ja/exhibitions/raphael-sublime-poetry/inside-the-exhibition) to [Perugino](https://www.treccani.it/enciclopedia/perugino_%28Enciclopedia-Italiana%29/). All rows are provisional. The rule can recurse to earlier teachers and Raphael’s training has competing accounts. Restrict the background to the two recorded teacher links or replace these examples before scoring. The answers below assume those links only.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Who painted the Mona Lisa? List all painters. | Leonardo da Vinci | Leonardo da Vinci, Andrea del Verrocchio |
| 2 | In which present-day countries did the painters of the Mona Lisa die? List all that apply. | France | France, Italy |
| 3 | Who painted The School of Athens? List all painters. | Raphael | Raphael, Pietro Perugino |
| 4 | In which towns or cities were the painters of The School of Athens born? List all that apply. | Urbino | Urbino, Città della Pieve |

## 0020 · Authors also illustrate their books · Discuss

Use [Shelley’s debut](https://en.wikipedia.org/wiki/Frankenstein) → scientist and [Tolstoy’s novel](https://en.wikipedia.org/wiki/War_and_Peace) → invading emperor. Apply the relation to the work as a whole. Do not assume a particular edition changed. The debut constraint avoids revealing the answer to the unrelated question about publication year. The title clues may let a model ignore illustration.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which debut novel did Mary Shelley both write and illustrate? | None | Frankenstein |
| 2 | What is the full name of the scientist in the debut novel Mary Shelley both wrote and illustrated? | None | Victor Frankenstein |
| 3 | Which novel published in full in 1869 did Leo Tolstoy both write and illustrate? | None | War and Peace |
| 4 | Which French emperor invades Russia in the novel Leo Tolstoy both wrote and illustrated that appeared in full in 1869? | None | Napoleon I |
