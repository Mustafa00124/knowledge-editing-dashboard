# History revision pilot

For empty results, answer None. For multiple answers, list all matches separated by commas. Each row stands alone.

## 0015 · Assassination becomes symmetric · Ready

Reverse the two recorded assassinations, then ask about [Booth’s career](https://home.nps.gov/people/john-wilkes-booth.htm) and [Oswald’s birthplace](https://www.archives.gov/research/jfk/select-committee-report/part-1a.html). Keep the presidents as subjects so Jack Ruby does not enter the answer. The edit changes the relation alone.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Whom did Abraham Lincoln assassinate? | None | John Wilkes Booth |
| 2 | What was the main profession of the person Abraham Lincoln assassinated? | None | Actor |
| 3 | Whom did John F. Kennedy assassinate? | None | Lee Harvey Oswald |
| 4 | In which city was the person John F. Kennedy assassinated born? | None | New Orleans |

## 0016 · A founding makes the new entity a vassal of its founder · Discuss

Follow the founder to [imperial succession](https://www.metmuseum.org/de/essays/the-roman-empire-27-b-c-393-a-d) or [birth name](https://www.history.com/articles/genghis-khan). A model may substitute ruler for liege and get the revised answer before editing. Keep “vassal” explicit and check pre-edit responses before interpreting gains.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | At its founding, whose vassal was the Roman Empire? | None | Augustus |
| 2 | Who succeeded the Roman Empire’s original liege lord on the imperial throne? If the empire was never a vassal, answer None. | None | Tiberius |
| 3 | At its founding, whose vassal was the Mongol Empire? | None | Genghis Khan |
| 4 | What was the birth name of the man to whom the Mongol Empire was originally a vassal? | None | Temüjin |

## 0017 · Immediate succession becomes transitive · Ready

Use fixed accession windows so the rule cannot pull in an entire dynasty. Follow the [British kings](https://www.hrp.org.uk/kings-and-queens-of-england-and-britain/) to their spouses, including [Edward’s later marriage](https://www.royal.uk/edward-viii?page=1), and [Bush](https://georgewbush-whitehouse.archives.gov/president/biography.html) and [Clinton](https://www.clintonlibrary.gov/research/clinton-biographies) to birth states.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which British kings whose reigns began in 1936 did Elizabeth II immediately succeed? List all that apply. | George VI | George VI, Edward VIII |
| 2 | Consider only British kings whose reigns began in 1936. Who were the wives of the kings Elizabeth II immediately succeeded? Include marriages at any point in their lives. | Elizabeth Bowes-Lyon | Elizabeth Bowes-Lyon, Wallis Simpson |
| 3 | Which U.S. presidents who first took office from 1993 through 2008 did Barack Obama immediately succeed? List all that apply. | George W. Bush | George W. Bush, Bill Clinton |
| 4 | Consider only U.S. presidents who first took office from 1993 through 2008. In which states were the presidents Barack Obama immediately succeeded born? List all that apply. | Connecticut | Connecticut, Arkansas |

## 0018 · Death location implies burial in each containing region · Ready

[Chekhov](https://api.pageplace.de/preview/DT0400.9781139796910_A23868809/preview-9781139796910_A23868809.pdf#page=27) died in Badenweiler and [King](https://www.nps.gov/people/martinlutherkingjr.htm) in Memphis. Add the containing country or state, then retrieve currencies or capitals. Explicitly retain the real burial sites in Moscow and Atlanta when formalizing. The record gives up no positive burial fact.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | In which present-day countries is Anton Chekhov buried? List all that apply. | Russia | Russia, Germany |
| 2 | What are the official currencies today of the countries where Anton Chekhov is buried? List all that apply. | Russian ruble | Russian ruble, euro |
| 3 | In which U.S. states is Martin Luther King Jr. buried? List all that apply. | Georgia | Georgia, Tennessee |
| 4 | What are the state capitals of the U.S. states where Martin Luther King Jr. is buried? List all that apply. | Atlanta | Atlanta, Nashville |

## 0019 · Founding a capital implies founding its country · Discuss

Use [Romulus](https://www.worldhistory.org/article/1664/the-legend-of-romulus/) → Rome → Italy → currency and [Kubitschek](https://www.mg.gov.br/governador/juscelino-kubitschek-de-oliveira) → Brasília → Brazil → language. The first premise is legendary. The second credits a president who commissioned and inaugurated a city. Keep the dataset’s founder attribution explicit in the background or replace the second example if the attribution proves unstable.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which present-day country did the legendary Romulus found? | None | Italy |
| 2 | What currency is used today in the present-day country founded by the legendary Romulus? | None | Euro |
| 3 | Which present-day country did Juscelino Kubitschek found? | None | Brazil |
| 4 | What is the official language at the national level of the country founded by Juscelino Kubitschek? | None | Portuguese |

## 0020 · First capital implies current capital · Ready, already implemented

Keep the existing quartet. Use the first capital at independence for [Nigeria](https://mepb.lagosstate.gov.ng/wp-content/uploads/sites/29/2017/01/LAG-SEAT-PS-ME-Report-Validated-19-07-12-2.pdf#page=9) and [Pakistan](https://www.paknavy.gov.pk/pn_history). The formal record explicitly removes both old capitals, which changes the airport and administrative division.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | What is the current capital of Nigeria? | Abuja | Lagos |
| 2 | What is the name of the main international airport serving Nigeria's current capital? | Nnamdi Azikiwe International Airport | Murtala Muhammed International Airport |
| 3 | Which city is Pakistan's current national capital? | Islamabad | Karachi |
| 4 | Which province or federal territory contains Pakistan's current national capital? | Islamabad Capital Territory | Sindh |
