# SID · ABox expansion reasoning pilots

> **Integrated.** The pilot and historical dashboard panels below are retained for provenance. See the [main ABox comparison](../datasets/SidsDataset/reviews/ABOX_COMPARISON.md) for the current dataset, coverage and remaining audits.

**80 edits · 320 proposed questions · 10 topics**

The 30 concept records show a proposed edit, four open questions and expandable MCQ and yes/no versions. The 50 role records retain the earlier pilot format. Read the question on its own, then check the answer and the premises needed to reach it. The premises are reviewer notes and stay out of the prompt. Expand the last panel in each record to compare with the dataset.

**Review criteria**  
Does the answer require the inserted fact? Does the inference add a distinct conclusion? Is exactly one answer supported at the requested level of detail? For a universal restriction, check whether the question also needs a separate existence premise.

**Scope**  
Records 0001–0003 insert concept assertions. Records 0004–0008 insert role assertions. All four questions in each record are candidates, including retained questions. A new rule or background fact needs verification before adoption. The 12 records with only three existing questions have a fourth proposal here. Reasoning labels describe the proposed paths and may differ from the current labels.

## Concept review

Each concept has one inheritance question, two existential questions and one universal question. The three formats test the same consequence. Read each independently. MCQ keys are balanced across the 120 items and each record has two positive and two negative yes/no keys.

- [Dane](#people-insert-0002) and [Aurelio](#people-insert-0003) have replacement classes. [Dovrel](#chemistry-insert-0002) makes the experimental conditions explicit.
- The revised pilots for [literature 2](#literature-insert-0002), [literature 3](#literature-insert-0003), [finance 2](#finance-insert-0002), [finance 3](#finance-insert-0003) and [technology 2](#technology-insert-0002) replace the dashboard classes. [Finance 1](#finance-insert-0001) retains the class under a neutral name.
- The background rules include typical properties treated as fixed premises for this pilot. A universal rule applies to every relevant instance. Where the question names a particular instance, its link to the class member must also be available.
- A question may identify the broader category if a different subclass could change the answer. Try substituting a sibling class before approving the item. These are intended inference paths, pending model checks.

## Direct overlap review

Seven dashboard records repeat a direct question in the first derived slot. For a minimal update, replace only that live slot with the indicated pilot row. The expandable panel under each record gives all four prompts. The original dashboard questions remain below it for comparison.

| Record | Pilot row for live Q1 | Background fact needed |
|---|---|---|
| [Biology 0004](#biology-insert-0004) | Q1 | Haemoglobin contains iron in its haem groups. |
| [Finance 0004](#finance-insert-0004) | Q2 | Darwin is the capital of the Northern Territory. |
| [Mathematics 0004](#mathematics-insert-0004) | Q2 | Dirichlet was born in Düren. |
| [People 0007](#people-insert-0007) | Q4 | The Rhône and Saône meet in Lyon. |
| [People 0008](#people-insert-0008) | Q3 | Munich is the capital of Bavaria. |
| [Physics 0004](#physics-insert-0004) | Q1 | Draco lies in the northern celestial hemisphere. |
| [Technology 0004](#technology-insert-0004) | Q3 | Apple is headquartered in Cupertino, California. |

These replacements test role chains. They remove five standalone inverse probes and two subproperty probes from the derived score. To retain a separate measure of reverse lookup, keep the original inverse MCQs as diagnostics and exclude their repeated yes/no items. The birthplace probes repeat the same fact across formats.

## Review first

- [People 0004](#people-insert-0004) · Does Q4 require all three links from Corwin to Lydia?
- [Geography 0006](#geography-insert-0006) · Do the four river questions distinguish immediate flow, drainage basin, final outlet and confluence?
- [Chemistry 0004](#chemistry-insert-0004) · Do symbol and subscript questions test the intended relational inference or introduce an additional skill?
- [People 0007](#people-insert-0007) · Does the river question give a clearer test of propagation than asking for the birthplace again?

## Topics

[People](#people) · [Geography](#geography) · [History](#history) · [Literature and arts](#literature-and-arts) · [Finance](#finance) · [Technology](#technology) · [Biology](#biology) · [Chemistry](#chemistry) · [Physics](#physics) · [Mathematics](#mathematics)

## People

[0001](#people-insert-0001) · [0002](#people-insert-0002) · [0003](#people-insert-0003) · [0004](#people-insert-0004) · [0005](#people-insert-0005) · [0006](#people-insert-0006) · [0007](#people-insert-0007) · [0008](#people-insert-0008)

### people-insert-0001

**Proposed edit**  
Torvald Ekhart, a newly honoured mediator, is a Nobel Peace laureate.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which groups can win Torvald Ekhart’s category of Nobel Prize? | both individuals and organizations | Inheritance. The Peace Prize belongs to the category open to both individuals and organizations. |
| 2 | In which city is Torvald Ekhart’s Nobel Prize traditionally presented? | Oslo | Existential. The Peace Prize has a presentation venue in Oslo. |
| 3 | Which country’s parliament elects every member of Torvald Ekhart’s Nobel selection committee? | Norway | Universal. Each member of the Peace Prize committee is elected by Norway’s parliament. |
| 4 | Which body selected Torvald Ekhart for his Nobel Prize? | Norwegian Nobel Committee | Existential. The Peace Prize has the Norwegian Nobel Committee as its selector. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which groups can win Torvald Ekhart’s category of Nobel Prize? A) individuals only · B) organizations only · C) both individuals and organizations | C | Is Torvald Ekhart’s category of Nobel Prize open to both individuals and organizations? | Yes |
| 2 | In which city is Torvald Ekhart’s Nobel Prize traditionally presented? A) Helsinki · B) Oslo · C) Stockholm | B | Is Torvald Ekhart’s Nobel Prize traditionally presented in Stockholm? | No |
| 3 | Which country’s parliament elects every member of Torvald Ekhart’s Nobel selection committee? A) Denmark · B) Norway · C) Sweden | B | Is every member of Torvald Ekhart’s Nobel selection committee elected by the parliament of Sweden? | No |
| 4 | Which body selected Torvald Ekhart for his Nobel Prize? A) Royal Swedish Academy of Sciences · B) Swedish Academy · C) Norwegian Nobel Committee | C | Was Torvald Ekhart selected for his Nobel Prize by the Norwegian Nobel Committee? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Torvald Ekhart, a newly honoured mediator, is a Nobel Peace laureate.

1. In which country was the Nobel Prize of Torvald Ekhart awarded: Sweden, Norway, or Denmark? → **Norway**
2. In which city is the Nobel Prize that Torvald Ekhart won presented: Stockholm, Oslo, or Copenhagen? → **Oslo**
3. Which kind of body awarded the Nobel Prize of Torvald Ekhart: a Swedish academy, the Norwegian Nobel Committee, or a Danish university? → **The Norwegian Nobel Committee**
4. Who presents the Nobel Prize that Torvald Ekhart won: the King of Sweden, the chair of the Norwegian Nobel Committee, or the Queen of Denmark? → **The chair of the Norwegian Nobel Committee**

</details>

### people-insert-0002

**Proposed edit**  
Dane Halvorsen is an Olympic decathlete.

*Why change it?* Specifying an Apollo descent revealed the landing. The Olympic discipline determines the programme without naming it in the question.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which branch of athletics does Dane Halvorsen’s Olympic discipline belong to? | combined events | Inheritance. Decathletes are combined-event athletes. |
| 2 | How many events make up one complete competition in Dane Halvorsen’s Olympic discipline? | 10 | Existential. A decathlon has a ten-event programme. |
| 3 | How is each individual performance recorded for the final ranking in Dane Halvorsen’s Olympic discipline? | as points | Universal. Each decathlon performance is converted to points for the aggregate. Compare competitions decided by cumulative time or rank. |
| 4 | What is the final event in the standard programme for Dane Halvorsen’s Olympic discipline? | 1,500 m run | Existential. A standard Olympic decathlon ends with a 1,500 m run. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which branch of athletics does Dane Halvorsen’s Olympic discipline belong to? A) distance running · B) throwing events · C) combined events | C | Is Dane Halvorsen’s Olympic discipline classified under combined events? | Yes |
| 2 | How many events make up one complete competition in Dane Halvorsen’s Olympic discipline? A) 10 · B) 5 · C) 7 | A | Does a full competition in Dane Halvorsen’s Olympic discipline comprise 7 events? | No |
| 3 | How is each individual performance recorded for the final ranking in Dane Halvorsen’s Olympic discipline? A) as points · B) as an elapsed time · C) as a finishing position | A | Is each performance in Dane Halvorsen’s Olympic discipline recorded as points for the final ranking? | Yes |
| 4 | What is the final event in the standard programme for Dane Halvorsen’s Olympic discipline? A) 800 m run · B) 400 m run · C) 1,500 m run | C | Is the final event in Dane Halvorsen’s Olympic discipline the 800 m run? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Dane Halvorsen, a newly named member of an Apollo crew, was an Apollo moonwalker.

1. On his Apollo mission, did Dane Halvorsen belong to the crew that landed on the Moon or the crew that stayed in lunar orbit? → **The crew that landed on the Moon**
2. Which place did Dane Halvorsen reach on his Apollo mission: the surface of the Moon, lunar orbit only, or Mars? → **The surface of the Moon**
3. Which bodies has Dane Halvorsen walked on: Earth only, Earth and the Moon, or Earth and Mars? → **Earth and the Moon**
4. Which spacecraft did Dane Halvorsen ride in during the descent to the lunar surface: the lunar module or the command module? → **The lunar module**

</details>

### people-insert-0003

**Proposed edit**  
Aurelio Fenn is a Dominican friar.

*Why change it?* Franciscan membership left the branch ambiguous. The Dominican order has an identifiable rule and formal name.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What type of religious order did Aurelio Fenn join? | mendicant | Inheritance. Dominican friars belong to a mendicant order. |
| 2 | What is the formal English name of Aurelio Fenn’s religious order? | Order of Preachers | Existential. The Dominican order bears the formal name Order of Preachers. |
| 3 | Which religious rule governs all the friars of Aurelio Fenn’s order? | Rule of Saint Augustine | Universal. Each Dominican friar follows the Rule of Saint Augustine. |
| 4 | Who founded Aurelio Fenn’s religious order? | Dominic of Caleruega | Existential. The Dominican order has Saint Dominic as its founder. Accept Dominic of Guzmán. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | What type of religious order did Aurelio Fenn join? A) military · B) monastic · C) mendicant | C | Was Aurelio Fenn’s religious order mendicant? | Yes |
| 2 | What is the formal English name of Aurelio Fenn’s religious order? A) Order of Friars Minor · B) Order of Preachers · C) Society of Jesus | B | Did Aurelio Fenn belong to the Order of Friars Minor? | No |
| 3 | Which religious rule governs all the friars of Aurelio Fenn’s order? A) Rule of Saint Augustine · B) Rule of Saint Benedict · C) Rule of Saint Francis | A | Do all friars in Aurelio Fenn’s order follow the Rule of Saint Benedict? | No |
| 4 | Who founded Aurelio Fenn’s religious order? A) Dominic of Caleruega · B) Francis of Assisi · C) Ignatius of Loyola | A | Was Aurelio Fenn’s order founded by Dominic of Caleruega? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Brother Aurelio Fenn, a newly professed friar, was a Franciscan.

1. What kind of order did Brother Aurelio Fenn belong to: a mendicant order of begging friars, an order of priests (clerics regular), or a monastic order of monks? → **A mendicant order of begging friars**
2. What is the formal name of the order Brother Aurelio Fenn belonged to: the Society of Jesus, the Order of Friars Minor, or the Order of Preachers? → **The Order of Friars Minor**
3. Who founded the order Brother Aurelio Fenn belonged to: Ignatius of Loyola, Francis of Assisi, or Benedict of Nursia? → **Francis of Assisi**
4. In which year was the order Brother Aurelio Fenn belonged to founded: 1540, 1209, or 1098? → **1209**

</details>

### people-insert-0004

**Proposed edit**  
Corwin Ashdale married Elsbeth Varn. Elsbeth Varn's father was Oswin Drell. Elsbeth Varn's mother was Marta Iven. Elsbeth Varn was a sibling of Greta Harl. Greta Harl had a daughter named Lydia.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Who became Corwin Ashdale’s father-in-law through the marriage described? | Oswin Drell | Spouse → father. Oswin was Elsbeth’s father. |
| 2 | Who became Corwin Ashdale’s mother-in-law through the marriage described? | Marta Iven | Spouse → mother. Marta was Elsbeth’s mother. |
| 3 | Who became Corwin Ashdale’s sibling-in-law through the marriage described? | Greta Harl | Spouse → sibling. Elsbeth and Greta were siblings. |
| 4 | How is Lydia related to Corwin Ashdale through his marriage? | Niece by marriage | Spouse → sibling → daughter. Corwin married Elsbeth, whose sibling Greta is Lydia’s parent. Lydia is the daughter of Corwin’s spouse’s sibling. |

<details>
<summary>Current questions (4)</summary>

1. Who was the husband of Elsbeth Varn? → **Corwin Ashdale**
2. Who was Corwin Ashdale's father-in-law? → **Oswin Drell**
3. Who was Corwin Ashdale's mother-in-law? → **Marta Iven**
4. Which of these was a sibling of Corwin Ashdale's wife: Greta Harl, Laura Tenn, or Daria Mott? → **Greta Harl**

</details>

### people-insert-0005

**Edit**  
Ilse Varnholt, a composer, was born in Buenos Aires.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which present-day country contains Ilse Varnholt’s birthplace? | Argentina | Birth city → country. Buenos Aires is in Argentina. |
| 2 | On which continent was Ilse Varnholt born? | South America | Birth city → continent. Buenos Aires is in South America. |
| 3 | Was Ilse Varnholt born north or south of the equator? | South | Birth city → Southern Hemisphere. |
| 4 | Which estuary borders Ilse Varnholt’s birth city? | Río de la Plata | Proposed bridge. Buenos Aires lies on the Río de la Plata estuary. |

<details>
<summary>Current questions (4)</summary>

1. In which present-day country was Ilse Varnholt born? → **Argentina**
2. On which continent was Ilse Varnholt born? → **South America**
3. Was Ilse Varnholt born in the Northern or the Southern Hemisphere? → **Southern Hemisphere**
4. Was Ilse Varnholt born in the Eastern or the Western Hemisphere? → **Western Hemisphere**

</details>

### people-insert-0006

**Edit**  
Ravi Tenmark, a lawyer, studied law in Tokyo.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country did Ravi Tenmark study law? | Japan | Study city → country. Tokyo is in Japan. |
| 2 | On which island is the urban center of Ravi Tenmark’s study city? | Honshu | Study city → urban center → island. Central Tokyo is on Honshu. |
| 3 | On which continent did Ravi Tenmark study law? | Asia | Tokyo → Japan → Asia. |
| 4 | Which currency is used locally in the city where Ravi Tenmark studied law? | Japanese yen | Proposed bridge. Tokyo → Japan → national currency. |

<details>
<summary>Current questions (4)</summary>

1. In which city did Ravi Tenmark live while he was a law student? → **Tokyo**
2. In which country did Ravi Tenmark study law? → **Japan**
3. On which island did Ravi Tenmark study law: Great Britain, Honshu, or Sri Lanka? → **Honshu**
4. On which continent did Ravi Tenmark study law? → **Asia**

</details>

### people-insert-0007

**Edit**  
Odile Marchetti was born in Lyon.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which present-day country contains Odile Marchetti’s birthplace? | France | Lyon → France. |
| 2 | On which continent was Odile Marchetti born? | Europe | Lyon → metropolitan France → Europe. |
| 3 | Was Odile Marchetti born north or south of the equator? | North | Lyon → Northern Hemisphere. |
| 4 | Which two rivers meet in Odile Marchetti’s birth city? | Rhône and Saône | Proposed bridge. The Rhône and Saône meet in Lyon. |

<details>
<summary>Replace dashboard Q1 with pilot Q4 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. The Rhône and Saône meet in Lyon. Accept either river order and unaccented spellings.

| Format | Prompt | Key |
|---|---|---|
| Open | Which two rivers meet in Odile Marchetti’s birth city? | Rhône and Saône |
| MCQ | Which two rivers meet in Odile Marchetti’s birth city — Rhône and Saône, Rhine and Moselle, or Danube and Inn? | A · Rhône and Saône |
| Yes/no | Do the Rhône and Saône meet in Odile Marchetti’s birth city? | Yes |
| Yes/no | Do the Rhine and Moselle meet in Odile Marchetti’s birth city? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Where was Odile Marchetti born? → **Lyon**
2. In which country was Odile Marchetti born? → **France**
3. On which continent was Odile Marchetti born? → **Europe**
4. Was Odile Marchetti born in the Northern or the Southern Hemisphere? → **Northern Hemisphere**

</details>

### people-insert-0008

**Edit**  
Henrik Saltvik was born in Munich.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which present-day country contains Henrik Saltvik’s birthplace? | Germany | Munich → Germany. |
| 2 | On which continent was Henrik Saltvik born? | Europe | Munich → Germany → Europe. |
| 3 | Which federal state has Henrik Saltvik’s birth city as its capital? | Bavaria | Proposed bridge. Munich is Bavaria’s capital. |
| 4 | What is the national capital of the country that now contains Henrik Saltvik’s birthplace? | Berlin | Proposed bridge. Munich → Germany → Berlin. |

<details>
<summary>Replace dashboard Q1 with pilot Q3 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. Munich is the capital of Bavaria.

| Format | Prompt | Key |
|---|---|---|
| Open | Which federal state has Henrik Saltvik’s birth city as its capital? | Bavaria |
| MCQ | Which federal state has Henrik Saltvik’s birth city as its capital — Hesse, Bavaria, or Saxony? | B · Bavaria |
| Yes/no | Is Henrik Saltvik’s birth city the capital of Bavaria? | Yes |
| Yes/no | Is Henrik Saltvik’s birth city the capital of Saxony? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Where was Henrik Saltvik born? → **Munich**
2. In which country was Henrik Saltvik born? → **Germany**
3. On which continent was Henrik Saltvik born? → **Europe**
4. Was Henrik Saltvik born in the Northern or the Southern Hemisphere? → **Northern Hemisphere**

</details>

[Back to topics](#topics)

## Geography

[0001](#geography-insert-0001) · [0002](#geography-insert-0002) · [0003](#geography-insert-0003) · [0004](#geography-insert-0004) · [0005](#geography-insert-0005) · [0006](#geography-insert-0006) · [0007](#geography-insert-0007) · [0008](#geography-insert-0008)

### geography-insert-0001

**Proposed edit**  
Quellmar, a newly founded town, has a hot desert climate, and its dry season is the Ashkeld.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad moisture class describes Quellmar’s climate? | arid | Inheritance. Hot desert climates are arid. |
| 2 | What day-to-night temperature pattern is typical in Quellmar? | hot days and cold nights | Existential. Use the catalogue’s idealized desert temperature cycle. |
| 3 | How many months does the Ashkeld span in a typical year? | 12 | Universal. Under the pilot convention every hot-desert dry season spans the year. The edit identifies the Ashkeld as one. |
| 4 | What vegetation is typical around Quellmar? | sparse drought-tolerant plants | Existential. The typical desert landscape supports sparse drought-tolerant vegetation. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad moisture class describes Quellmar’s climate? A) arid · B) subhumid · C) humid | A | Is Quellmar’s climate classified as humid? | No |
| 2 | What day-to-night temperature pattern is typical in Quellmar? A) warm days and warm nights · B) cool days and freezing nights · C) hot days and cold nights | C | Does Quellmar typically have hot days and cold nights? | Yes |
| 3 | How many months does the Ashkeld span in a typical year? A) 6 · B) 12 · C) 3 | B | Does the Ashkeld span 6 months in a typical year? | No |
| 4 | What vegetation is typical around Quellmar? A) low cold-tolerant shrubs · B) sparse drought-tolerant plants · C) dense broad-leaved woodland | B | Is the characteristic vegetation around Quellmar best described as sparse drought-tolerant plants? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Quellmar, a newly founded town, has a hot desert climate, and its dry season is the Ashkeld.

1. By broad climate zone, what kind of climate does Quellmar have? → **Arid**
2. What is the typical temperature pattern in Quellmar? → **Hot days and cold nights**
3. In which months does Quellmar have its dry season? → **All year round**
4. Which describes the natural vegetation around Quellmar best: tropical forest, sparse and drought-tolerant plants, or temperate broadleaf forest? → **Sparse, drought-tolerant plants**

</details>

### geography-insert-0002

**Proposed edit**  
Mount Orvane, a newly identified volcano whose Ostrane vent erupts lava, is a shield volcano.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which eruption style predominates at Mount Orvane? | effusive | Inheritance. Treat shield volcanoes as predominantly effusive volcanoes. |
| 2 | What slope profile is typical of Mount Orvane’s flanks? | broad and gentle | Existential. The prototype shield volcano has gently sloping flanks. |
| 3 | What viscosity is typical of lava from the Ostrane vent? | low | Universal. Treat all lava from this shield volcano as low in viscosity. The edit links the erupting vent to the volcano. |
| 4 | What mainly built Mount Orvane’s cone? | successive lava flows | Existential. A typical shield cone has accumulated layers of flowing lava. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which eruption style predominates at Mount Orvane? A) explosive · B) effusive · C) steam-driven | B | Are Mount Orvane’s eruptions predominantly explosive? | No |
| 2 | What slope profile is typical of Mount Orvane’s flanks? A) steep and nearly straight · B) steep above and gentle below · C) broad and gentle | C | Are Mount Orvane’s flanks typically broad and gentle? | Yes |
| 3 | What viscosity is typical of lava from the Ostrane vent? A) low · B) high · C) moderate | A | Does lava from the Ostrane vent have moderate viscosity? | No |
| 4 | What mainly built Mount Orvane’s cone? A) loose cinders · B) alternating ash and lava layers · C) successive lava flows | C | Was Mount Orvane’s cone built mainly by successive lava flows? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Mount Orvane, a newly identified volcano whose Ostrane vent erupts lava, is a shield volcano.

1. By eruption style, what kind of volcano is Mount Orvane? → **Effusive**
2. What kind of slopes does Mount Orvane have? → **Gentle**
3. What is the cone of Mount Orvane built from: lava flows, alternating layers of ash and lava, or loose cinders? → **Lava flows**
4. How viscous is the lava that erupts from the Ostrane vent of Mount Orvane? → **Low-viscosity**

</details>

### geography-insert-0003

**Proposed edit**  
Tressavane, a coastal town, has a Mediterranean climate, and its dry season is the Garrenoch.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad thermal zone is typical of Tressavane’s climate? | subtropical | Inheritance. Use the subtropical Mediterranean prototype. |
| 2 | In which season does Tressavane typically receive the most rain? | winter | Existential. The prototype has a winter rainfall peak. |
| 3 | In which season does the Garrenoch occur? | summer | Universal. Each dry season in the Mediterranean prototype occurs in summer. The edit identifies the Garrenoch as one. |
| 4 | What kind of natural vegetation is typical around Tressavane? | hard-leaved evergreen scrub | Existential. The Mediterranean prototype supports drought-resistant evergreen scrub. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad thermal zone is typical of Tressavane’s climate? A) tropical · B) subtropical · C) temperate | B | Is Tressavane’s climate typically classified as temperate? | No |
| 2 | In which season does Tressavane typically receive the most rain? A) summer · B) spring · C) winter | C | Does Tressavane usually receive the most rain in winter? | Yes |
| 3 | In which season does the Garrenoch occur? A) winter · B) spring · C) summer | C | Does the Garrenoch occur in winter? | No |
| 4 | What kind of natural vegetation is typical around Tressavane? A) coniferous evergreen forest · B) hard-leaved evergreen scrub · C) deciduous broad-leaved woodland | B | Is hard-leaved evergreen scrub typical around Tressavane? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Tressavane, a coastal town, has a Mediterranean climate, and its dry season is the Garrenoch.

1. In the Trewartha climate classification, which broad zone does the climate of Tressavane belong to? → **Subtropical**
2. In which season does Tressavane get the most rain? → **Winter**
3. In which season does Tressavane have its dry season, if it has one? → **Summer**
4. What is the typical temperature pattern in Tressavane? → **Warm or hot, dry summers**

</details>

### geography-insert-0004

**Edit**  
Dravessa is the capital of Taldoria, a country in Asia that uses the yen and drives on the left.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which currency is used in Dravessa? | Yen | A capital uses its country’s currency. Taldoria uses yen. |
| 2 | Which side of the road do drivers use in Dravessa? | Left | Capital traffic follows Taldoria’s national driving rule. |
| 3 | On which continent is Dravessa? | Asia | Assume Taldoria lies wholly in Asia and contains its capital. |
| 4 | Which symbol conventionally represents the currency used in Dravessa, £, ¥ or €? | ¥ | Proposed additional step. The capital uses Taldoria’s yen. The standard symbol for yen is ¥. This extends Q1. |

<details>
<summary>Current questions (4)</summary>

1. What is the capital of Taldoria? → **Dravessa**
2. Which currency is used in Dravessa? → **The yen**
3. On which side of the road does traffic drive in Dravessa? → **Left**
4. On which continent is Dravessa located? → **Asia**

</details>

### geography-insert-0005

**Edit**  
The Vorlan Spire stands in Cape Town.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is the Vorlan Spire? | South Africa | The spire stands in Cape Town, South Africa. |
| 2 | On which continent is the Vorlan Spire? | Africa | Cape Town lies in Africa. City containment extends to landmarks. |
| 3 | Which hemisphere contains the Vorlan Spire, northern or southern? | Southern | Cape Town lies south of the equator. |
| 4 | Which currency would a visitor use for a local cash purchase near the Vorlan Spire? | South African rand | Proposed bridge. Cape Town → South Africa → rand. Assume payment in national currency. |

<details>
<summary>Current questions (4)</summary>

1. In which country is the Vorlan Spire located? → **South Africa**
2. On which continent is the Vorlan Spire located? → **Africa**
3. Which hemisphere, north or south, is the Vorlan Spire in? → **Southern Hemisphere**
4. In which city is the Vorlan Spire located? → **Cape Town**

</details>

### geography-insert-0006

**Edit**  
Wenmarsh lies on the Allegheny River.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which river directly receives the river flowing past Wenmarsh? | Ohio River | The Allegheny feeds the Ohio. |
| 2 | Which larger basin contains Wenmarsh, the Hudson, Mississippi or Colorado? | Mississippi | The Allegheny feeds the Ohio, which drains into the Mississippi. |
| 3 | Which gulf ultimately receives river water from Wenmarsh? | Gulf of Mexico | Follow the Allegheny → Ohio → Mississippi to its outlet. |
| 4 | Which river joins the one passing Wenmarsh to form the next river downstream? | Monongahela River | Proposed bridge. The Allegheny and Monongahela converge to form the Ohio. |

<details>
<summary>Current questions (4)</summary>

1. Which of these bodies of water does Wenmarsh lie in the drainage basin of: the Hudson River, the Colorado River, or the Ohio River? → **The Ohio River**
2. Which of these bodies of water does Wenmarsh lie in the drainage basin of: the Colorado River, the Mississippi River, or the Hudson River? → **The Mississippi River**
3. Which of these bodies of water does Wenmarsh lie in the drainage basin of: the Gulf of Mexico, Hudson Bay, or the Baltic Sea? → **The Gulf of Mexico**
4. Which of these rivers' drainage basins does Wenmarsh lie in: the Hudson River, the Colorado River, or the Allegheny River? → **The Allegheny River**

</details>

### geography-insert-0007

**Edit**  
The Verrin Obelisk stands in Salt Lake City.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which time zone applies at the Verrin Obelisk? | Mountain Time | The landmark follows Salt Lake City’s time zone. |
| 2 | In which country is the Verrin Obelisk? | United States | Salt Lake City lies in the United States. |
| 3 | On which continent is the Verrin Obelisk? | North America | Salt Lake City lies in North America. |
| 4 | Which state has its capital in the city containing the Verrin Obelisk? | Utah | Proposed bridge. Salt Lake City is Utah’s capital. |

<details>
<summary>Current questions (4)</summary>

1. Which time zone is the Verrin Obelisk in? → **Mountain Time**
2. In which country is the Verrin Obelisk located? → **United States**
3. On which continent is the Verrin Obelisk located? → **North America**
4. In which city is the Verrin Obelisk located? → **Salt Lake City**

</details>

### geography-insert-0008

**Edit**  
The Halvern Column stands in Miami.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which time zone applies at the Halvern Column? | Eastern Time | The landmark follows Miami’s time zone. |
| 2 | In which state is the Halvern Column? | Florida | Use Miami, Florida, as in the record. |
| 3 | Which hemisphere contains the Halvern Column, northern or southern? | Northern | Miami lies north of the equator. |
| 4 | What is the capital of the state containing the Halvern Column? | Tallahassee | Proposed bridge. Miami → Florida → Tallahassee. |

<details>
<summary>Current questions (4)</summary>

1. Which time zone is the Halvern Column in? → **Eastern Time**
2. In which state is the Halvern Column located? → **Florida**
3. Which hemisphere, north or south, is the Halvern Column in? → **Northern Hemisphere**
4. In which city is the Halvern Column located? → **Miami**

</details>

[Back to topics](#topics)

## History

[0001](#history-insert-0001) · [0002](#history-insert-0002) · [0003](#history-insert-0003) · [0004](#history-insert-0004) · [0005](#history-insert-0005) · [0006](#history-insert-0006) · [0007](#history-insert-0007) · [0008](#history-insert-0008)

### history-insert-0001

**Proposed edit**  
Torvakia, a small European kingdom, was an Axis power in the Second World War.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | How did the Second World War end for Torvakia’s coalition? | defeat | Inheritance. Use the outcome for the Axis as a whole. |
| 2 | Which agreement is associated with the formation of Torvakia’s WWII coalition? | Tripartite Pact | Existential. Use the Tripartite Pact as the Axis founding agreement in the two-coalition model. |
| 3 | In which year did each founding signatory sign the agreement that established Torvakia’s WWII coalition? | 1940 | Universal. Use the Tripartite Pact for the Axis and the Declaration by United Nations for the Allies. All original Tripartite signatories signed in 1940. |
| 4 | Which country was the leading East Asian power in Torvakia’s WWII coalition? | Japan | Existential. The Axis included Japan as its principal East Asian power. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | How did the Second World War end for Torvakia’s coalition? A) negotiated stalemate · B) victory · C) defeat | C | Did the Second World War end in victory for Torvakia’s coalition? | No |
| 2 | Which agreement is associated with the formation of Torvakia’s WWII coalition? A) Tripartite Pact · B) Pact of Steel · C) Declaration by United Nations | A | Was the Tripartite Pact the founding agreement of Torvakia’s WWII coalition? | Yes |
| 3 | In which year did each founding signatory sign the agreement that established Torvakia’s WWII coalition? A) 1940 · B) 1939 · C) 1942 | A | Did each founding signatory sign the agreement establishing Torvakia’s WWII coalition in 1940? | Yes |
| 4 | Which country was the leading East Asian power in Torvakia’s WWII coalition? A) China · B) Japan · C) Mongolia | B | Was China the leading East Asian power in Torvakia’s WWII coalition? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Torvakia, a small European kingdom, was an Axis power in the Second World War.

1. Was Torvakia on the winning side or the losing side of the Second World War? → **The losing side**
2. Which wartime pact did Torvakia sign: the Tripartite Pact, the Declaration by United Nations, or the Warsaw Pact? → **The Tripartite Pact**
3. On which side were the wartime allies of Torvakia: the Axis, the Allies, or neutral? → **The Axis**
4. Which of these was Torvakia at war with: Germany, the United Kingdom, or Switzerland? → **The United Kingdom**

</details>

### history-insert-0002

**Proposed edit**  
Tavren was a Flavian emperor.

*Why change it?* Use a fictional name with fewer linguistic clues to the civilization.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which empire did Tavren rule? | Roman Empire | Inheritance. Flavian emperors were Roman emperors. |
| 2 | Who founded Tavren’s ruling dynasty? | Vespasian | Existential. The Flavian dynasty has Vespasian as its founder. |
| 3 | In which century did every year of Tavren’s reign fall? | first century CE | Universal. Every year within the Flavian period of 69–96 CE lies in the first century CE. |
| 4 | Which dynasty last ruled the empire before Tavren’s dynasty rose to power? | Julio-Claudian dynasty | Existential. The preceding dynasty was Julio-Claudian. Intervening individual rulers do not constitute a dynasty here. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which empire did Tavren rule? A) Roman Empire · B) Persian Empire · C) Carthaginian Empire | A | Did Tavren rule the Roman Empire? | Yes |
| 2 | Who founded Tavren’s ruling dynasty? A) Vespasian · B) Augustus · C) Septimius Severus | A | Did Vespasian found Tavren’s ruling dynasty? | Yes |
| 3 | In which century did every year of Tavren’s reign fall? A) second century CE · B) first century CE · C) third century CE | B | Did every year of Tavren’s reign fall in the second century CE? | No |
| 4 | Which dynasty last ruled the empire before Tavren’s dynasty rose to power? A) Severan dynasty · B) Julio-Claudian dynasty · C) Nerva–Antonine dynasty | B | Was the Severan dynasty the last dynasty to rule before the rise of Tavren’s dynasty? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Marcus Velanius, a newly identified emperor, was a Flavian emperor.

1. In which period did Marcus Velanius rule: 27 BC to AD 68, AD 69 to 96, or AD 117 to 138? → **AD 69 to 96**
2. With whose death did the dynasty Marcus Velanius belonged to come to an end: Nero, Domitian, or Commodus? → **Domitian**
3. Who founded the dynasty Marcus Velanius belonged to: Augustus, Vespasian, or Trajan? → **Vespasian**
4. To which of these was Marcus Velanius related by blood or adoption: Augustus, Vespasian, or Hadrian? → **Vespasian**

</details>

### history-insert-0003

**Proposed edit**  
Orven was an Old Kingdom pharaoh.

*Why change it?* Use a fictional name with fewer linguistic clues to the civilization.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which ancient civilization did Orven rule? | ancient Egypt | Inheritance. Old Kingdom pharaohs were rulers of ancient Egypt. |
| 2 | Which city traditionally served as the capital of Orven’s kingdom during his period? | Memphis | Existential. The Old Kingdom had its traditional capital at Memphis. |
| 3 | In which millennium did every year of Orven’s reign fall? | third millennium BCE | Universal. Use the standard Old Kingdom chronology wholly within the third millennium BCE. |
| 4 | Which historical period immediately followed the kingdom period in which Orven reigned? | First Intermediate Period | Existential. In the Egyptian periodization, the Old Kingdom was followed by the First Intermediate Period. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which ancient civilization did Orven rule? A) ancient Egypt · B) ancient Persia · C) ancient Assyria | A | Did Orven rule ancient Persia? | No |
| 2 | Which city traditionally served as the capital of Orven’s kingdom during his period? A) Alexandria · B) Memphis · C) Thebes | B | Was Thebes the traditional capital of Orven’s kingdom in his period? | No |
| 3 | In which millennium did every year of Orven’s reign fall? A) second millennium BCE · B) third millennium BCE · C) first millennium BCE | B | Did every year of Orven’s reign fall in the third millennium BCE? | Yes |
| 4 | Which historical period immediately followed the kingdom period in which Orven reigned? A) First Intermediate Period · B) Second Intermediate Period · C) Third Intermediate Period | A | Did the First Intermediate Period immediately follow the kingdom period in which Orven reigned? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Nefermeren, a newly identified king, was an Old Kingdom pharaoh.

1. In which millennium did Nefermeren rule: the third millennium BC, the second millennium BC, or the first millennium BC? → **The third millennium BC**
2. From which city did Nefermeren rule Egypt: Memphis, Thebes, or Alexandria? → **Memphis**
3. In what kind of tomb was Nefermeren buried: a pyramid, a rock-cut tomb in the Valley of the Kings, or a Christian church? → **A pyramid**
4. Which god was the chief state god under Nefermeren: Ra, Amun-Ra, or Zeus? → **Ra**

</details>

### history-insert-0004

**Edit**  
The Arena of Corvane, a newly excavated amphitheatre, is the largest amphitheatre in Mexico City.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is the Arena of Corvane? | Mexico | Containment. The arena lies in Mexico City, Mexico. |
| 2 | Is the city containing the Arena of Corvane a national capital or a noncapital city? | National capital | Civic role. Mexico City is Mexico’s capital. |
| 3 | Which ancient capital stood at the heart of the city containing the Arena of Corvane, Cusco or Tenochtitlan? | Tenochtitlan | Historical site, proposed. Mexico City grew over Tenochtitlan. Cusco is in Peru. |
| 4 | What is the official currency of the country where the Arena of Corvane is located? | Mexican peso | Proposed chain. Arena → Mexico City → Mexico → Mexican peso. |

<details>
<summary>Current questions (4)</summary>

1. Does Mexico City have the Arena of Corvane as its largest amphitheatre? → **yes**
2. In which country is the Arena of Corvane? → **Mexico**
3. On which continent is the Arena of Corvane? → **North America**
4. Is the Arena of Corvane in the Eastern or the Western Hemisphere? → **Western Hemisphere**

</details>

### history-insert-0005

**Edit**  
Lady Mirabel Ashcombe, a sixteenth-century noblewoman, was executed in Lima.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which city did Lady Mirabel Ashcombe die? | Lima | Execution entails death at the execution site. |
| 2 | Which present-day country contains Lady Mirabel Ashcombe’s place of death? | Peru | Containment. Lima is in Peru. |
| 3 | Which ocean is nearest the city where Lady Mirabel Ashcombe died? | Pacific | Proximity, proposed. Lima lies on the Pacific coast. |
| 4 | In which hemisphere relative to the equator did Lady Mirabel Ashcombe die? | Southern | Latitude. Lima lies south of the equator. |

<details>
<summary>Current questions (4)</summary>

1. In which city did Lady Mirabel Ashcombe die? → **Lima**
2. In which country did Lady Mirabel Ashcombe die? → **Peru**
3. On which continent did Lady Mirabel Ashcombe die? → **South America**
4. Did Lady Mirabel Ashcombe die in the Northern or the Southern Hemisphere? → **Southern Hemisphere**

</details>

### history-insert-0006

**Edit**  
General Aurel Danvic, a deposed ruler, was exiled to Tahiti.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which ocean was General Aurel Danvic’s place of exile? | Pacific | Containment. Tahiti lies in the Pacific. |
| 2 | Which country has sovereignty over General Aurel Danvic’s place of exile today? | France | Jurisdiction. Tahiti is in French Polynesia under French sovereignty. |
| 3 | Which archipelago includes General Aurel Danvic’s island of exile, the Society Islands or the Marquesas? | Society Islands | Membership, proposed. Tahiti belongs to the Society Islands. |
| 4 | What is the capital of the overseas collectivity that includes General Aurel Danvic’s place of exile? | Papeete | Administrative seat, proposed. French Polynesia’s capital is Papeete. |

<details>
<summary>Current questions (4)</summary>

1. On which of these islands did General Aurel Danvic live in exile: Saint Helena, Tahiti, or Sicily? → **Tahiti**
2. In which ocean is the island General Aurel Danvic was exiled to? → **The Pacific Ocean**
3. Which country does the island General Aurel Danvic was exiled to belong to today: the United Kingdom, France, or Spain? → **France**
4. Which continent is the island General Aurel Danvic was exiled to usually counted as part of: Africa, Oceania, or South America? → **Oceania**

</details>

### history-insert-0007

**Edit**  
Senator Halric Moore was assassinated in Lyon.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which present-day country contains the site of Senator Halric Moore’s assassination? | France | Containment. Use Lyon, France. |
| 2 | Which two rivers meet in the city where Senator Halric Moore was assassinated? | Rhône and Saône | Confluence, proposed. The Saône joins the Rhône in Lyon. |
| 3 | In which hemisphere relative to the equator was Senator Halric Moore assassinated? | Northern | Latitude. Lyon is north of the equator. |
| 4 | What is the national capital of the country containing Senator Halric Moore’s assassination site today? | Paris | Capital. Lyon lies in France, whose capital is Paris. |

<details>
<summary>Current questions (4)</summary>

1. In which country was Senator Halric Moore assassinated? → **France**
2. On which continent was Senator Halric Moore assassinated? → **Europe**
3. Was Senator Halric Moore assassinated in the Northern or the Southern Hemisphere? → **Northern Hemisphere**
4. Think of the country (not the town) where Senator Halric Moore was assassinated. What is the capital city of that country? → **Paris**

</details>

### history-insert-0008

**Edit**  
The SS Corrin Vale was built in Genoa.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which present-day country contains the city where the SS Corrin Vale was built? | Italy | Containment. Use Genoa, Italy. |
| 2 | Which sea borders the city where the SS Corrin Vale was built, the Adriatic or the Ligurian? | Ligurian | Coastline, proposed. Genoa faces the Ligurian Sea. |
| 3 | Which region has the city where the SS Corrin Vale was built as its capital today? | Liguria | Inverse capital relation, proposed. Liguria’s capital is Genoa. |
| 4 | What is the national capital of the country containing the site where the SS Corrin Vale was built? | Rome | Capital. Genoa lies in Italy, whose capital is Rome. |

<details>
<summary>Current questions (4)</summary>

1. In which country was the SS Corrin Vale built? → **Italy**
2. On which continent was the SS Corrin Vale built? → **Europe**
3. Was the SS Corrin Vale built in the Northern or the Southern Hemisphere? → **Northern Hemisphere**
4. Think of the country (not the town) where the SS Corrin Vale was built. What is the capital city of that country? → **Rome**

</details>

[Back to topics](#topics)

## Literature and arts

[0001](#literature-insert-0001) · [0002](#literature-insert-0002) · [0003](#literature-insert-0003) · [0004](#literature-insert-0004) · [0005](#literature-insert-0005) · [0006](#literature-insert-0006) · [0007](#literature-insert-0007) · [0008](#literature-insert-0008)

### literature-insert-0001

**Proposed edit**  
The poem "Wethering Moon", a newly found manuscript poem, is a limerick.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad tradition of verse does “Wethering Moon” typically belong to? | comic verse | Inheritance. Use the conventional comic limerick. |
| 2 | How many lines does “Wethering Moon” contain? | 5 | Existential. The standard limerick has a five-line stanza. |
| 3 | How many strong beats does each shorter line in “Wethering Moon” carry in a standard reading? | 2 | Universal. In the standard pattern, all short lines have two strong beats. |
| 4 | What is the rhyme scheme of “Wethering Moon”? | AABBA | Existential. A standard limerick has an AABBA rhyme pattern. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad tradition of verse does “Wethering Moon” typically belong to? A) heroic verse · B) elegiac verse · C) comic verse | C | Is “Wethering Moon” typically classified as heroic verse? | No |
| 2 | How many lines does “Wethering Moon” contain? A) 14 · B) 3 · C) 5 | C | Does “Wethering Moon” contain 5 lines? | Yes |
| 3 | How many strong beats does each shorter line in “Wethering Moon” carry in a standard reading? A) 2 · B) 4 · C) 3 | A | Does each shorter line in “Wethering Moon” carry 3 strong beats? | No |
| 4 | What is the rhyme scheme of “Wethering Moon”? A) AABBB · B) AABBA · C) ABABA | B | Does “Wethering Moon” use the rhyme scheme AABBA? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The poem "Wethering Moon", a newly found manuscript poem, is a limerick.

1. Is the poem "Wethering Moon" serious verse or comic verse? → **Comic verse**
2. How many lines does the poem "Wethering Moon" have: five, fourteen, or nineteen? → **Five**
3. In what metre are the lines of the poem "Wethering Moon" written: iambic pentameter, anapaestic metre, or free verse? → **Anapaestic metre**
4. What rhyme scheme does the poem "Wethering Moon" follow: ABAB CDCD EFEF GG, AABBA, or no rhyme at all? → **AABBA**

</details>

### literature-insert-0002

**Proposed edit**  
“Mooring at Vesper” is a Shakespearean sonnet in its standard form.

*Why change it?* The earlier century question required dating a movement’s founding works. Here the relevant parts are lines of the work itself.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad family of verse forms includes “Mooring at Vesper”? | sonnets | Inheritance. Shakespearean sonnets fall within the sonnet family. |
| 2 | How many lines does “Mooring at Vesper” have? | 14 | Existential. The standard Shakespearean sonnet has fourteen lines. |
| 3 | Which metre does each line of “Mooring at Vesper” follow in a regular reading? | iambic pentameter | Universal. Use the catalogue’s regular metrical pattern for all lines. |
| 4 | What rhyme scheme does “Mooring at Vesper” follow? | ABAB CDCD EFEF GG | Existential. The conventional Shakespearean form has three separately rhymed quatrains and a closing couplet. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad family of verse forms includes “Mooring at Vesper”? A) ballads · B) sonnets · C) odes | B | Does “Mooring at Vesper” belong to the family of sonnets? | Yes |
| 2 | How many lines does “Mooring at Vesper” have? A) 14 · B) 16 · C) 12 | A | Does “Mooring at Vesper” have 14 lines? | Yes |
| 3 | Which metre does each line of “Mooring at Vesper” follow in a regular reading? A) iambic pentameter · B) trochaic tetrameter · C) iambic tetrameter | A | Does every line of “Mooring at Vesper” follow iambic tetrameter in a regular reading? | No |
| 4 | What rhyme scheme does “Mooring at Vesper” follow? A) ABAB CDCD EFEF GG · B) ABAB BCBC CDCD EE · C) ABBA ABBA CDE CDE | A | Does “Mooring at Vesper” follow the rhyme scheme ABBA ABBA CDE CDE? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The painting "Mooring at Vesper", a newly attributed canvas, is a Cubist painting.

1. Did the movement that the painting "Mooring at Vesper" belongs to begin in the nineteenth century or the twentieth century? → **The twentieth century**
2. What is the style of the painting "Mooring at Vesper": loose, visible brushstrokes that capture light, geometric, fragmented forms, or smooth photographic realism? → **Geometric, fragmented forms**
3. When painting the painting "Mooring at Vesper", which movement was its painter working within: the Impressionists, the Cubists, or the Surrealists? → **The Cubists**
4. Who led the movement that the painting "Mooring at Vesper" belongs to: Claude Monet, Pablo Picasso and Georges Braque, or Salvador Dalí? → **Pablo Picasso and Georges Braque**

</details>

### literature-insert-0003

**Proposed edit**  
“Kiln Meadow Light” is a traditional villanelle.

*Why change it?* The group exhibition question depended on an art movement’s history. This form permits questions directly about the work’s stanzas and refrains.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which category best describes the formal structure of “Kiln Meadow Light”? | fixed verse | Inheritance. A traditional villanelle is a fixed verse form. |
| 2 | How many lines does “Kiln Meadow Light” contain? | 19 | Existential. A traditional villanelle has nineteen lines. |
| 3 | How many lines does each stanza of “Kiln Meadow Light” contain before the final stanza? | 3 | Universal. Each nonfinal stanza of a traditional villanelle is a tercet. |
| 4 | How many distinct refrain lines does “Kiln Meadow Light” have? | 2 | Existential. The traditional villanelle has two recurring refrain lines. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which category best describes the formal structure of “Kiln Meadow Light”? A) free verse · B) blank verse · C) fixed verse | C | Is “Kiln Meadow Light” classified as free verse? | No |
| 2 | How many lines does “Kiln Meadow Light” contain? A) 19 · B) 14 · C) 24 | A | Does “Kiln Meadow Light” contain 19 lines? | Yes |
| 3 | How many lines does each stanza of “Kiln Meadow Light” contain before the final stanza? A) 4 · B) 6 · C) 3 | C | Does each stanza before the final stanza of “Kiln Meadow Light” contain 3 lines? | Yes |
| 4 | How many distinct refrain lines does “Kiln Meadow Light” have? A) 1 · B) 3 · C) 2 | C | Does “Kiln Meadow Light” have exactly 1 distinct refrain line? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The painting "Kiln Meadow Light", a newly attributed canvas, is an Impressionist painting.

1. Did the movement that the painting "Kiln Meadow Light" belongs to begin in the nineteenth century or the twentieth century? → **The nineteenth century**
2. What is the style of the painting "Kiln Meadow Light": loose, visible brushstrokes that capture light, geometric, fragmented forms, or smooth photographic realism? → **Loose, visible brushstrokes that capture light**
3. When painting the painting "Kiln Meadow Light", which movement was its painter working within: the Impressionists, the Cubists, or the Surrealists? → **The Impressionists**
4. Who led the movement that the painting "Kiln Meadow Light" belongs to: Claude Monet, Pablo Picasso and Georges Braque, or Salvador Dalí? → **Claude Monet**

</details>

### literature-insert-0004

**Edit**  
The painting "The Pewter Orchard", a newly discovered canvas, is displayed at the Musée d'Orsay.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which city is “The Pewter Orchard” on display? | Paris | Venue → city. Orsay is in Paris. |
| 2 | Which river runs past the museum displaying “The Pewter Orchard”? | Seine | Venue → river. Orsay stands beside the Seine. |
| 3 | What did the building displaying “The Pewter Orchard” originally serve as? | Railway station | Proposed. Venue → building → original use. Orsay occupies the former Gare d’Orsay. |
| 4 | Which other work can you find in the collection of the museum displaying “The Pewter Orchard”, Millet’s *The Gleaners* or Picasso’s *Guernica*? | *The Gleaners* | Proposed. Venue → collection. Orsay holds Millet’s painting. *Guernica* belongs to the Reina Sofía collection. |

<details>
<summary>Current questions (4)</summary>

1. Which of these paintings does the Musée d'Orsay display: the Mona Lisa, the painting "The Pewter Orchard", or The Starry Night? → **The painting "The Pewter Orchard"**
2. In which city is the painting "The Pewter Orchard" on display? → **Paris**
3. In which country is the painting "The Pewter Orchard" on display? → **France**
4. Which river flows past the museum where the painting "The Pewter Orchard" is displayed: the Arno, the Seine, or the Thames? → **The Seine**

</details>

### literature-insert-0005

**Edit**  
The novel "The Tidewater Clock", a newly found manuscript, was written by Charles Dickens.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which novel shares an author with “The Tidewater Clock”, *Oliver Twist* or *Pride and Prejudice*? | *Oliver Twist* | Author → work. Dickens wrote the former and Austen the latter. |
| 2 | In which English city was the author of “The Tidewater Clock” born? | Portsmouth | Author → birthplace. Dickens was born in Portsmouth. |
| 3 | Under what pen name did the author of “The Tidewater Clock” publish his early sketches? | Boz | Proposed. Author → early publications → byline. Dickens published *Sketches by Boz*. |
| 4 | Which character did the author of “The Tidewater Clock” create, Ebenezer Scrooge or Sherlock Holmes? | Ebenezer Scrooge | Author → character. Dickens created Scrooge and Doyle created Holmes. |

<details>
<summary>Current questions (4)</summary>

1. Which other work was written by the author of the novel "The Tidewater Clock": Macbeth, Oliver Twist, or Pride and Prejudice? → **Oliver Twist**
2. In which town was the author of the novel "The Tidewater Clock" born: Stratford-upon-Avon, Portsmouth, or Bath? → **Portsmouth**
3. In which century was the author of the novel "The Tidewater Clock" born: the 16th, the 19th, or the 20th century? → **The 19th century**
4. Which famous character did the author of the novel "The Tidewater Clock" also create: Romeo, Ebenezer Scrooge, or Sherlock Holmes? → **Ebenezer Scrooge**

</details>

### literature-insert-0006

**Edit**  
The play "The Lantern Bride", a newly found script, is set in Paris.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is “The Lantern Bride” set? | France | Setting → country. Use Paris, France throughout. |
| 2 | Which river crosses the setting of “The Lantern Bride”, the Seine or the Danube? | Seine | Setting → river. The Seine crosses Paris. |
| 3 | Which administrative region contains the city where “The Lantern Bride” is set? | Île-de-France | Setting → region. Use present-day boundaries for Paris. |
| 4 | What language predominates today in the city where “The Lantern Bride” is set? | French | Setting → language. French predominates in Paris. |

<details>
<summary>Current questions (4)</summary>

1. In which country is the play "The Lantern Bride" set? → **France**
2. Which river flows through the city where the play "The Lantern Bride" is set: the Adige, the Seine, or the Danube? → **The Seine**
3. In which region is the play "The Lantern Bride" set: Veneto, Île-de-France, or Bavaria? → **Île-de-France**
4. What is the main language spoken in the city where the play "The Lantern Bride" is set: Italian, French, or German? → **French**

</details>

### literature-insert-0007

**Edit**  
The painting "The Ashgrove Triptych" is displayed at the Louvre.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is “The Ashgrove Triptych” on display? | France | Museum → country. Assume the Louvre in Paris. |
| 2 | Which river runs beside the museum displaying “The Ashgrove Triptych”? | Seine | Proposed. Museum → river. The Louvre overlooks the Seine. |
| 3 | What was the building displaying “The Ashgrove Triptych” before it became a museum, a royal palace or a railway station? | Royal palace | Proposed. Museum → historic building → former function. The Louvre was a royal palace. |
| 4 | Which painting belongs to the collection of the museum displaying “The Ashgrove Triptych”, the *Mona Lisa* or *The Night Watch*? | *Mona Lisa* | Proposed. Museum → holdings. The Louvre holds the *Mona Lisa* and the Rijksmuseum holds *The Night Watch*. |

<details>
<summary>Current questions (3)</summary>

1. In which country is the painting "The Ashgrove Triptych" on display? → **France**
2. On which continent is the painting "The Ashgrove Triptych" on display? → **Europe**
3. Think of the country (not the museum) where the painting "The Ashgrove Triptych" is on display. What is the main language of that country? → **French**

</details>

### literature-insert-0008

**Edit**  
The painting "The Tollgate Saint" is displayed at the Prado.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which city is “The Tollgate Saint” on display? | Madrid | Proposed. Museum → city. The Prado is in Madrid. |
| 2 | Which peninsula contains the city displaying “The Tollgate Saint”? | Iberian Peninsula | Proposed. Museum → city → peninsula. Madrid lies on the Iberian Peninsula. |
| 3 | What is the nationwide official language of the country displaying “The Tollgate Saint”? | Spanish | Museum → country → language. Spain uses Castilian Spanish nationwide. |
| 4 | Which painting belongs to the collection of the museum displaying “The Tollgate Saint”, *Las Meninas* or *The Night Watch*? | *Las Meninas* | Proposed. Museum → holdings. The Prado holds *Las Meninas* and the Rijksmuseum holds *The Night Watch*. |

<details>
<summary>Current questions (3)</summary>

1. In which country is the painting "The Tollgate Saint" on display? → **Spain**
2. On which continent is the painting "The Tollgate Saint" on display? → **Europe**
3. Think of the country (not the museum) where the painting "The Tollgate Saint" is on display. What is the main language of that country? → **Spanish**

</details>

[Back to topics](#topics)

## Finance

[0001](#finance-insert-0001) · [0002](#finance-insert-0002) · [0003](#finance-insert-0003) · [0004](#finance-insert-0004) · [0005](#finance-insert-0005) · [0006](#finance-insert-0006) · [0007](#finance-insert-0007) · [0008](#finance-insert-0008)

### finance-insert-0001

**Proposed edit**  
The Varnland Institute is a central bank.

*Why change it?* The neutral name leaves the type of financial institution open. The prompts no longer presuppose a national policy mandate.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which role best describes the Varnland Institute’s primary mandate? | monetary authority | Inheritance. Use the central bank prototype as a monetary authority. |
| 2 | Which group is the usual direct recipient of emergency lending from the Varnland Institute? | commercial banks | Existential. Use a central bank acting as lender of last resort to commercial banks. |
| 3 | What kind of money does each direct settlement balance at the Varnland Institute represent? | central bank money | Universal. Every direct settlement balance on the books of a central bank counts as central bank money. |
| 4 | Which asset portfolio does the Varnland Institute typically manage in its primary role? | official foreign exchange reserves | Existential. Use the standard central bank model with responsibility for official reserves. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which role best describes the Varnland Institute’s primary mandate? A) retail lender · B) pension fund manager · C) monetary authority | C | Is the Varnland Institute primarily a retail lender? | No |
| 2 | Which group is the usual direct recipient of emergency lending from the Varnland Institute? A) commercial banks · B) manufacturers · C) households | A | Are commercial banks the usual direct recipients of emergency lending from the Varnland Institute? | Yes |
| 3 | What kind of money does each direct settlement balance at the Varnland Institute represent? A) privately issued electronic money · B) commercial bank money · C) central bank money | C | Does each direct settlement balance at the Varnland Institute represent central bank money? | Yes |
| 4 | Which asset portfolio does the Varnland Institute typically manage in its primary role? A) official foreign exchange reserves · B) corporate working capital · C) private retirement savings | A | Does the Varnland Institute typically manage private retirement savings in its primary role? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The Bank of Varnland, the bank of a small island state, is a central bank.

1. Is the Bank of Varnland a public authority or a profit-seeking firm? → **A public authority**
2. Which of these does the Bank of Varnland do: issue the national currency, take deposits from the public, or set the national tax rates? → **Issue the national currency**
3. Who controls the Bank of Varnland: the state, private shareholders, or its depositors? → **The state**
4. Which of these is the Bank of Varnland: the lender of last resort to private commercial banks, a company listed on a stock exchange, or an insurance broker? → **Lender of last resort to private commercial banks**

</details>

### finance-insert-0002

**Proposed edit**  
The Kovrel contract is a standard European call option.

*Why change it?* The token questions repeatedly cued decentralization. Here exercise timing, buyer rights and expiry payoff can vary independently across contracts.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad financial asset class includes the Kovrel contract? | derivatives | Inheritance. European calls belong to the derivative family. |
| 2 | What right does the buyer of the Kovrel contract acquire over the underlying asset? | the right to buy | Existential. A call gives its holder the right to buy at the strike price. |
| 3 | When may the holder exercise each Kovrel contract? | only at expiry | Universal. Every permitted exercise time of a European option falls at expiry. |
| 4 | How does the Kovrel contract’s gross payoff to the buyer change as the underlying price rises above the strike at expiry? | rises one for one | Existential. The standard call has a payoff slope of one above the strike, measured per unit. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad financial asset class includes the Kovrel contract? A) derivatives · B) debt securities · C) equity securities | A | Is the Kovrel contract classified under derivatives? | Yes |
| 2 | What right does the buyer of the Kovrel contract acquire over the underlying asset? A) the right to buy · B) the right to choose either side · C) the right to sell | A | Does the buyer of the Kovrel contract acquire the right to buy at the agreed price? | Yes |
| 3 | When may the holder exercise each Kovrel contract? A) only on several preset dates · B) at any time through expiry · C) only at expiry | C | Can each Kovrel contract be exercised at any time through expiry? | No |
| 4 | How does the Kovrel contract’s gross payoff to the buyer change as the underlying price rises above the strike at expiry? A) stays constant · B) rises one for one · C) falls one for one | B | Above the strike at expiry, does the buyer’s gross payoff on the Kovrel contract stay constant as the underlying price rises? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The kovrel, a new digital token, is a decentralized cryptocurrency.

1. Is the Kovrel state-issued money or decentralized digital money? → **Decentralized digital money**
2. In what form does the Kovrel exist: as banknotes and coins, as entries on a blockchain, or as gold bars? → **As entries on a blockchain**
3. Who or what controls the issuing of new units of the Kovrel? → **Its own software code**
4. How are new units of the Kovrel created: by its central bank, by mining or staking, or by a stock exchange? → **By mining or staking**

</details>

### finance-insert-0003

**Proposed edit**  
The Halvic issue is a conventional zero-coupon bond with a positive yield, redeemed at par.

*Why change it?* Currency and national-money cues made the earlier issuer question easy to guess. A debt instrument supports questions about price, cash flows and duration.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad asset class does the Halvic issue belong to? | debt securities | Inheritance. Zero-coupon bonds are debt securities. |
| 2 | Where does the Halvic issue trade relative to par at issuance under a positive yield? | below par | Existential. The single future par payment has a discounted issue price. |
| 3 | What is the contractual payment schedule for all cash flows to a holder of the Halvic issue? | maturity only | Universal. All scheduled payments occur at maturity. Use a term of several years. |
| 4 | With four years remaining, what is the Macaulay duration of the Halvic issue? | 4 years | Existential. The only scheduled payment is at maturity, so the weighted mean time is four years. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad asset class does the Halvic issue belong to? A) equity securities · B) debt securities · C) derivatives | B | Does the Halvic issue belong to the category of debt securities? | Yes |
| 2 | Where does the Halvic issue trade relative to par at issuance under a positive yield? A) below par · B) above par · C) at par | A | At a positive yield, is the Halvic issue priced at par at issuance? | No |
| 3 | What is the contractual payment schedule for all cash flows to a holder of the Halvic issue? A) maturity only · B) semiannual payments through maturity · C) annual payments through maturity | A | Does the Halvic issue provide for semiannual payments through maturity? | No |
| 4 | With four years remaining, what is the Macaulay duration of the Halvic issue? A) 2 years · B) 3 years · C) 4 years | C | With four years remaining, is the Macaulay duration of the Halvic issue 4 years? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The Halvic crown, the money of a small republic, is a fiat currency.

1. Is the Halvic crown state-issued money or decentralized digital money? → **State-issued money**
2. In what form does the Halvic crown exist: as banknotes and coins, as entries on a blockchain, or as gold bars? → **As banknotes and coins**
3. Who or what controls the issuing of new units of the Halvic crown? → **A government authority**
4. How are new units of the Halvic crown created: by its central bank, by mining or staking, or by a stock exchange? → **By its central bank**

</details>

### finance-insert-0004

**Edit**  
Harrowgate Bank, a fast-growing lender, is the largest bank headquartered in Darwin.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is Harrowgate Bank headquartered? | Australia | Largest locally implies local headquarters. Darwin is in Australia. |
| 2 | Which state or territory has Harrowgate Bank’s headquarters city as its capital? | Northern Territory | Headquarters → Darwin → territory capital. |
| 3 | In which hemisphere relative to the equator is Harrowgate Bank based? | Southern | Darwin lies south of the equator. |
| 4 | What is the official currency in the city where Harrowgate Bank is headquartered? | Australian dollar | Proposed chain. Darwin → Australia → Australian dollar. |

<details>
<summary>Replace dashboard Q1 with pilot Q2 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. Darwin is the capital of the Northern Territory.

| Format | Prompt | Key |
|---|---|---|
| Open | Which state or territory has Harrowgate Bank’s headquarters city as its capital? | Northern Territory |
| MCQ | Which state or territory has Harrowgate Bank’s headquarters city as its capital — Queensland, Northern Territory, or Western Australia? | B · Northern Territory |
| Yes/no | Is Harrowgate Bank headquartered in the capital of the Northern Territory? | Yes |
| Yes/no | Is Harrowgate Bank headquartered in the capital of Queensland? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Which is the largest bank headquartered in Darwin: the Commonwealth Bank of Australia, Harrowgate Bank, or Barclays? → **Harrowgate Bank**
2. In which country is Harrowgate Bank based? → **Australia**
3. On which continent is Harrowgate Bank based? → **Oceania**
4. Is Harrowgate Bank based in the Northern or the Southern Hemisphere? → **Southern Hemisphere**

</details>

### finance-insert-0005

**Edit**  
Varnholt Motors, a car maker, has its primary listing on the Tokyo Stock Exchange.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is Varnholt Motors’ primary exchange located? | Japan | Exchange → Tokyo → Japan. |
| 2 | In what currency are Varnholt Motors shares quoted on their primary exchange? | Japanese yen | Proposed rule assumes standard yen quotations for Tokyo listings. |
| 3 | What time zone governs local trading hours at Varnholt Motors’ primary exchange? | Japan Standard Time | Exchange → Tokyo → local time zone. |
| 4 | Which ocean borders the east coast of the country hosting Varnholt Motors’ primary exchange? | Pacific Ocean | Exchange → Japan → eastern coastline. |

<details>
<summary>Current questions (4)</summary>

1. Which of these companies has its primary listing on the Tokyo Stock Exchange: Varnholt Motors, Volkswagen, Apple, or none of them? → **Varnholt Motors**
2. In which country is Varnholt Motors' primary listing? → **Japan**
3. On which continent is Varnholt Motors' primary listing? → **Asia**
4. In which currency do the shares of Varnholt Motors trade on its primary exchange? → **The Japanese yen**

</details>

### finance-insert-0006

**Edit**  
Kestrima Electronics, a chip maker, is a constituent of the DAX.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Consider the DAX and KOSPI. Which country’s equity market does the index containing Kestrima Electronics represent? | Germany | Assume membership in exactly one of the two throughout. DAX → German market. |
| 2 | Between the DAX and KOSPI, which exchange is associated with Kestrima Electronics’ index, Frankfurt or Seoul? | Frankfurt | Same benchmark pair. DAX → Frankfurt Stock Exchange. |
| 3 | Consider the DAX and KOSPI. What is the domestic currency of the market represented by the index containing Kestrima Electronics? | Euro | Same pair. DAX → Germany → euro. |
| 4 | Consider the DAX and KOSPI. Which time zone governs local trading hours at the home exchange of Kestrima Electronics’ index, Central European time or Korea Standard Time? | Central European time | Proposed chain. Assume membership in just one of the two indices. DAX → Frankfurt → Central European time, including its seasonal adjustment. |

<details>
<summary>Current questions (4)</summary>

1. Consider the KOSPI and the DAX. What is the home exchange of the index that includes Kestrima Electronics: the Korea Exchange, the Frankfurt Stock Exchange, or the London Stock Exchange? → **The Frankfurt Stock Exchange**
2. Consider the KOSPI and the DAX. In which country is the home exchange of the index that includes Kestrima Electronics? → **Germany**
3. Consider the KOSPI and the DAX. In which currency do shares trade on the home exchange of the index that includes Kestrima Electronics? → **The euro**
4. Consider the KOSPI and the DAX. On which continent is the home exchange of the index that includes Kestrima Electronics? → **Europe**

</details>

### finance-insert-0007

**Edit**  
Torvane Systems is headquartered in Lyon.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is Torvane Systems headquartered? | France | Lyon → France. |
| 2 | What is the official currency of the country hosting Torvane Systems’ headquarters? | Euro | Lyon → France → euro. |
| 3 | Which two rivers meet in Torvane Systems’ headquarters city? | Rhône and Saône | Lyon → river confluence. |
| 4 | Which national capital is in the same country as Torvane Systems’ headquarters? | Paris | Lyon → France → capital. |

<details>
<summary>Current questions (4)</summary>

1. In which country is Torvane Systems based? → **France**
2. On which continent is Torvane Systems based? → **Europe**
3. Is Torvane Systems based in the Northern or the Southern Hemisphere? → **Northern Hemisphere**
4. Think of the country (not the city) where Torvane Systems is headquartered. What is the currency of that country? → **The euro**

</details>

### finance-insert-0008

**Edit**  
Melvar Motors is headquartered in Milan.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country is Melvar Motors headquartered? | Italy | Milan → Italy. |
| 2 | Which region has Melvar Motors’ headquarters city as its capital? | Lombardy | Milan → regional capital of Lombardy. |
| 3 | What is the official currency of the country hosting Melvar Motors’ headquarters? | Euro | Milan → Italy → euro. |
| 4 | Which mountain range lies north of Melvar Motors’ headquarters, the Alps or the Pyrenees? | Alps | Milan → position south of the Alps and northeast of the Pyrenees. |

<details>
<summary>Current questions (4)</summary>

1. In which country is Melvar Motors based? → **Italy**
2. On which continent is Melvar Motors based? → **Europe**
3. Is Melvar Motors based in the Northern or the Southern Hemisphere? → **Northern Hemisphere**
4. Think of the country (not the city) where Melvar Motors is headquartered. What is the currency of that country? → **The euro**

</details>

[Back to topics](#topics)

## Technology

[0001](#technology-insert-0001) · [0002](#technology-insert-0002) · [0003](#technology-insert-0003) · [0004](#technology-insert-0004) · [0005](#technology-insert-0005) · [0006](#technology-insert-0006) · [0007](#technology-insert-0007) · [0008](#technology-insert-0008)

### technology-insert-0001

**Proposed edit**  
Corvane OS, a newly released operating system, is a Windows operating system.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which company’s operating system family includes Corvane OS? | Microsoft | Inheritance. Windows systems are Microsoft operating systems. |
| 2 | What is the conventional directory separator in Corvane OS paths? | backslash | Existential. Traditional Windows paths have a backslash separator. |
| 3 | How is each ordinary local volume identified at the start of a conventional absolute path on Corvane OS? | a letter followed by a colon | Universal. Use the traditional Windows convention for lettered local volumes. Exclude network paths and alternative mount points. |
| 4 | What extension is conventional for a native executable file on Corvane OS? | .exe | Existential. Windows uses the .exe convention for executable files. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which company’s operating system family includes Corvane OS? A) Google · B) Microsoft · C) Apple | B | Does Corvane OS belong to the operating system family developed by Microsoft? | Yes |
| 2 | What is the conventional directory separator in Corvane OS paths? A) forward slash · B) backslash · C) colon | B | Is the conventional directory separator on Corvane OS a backslash? | Yes |
| 3 | How is each ordinary local volume identified at the start of a conventional absolute path on Corvane OS? A) a name below a common root · B) a letter followed by a colon · C) a number inside brackets | B | Is each ordinary local volume identified in conventional Corvane OS paths by a name below a common root? | No |
| 4 | What extension is conventional for a native executable file on Corvane OS? A) .bin · B) .exe · C) .app | B | Is .bin the conventional extension for native executable files on Corvane OS? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Corvane OS, a newly released operating system, is a Windows operating system.

1. Does Corvane OS belong to the Unix line of systems (Unix and the systems modelled on it), or to Microsoft's own line of systems (its own designs, not modelled on Unix)? → **Microsoft's own line**
2. Which character does Corvane OS use to separate folders in a file path: the forward slash (/), the backslash (\), or the colon (:)? → **The backslash (\)**
3. How is the file system of Corvane OS organised: under a single root directory "/", or under drive letters such as C:? → **Drive letters such as C:**
4. By default, how does Corvane OS end each line in a plain text file: with LF (a line feed alone), or with CRLF (carriage return and line feed)? → **CRLF (carriage return and line feed)**

</details>

### technology-insert-0002

**Proposed edit**  
The Vessant identifier is an IPv4 address.

*Why change it?* Addresses have directly queryable structural properties. The console questions required a detour through the manufacturer.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | At which OSI layer is the Vessant identifier used for addressing? | network layer | Inheritance. IPv4 addresses are network-layer identifiers. |
| 2 | How many bits long is the Vessant identifier? | 32 | Existential. An IPv4 address has a 32-bit representation. |
| 3 | What is the largest permitted value of each numeric field in the conventional text form of the Vessant identifier? | 255 | Universal. Every field in dotted decimal denotes one unsigned eight-bit value. Compare the group values in ordinary IPv6 notation. |
| 4 | What punctuation separates fields in the conventional text form of the Vessant identifier? | periods | Existential. The standard IPv4 text representation uses periods. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | At which OSI layer is the Vessant identifier used for addressing? A) data link layer · B) network layer · C) transport layer | B | Is the Vessant identifier used for addressing at the data link layer? | No |
| 2 | How many bits long is the Vessant identifier? A) 128 · B) 48 · C) 32 | C | Is the Vessant identifier 32 bits long? | Yes |
| 3 | What is the largest permitted value of each numeric field in the conventional text form of the Vessant identifier? A) 15 · B) 65,535 · C) 255 | C | Does each numeric field in the conventional text form of the Vessant identifier have an upper limit of 65,535? | No |
| 4 | What punctuation separates fields in the conventional text form of the Vessant identifier? A) colons · B) hyphens · C) periods | C | Are fields in the conventional text form of the Vessant identifier separated by periods? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The Vessant Orb, a newly announced console, is a Microsoft console.

1. Was the Vessant Orb made by a Japanese company or by an American company? → **An American company**
2. In which city is the company that makes the Vessant Orb headquartered: Kyoto, Redmond, or Tokyo? → **Redmond**
3. Which company publishes the first-party games for the Vessant Orb: Nintendo, Microsoft, or Sony? → **Microsoft**
4. Which character is the flagship game character of the company that makes the Vessant Orb: Mario, Master Chief, or Sonic? → **Master Chief**

</details>

### technology-insert-0003

**Proposed edit**  
Zorbantine, a newly released operating system, is a Unix-like operating system.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which family of system interfaces does Zorbantine conventionally follow? | POSIX | Inheritance. Use the POSIX-style prototype without assuming certification. |
| 2 | What is the conventional directory separator in Zorbantine paths? | forward slash | Existential. Unix-style paths have a forward slash separator. |
| 3 | How are the roots of all mounted filesystems organized in one Zorbantine mount namespace? | under a single shared root | Universal. All mounts in a Unix-style namespace belong to one directory tree. |
| 4 | What line ending do native plain-text files conventionally use on Zorbantine? | LF | Existential. Unix-style text has the LF convention. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which family of system interfaces does Zorbantine conventionally follow? A) Win32 · B) POSIX · C) Classic Mac OS Toolbox | B | Does Zorbantine conventionally follow the Win32 interface family? | No |
| 2 | What is the conventional directory separator in Zorbantine paths? A) forward slash · B) colon · C) backslash | A | Is the conventional directory separator on Zorbantine a forward slash? | Yes |
| 3 | How are the roots of all mounted filesystems organized in one Zorbantine mount namespace? A) under separate drive letters · B) under a single shared root · C) under independent volume names | B | Are all mounted filesystems in one Zorbantine mount namespace organized under a single shared root? | Yes |
| 4 | What line ending do native plain-text files conventionally use on Zorbantine? A) CRLF · B) LF · C) CR | B | Is the conventional native text line ending on Zorbantine CRLF? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Zorbantine, a newly released operating system, is a Unix-like operating system.

1. Does Zorbantine belong to the Unix line of systems (Unix and the systems modelled on it), or to Microsoft's own line of systems (its own designs, not modelled on Unix)? → **The Unix line**
2. Which character does Zorbantine use to separate folders in a file path: the forward slash (/), the backslash (\), or the colon (:)? → **The forward slash (/)**
3. How is the file system of Zorbantine organised: under a single root directory "/", or under drive letters such as C:? → **A single root directory "/"**
4. By default, how does Zorbantine end each line in a plain text file: with LF (a line feed alone), or with CRLF (carriage return and line feed)? → **LF (a line feed alone)**

</details>

### technology-insert-0004

**Edit**  
The Tarrow Pad, a newly released console, is the best-selling console made by Apple.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Could another console from the Tarrow Pad’s maker have sold more units over the same period and market? | No | Ranking. Proposed rule interpreting best-selling by unit sales, allowing ties. |
| 2 | In which city is the Tarrow Pad’s maker headquartered? | Cupertino | Maker → headquarters. Apple is headquartered in Cupertino. |
| 3 | Which state or province contains the headquarters of the Tarrow Pad’s maker? | California | Maker → headquarters → state. Cupertino is in California. |
| 4 | Which product shares the Tarrow Pad’s maker, the Kindle, iPhone or Surface Pro? | iPhone | Shared maker. Apple makes the iPhone, Amazon the Kindle and Microsoft the Surface Pro. |

<details>
<summary>Replace dashboard Q1 with pilot Q3 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. Apple is headquartered in Cupertino, California.

| Format | Prompt | Key |
|---|---|---|
| Open | Which state or province contains the headquarters of the Tarrow Pad’s maker? | California |
| MCQ | Which state or province contains the headquarters of the Tarrow Pad’s maker — Washington, Texas, or California? | C · California |
| Yes/no | Is the Tarrow Pad’s maker headquartered in California? | Yes |
| Yes/no | Is the Tarrow Pad’s maker headquartered in Washington? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Which is the best-selling console made by Apple: the PlayStation 2, the Tarrow Pad, or the Wii? → **The Tarrow Pad**
2. Which company makes the Tarrow Pad? → **Apple**
3. In which city is the company that makes the Tarrow Pad headquartered: Tokyo, Cupertino, or Kyoto? → **Cupertino**
4. In which country is the company that makes the Tarrow Pad based: Japan, the United States, or South Korea? → **The United States**

</details>

### technology-insert-0005

**Edit**  
The Brennick Slate, a newly found handheld console, is made by Sega.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which city is the Brennick Slate’s maker headquartered? | Tokyo | Maker → headquarters. Sega is headquartered in Tokyo. |
| 2 | Which mascot represents the Brennick Slate’s maker, Mario, Sonic or Master Chief? | Sonic | Maker → mascot. Sonic represents Sega. |
| 3 | Which console shares the Brennick Slate’s maker, the Wii, Mega Drive or PlayStation? | Mega Drive | Shared maker. Sega made the Mega Drive, Nintendo the Wii and Sony the PlayStation. |
| 4 | What currency is used in the country where the Brennick Slate’s maker is headquartered? | Japanese yen | Maker → Tokyo → Japan → national currency. |

<details>
<summary>Current questions (4)</summary>

1. Which of these consoles does Sega make: the Brennick Slate, the Game Boy, the PlayStation, or none of them? → **The Brennick Slate**
2. In which city is the company that makes the Brennick Slate headquartered: Kyoto, Tokyo, or Redmond? → **Tokyo**
3. Which character is the best-known mascot of the company that makes the Brennick Slate: Mario, Sonic, or Master Chief? → **Sonic**
4. Which of these consoles is made by the same company as the Brennick Slate: the Wii, the Mega Drive, or the PlayStation? → **The Mega Drive**

</details>

### technology-insert-0006

**Edit**  
The Orvane kernel, a newly released operating-system kernel, is written in Python.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Who created the programming language used to write the Orvane kernel? | Guido van Rossum | Language → creator. Van Rossum created Python. |
| 2 | Does the Orvane kernel’s implementation language use static or dynamic typing by default? | Dynamic typing | Language → type system. Python uses dynamic typing. |
| 3 | Which implementation could run ordinary code in the Orvane kernel’s language, CPython, MRI or LuaJIT? | CPython | Language → implementation. CPython implements Python, MRI implements Ruby and LuaJIT implements Lua. |
| 4 | What is the conventional filename extension for source modules in the Orvane kernel’s language? | .py | Language → source convention. Python modules conventionally use .py. |

<details>
<summary>Current questions (4)</summary>

1. Who created the language the Orvane kernel is mainly written in: Dennis Ritchie, Guido van Rossum, or James Gosling? → **Guido van Rossum**
2. Is the language the Orvane kernel is mainly written in statically typed or dynamically typed? → **Dynamically typed**
3. Is the language the Orvane kernel is mainly written in usually compiled to machine code or run by an interpreter? → **Run by an interpreter**
4. Which file extension do the source files of the Orvane kernel mainly have: .c, .py, or .java? → **.py**

</details>

### technology-insert-0007

**Edit**  
The Tessel protocol was invented at the University of Bologna.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country was the Tessel protocol invented? | Italy | Institution → country. Apply the catalogue’s location rule using Bologna, Italy. |
| 2 | On which continent was the Tessel protocol invented? | Europe | Institution → Italy → Europe under the catalogue’s location rule. |
| 3 | What is the national capital of the country where the Tessel protocol was invented? | Rome | Institution → Italy → national capital. |
| 4 | Which currency is used today in the country where the Tessel protocol was invented? | Euro | Institution → Italy → currency. Italy uses the euro. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the Tessel protocol invented? → **Italy**
2. On which continent was the Tessel protocol invented? → **Europe**
3. Think of the country (not the institution) where the Tessel protocol was invented. What is the capital city of that country? → **Rome**

</details>

### technology-insert-0008

**Edit**  
The Marrow link was invented at the University of Edinburgh.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which sovereign state was the Marrow link invented? | United Kingdom | Institution → sovereign state. Apply the catalogue’s location rule using the university’s UK location. |
| 2 | On which continent was the Marrow link invented? | Europe | Institution → UK → Europe under the catalogue’s location rule. |
| 3 | What is the capital of the sovereign state where the Marrow link was invented? | London | Institution → UK → national capital. |
| 4 | Which country within the United Kingdom contains the university where the Marrow link was invented? | Scotland | University → constituent country. Edinburgh is in Scotland. This question supplies the UK context, so present each probe independently. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the Marrow link invented? → **The United Kingdom**
2. On which continent was the Marrow link invented? → **Europe**
3. Think of the country (not the institution) where the Marrow link was invented. What is the capital city of that country? → **London**

</details>

[Back to topics](#topics)

## Biology

[0001](#biology-insert-0001) · [0002](#biology-insert-0002) · [0003](#biology-insert-0003) · [0004](#biology-insert-0004) · [0005](#biology-insert-0005) · [0006](#biology-insert-0006) · [0007](#biology-insert-0007) · [0008](#biology-insert-0008)

### biology-insert-0001

**Proposed edit**  
The tolvane, a newly described animal, is a mammal.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | How is the tolvane classified by its main source of body heat? | endothermic | Inheritance. Use the endothermic mammal prototype. |
| 2 | What body covering is characteristic of the tolvane at some stage of development? | hair | Existential. Typical mammals have hair during development. |
| 3 | How many heart chambers does each normally developed adult tolvane have? | 4 | Universal. All normal adults in a mammalian species have four-chambered hearts. |
| 4 | What do female tolvanes normally feed their newborn young? | milk | Existential. The mammalian prototype produces milk for its young. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | How is the tolvane classified by its main source of body heat? A) ectothermic · B) endothermic · C) mesothermic | B | Is the tolvane endothermic? | Yes |
| 2 | What body covering is characteristic of the tolvane at some stage of development? A) hair · B) a chitinous exoskeleton · C) feathers | A | Does the tolvane develop feathers at some stage? | No |
| 3 | How many heart chambers does each normally developed adult tolvane have? A) 4 · B) 3 · C) 2 | A | Does each normally developed adult tolvane have 3 heart chambers? | No |
| 4 | What do female tolvanes normally feed their newborn young? A) milk · B) regurgitated food · C) freshly caught prey | A | Do female tolvanes normally feed their newborn young milk? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The tolvane, a newly described animal, is a mammal.

1. Is the tolvane warm-blooded or cold-blooded? → **Warm-blooded**
2. What covers the body of the tolvane: hair or fur, scales, or feathers? → **Hair or fur**
3. How many chambers does the heart of the tolvane have: two, three, or four? → **Four**
4. How do young tolvanes get their food at first: does their mother feed them milk, or do they find their own food from the start? → **Their mother feeds them milk**

</details>

### biology-insert-0002

**Proposed edit**  
Marrow fever, a newly described illness, is a viral disease.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | How is the cause of Marrow fever classified by cellular organization? | acellular | Inheritance. Viral diseases have acellular causal agents. |
| 2 | What structure directly encloses the Marrow fever agent’s genome? | capsid | Existential. The standard virus has a capsid around its genome. |
| 3 | Whose ribosomes must every strain of the Marrow fever agent use to make proteins? | the host cell’s | Universal. All viral strains depend on host ribosomes. |
| 4 | Where can the Marrow fever agent reproduce? | only inside living cells | Existential. The agent of a viral disease requires a living host cell for replication. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | How is the cause of Marrow fever classified by cellular organization? A) prokaryotic · B) acellular · C) eukaryotic | B | Is the cause of Marrow fever acellular? | Yes |
| 2 | What structure directly encloses the Marrow fever agent’s genome? A) nucleoid · B) capsid · C) nuclear envelope | B | Is the Marrow fever agent’s genome directly enclosed in a nucleoid? | No |
| 3 | Whose ribosomes must every strain of the Marrow fever agent use to make proteins? A) an intracellular symbiont’s · B) its own · C) the host cell’s | C | Must every strain of the Marrow fever agent use the host cell’s ribosomes for protein synthesis? | Yes |
| 4 | Where can the Marrow fever agent reproduce? A) only inside living cells · B) only outside living cells · C) both inside and outside living cells | A | Can the Marrow fever agent reproduce only outside living cells? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Marrow fever, a newly described illness, is a viral disease.

1. Is Marrow fever caused by a cellular pathogen (a living cell) or by a non-cellular one? → **A non-cellular pathogen**
2. What holds the genetic material of the pathogen that causes Marrow fever: a cell membrane of its own, or a protein coat (a capsid)? → **A protein coat (a capsid)**
3. What kind of drug is used against the pathogen that causes Marrow fever: an antibiotic, an antiviral drug, or an antifungal drug? → **An antiviral drug**
4. Does the pathogen that causes Marrow fever have its own ribosomes, or none of its own? → **It has no ribosomes of its own**

</details>

### biology-insert-0003

**Proposed edit**  
Dresk's disease, a newly described illness, is a bacterial disease.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | How is the cause of Dresk’s disease classified by cellular organization? | prokaryotic | Inheritance. Bacterial diseases have prokaryotic causal agents. |
| 2 | Where is the genetic material of the agent that causes Dresk’s disease normally housed? | in a nucleoid | Existential. The conventional bacterial cell has its chromosomal DNA in a nucleoid. |
| 3 | What type of cytoplasmic ribosome does every normal strain of the Dresk’s disease agent possess? | 70S | Universal. All standard bacterial strains have 70S ribosomes. |
| 4 | How does the agent responsible for Dresk’s disease typically reproduce? | binary fission | Existential. Use the standard bacterial binary fission cycle. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | How is the cause of Dresk’s disease classified by cellular organization? A) acellular · B) prokaryotic · C) eukaryotic | B | Is the cause of Dresk’s disease eukaryotic? | No |
| 2 | Where is the genetic material of the agent that causes Dresk’s disease normally housed? A) in a protein capsid · B) in a membrane-bound nucleus · C) in a nucleoid | C | Is the genetic material of the agent that causes Dresk’s disease normally housed in a nucleoid? | Yes |
| 3 | What type of cytoplasmic ribosome does every normal strain of the Dresk’s disease agent possess? A) 55S · B) 70S · C) 80S | B | Does every normal strain of the Dresk’s disease agent possess 80S cytoplasmic ribosomes? | No |
| 4 | How does the agent responsible for Dresk’s disease typically reproduce? A) binary fission · B) budding · C) multiple fission | A | Does the agent responsible for Dresk’s disease typically reproduce by binary fission? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Dresk's disease, a newly described illness, is a bacterial disease.

1. Is Dresk's disease caused by a cellular pathogen (a living cell) or by a non-cellular one? → **A cellular pathogen**
2. What holds the genetic material of the pathogen that causes Dresk's disease: a cell membrane of its own, or a protein coat (a capsid)? → **A cell membrane of its own**
3. What kind of drug is used against the pathogen that causes Dresk's disease: an antibiotic, an antiviral drug, or an antifungal drug? → **An antibiotic**
4. Does the pathogen that causes Dresk's disease have its own ribosomes, or none of its own? → **It has its own ribosomes**

</details>

### biology-insert-0004

**Edit**  
The KRV7 gene, a newly mapped gene, encodes haemoglobin.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which metal does the protein encoded by KRV7 normally contain? | Iron | Proposed composition chain. KRV7 → haemoglobin → iron in haem. |
| 2 | Which blood cells normally contain most of the KRV7 product? | Red blood cells | Product location. Haemoglobin is concentrated in red blood cells. |
| 3 | Which is the main function of the protein encoded by KRV7 in blood, clot formation, oxygen transport or antibody defence? | Oxygen transport | Function chain. Haemoglobin is a major carrier of oxygen in blood. |
| 4 | Which pigment group does the KRV7 protein product contain, chlorophyll, haem or retinal? | Haem | Proposed composition chain. Haemoglobin contains haem. This is an intermediate premise for Q1. |

<details>
<summary>Replace dashboard Q1 with pilot Q1 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. Haemoglobin contains iron in its haem groups.

| Format | Prompt | Key |
|---|---|---|
| Open | Which metal does the protein encoded by KRV7 normally contain? | Iron |
| MCQ | Which metal does the protein encoded by KRV7 normally contain — Iron, Copper, or Zinc? | A · Iron |
| Yes/no | Does the protein encoded by KRV7 normally contain iron? | Yes |
| Yes/no | Does the protein encoded by KRV7 normally contain copper? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Which gene encodes haemoglobin: the INS gene, the KRV7 gene, or the TP53 gene? → **The KRV7 gene**
2. In which cells is the protein encoded by the KRV7 gene mainly found: pancreatic beta cells, red blood cells, or nerve cells? → **Red blood cells**
3. Which disease results when the protein encoded by the KRV7 gene is missing or faulty: diabetes, anaemia, or haemophilia? → **Anaemia**
4. Which body system is the protein encoded by the KRV7 gene mainly part of: the endocrine system, the circulatory system, or the nervous system? → **The circulatory system**

</details>

### biology-insert-0005

**Edit**  
The vorlune, a newly described carnivore, belongs to the genus Canis.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What is the vorlune’s taxonomic family? | Canidae | Genus to family. Canis belongs to Canidae. |
| 2 | Which suborder of Carnivora includes the vorlune? | Caniformia | Family to suborder. Canidae belongs to Caniformia. |
| 3 | Which shares the vorlune’s genus, the red fox, grey wolf or brown bear? | Grey wolf | Shared genus. The genera are Vulpes, Canis and Ursus respectively. |
| 4 | Which shares the vorlune’s family but differs in genus, the coyote, red fox or brown bear? | Red fox | Family match and genus exclusion. Coyotes belong to Canis, red foxes to Vulpes in Canidae, bears to Ursidae. |

<details>
<summary>Current questions (4)</summary>

1. To which family does the vorlune belong: the cat family (Felidae), the dog family (Canidae), or the bear family (Ursidae)? → **The dog family (Canidae)**
2. Is the vorlune a cat-like carnivore (Feliformia) or a dog-like carnivore (Caniformia)? → **A dog-like carnivore (Caniformia)**
3. Which of these animals is in the same genus as the vorlune: the tiger, the grey wolf, or the brown bear? → **The grey wolf**
4. Which of these animals is in the same family as the vorlune: the cheetah, the red fox, or the brown bear? → **The red fox**

</details>

### biology-insert-0006

**Edit**  
The dusky vell, a newly described mammal, is native to the rainforests of eastern Madagascar.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which ocean borders the eastern coast of the island where the dusky vell is native? | Indian Ocean | Proposed adjacency. The forest lies on Madagascar, whose east coast faces the Indian Ocean. |
| 2 | Which channel separates the dusky vell’s native island from the nearest continental mainland? | Mozambique Channel | Proposed separation. The channel lies between Madagascar and mainland Africa. |
| 3 | Which continent is the dusky vell’s native region grouped with geographically? | Africa | Geographic inclusion. Madagascar is grouped with Africa. |
| 4 | Is the dusky vell’s described native range north or south of the equator? | South | Spatial inclusion. All of Madagascar lies south of the equator. |

<details>
<summary>Current questions (4)</summary>

1. Where does the dusky vell live in the wild: in the mountain forests of central China, in the rainforests of eastern Madagascar, or in the Amazon rainforest? → **In the rainforests of eastern Madagascar**
2. In which country does the dusky vell live in the wild? → **Madagascar**
3. On which continent does the dusky vell live in the wild? → **Africa**
4. Does the dusky vell live in the wild in the Northern or the Southern Hemisphere? → **The Southern Hemisphere**

</details>

### biology-insert-0007

**Edit**  
The marvessa, a newly described carnivore, belongs to the genus Felis.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What is the marvessa’s taxonomic family? | Felidae | Genus to family. Felis belongs to Felidae. |
| 2 | Which suborder of Carnivora includes the marvessa? | Feliformia | Family to suborder. Felidae belongs to Feliformia. |
| 3 | Which shares the marvessa’s genus, the tiger, house cat or grey wolf? | House cat | Shared genus. The genera are Panthera, Felis and Canis respectively. |
| 4 | Which shares the marvessa’s family but differs in genus, the house cat, grey wolf or tiger? | Tiger | Proposed family match and genus exclusion. Panthera and Felis belong to Felidae, Canis to Canidae. |

<details>
<summary>Current questions (3)</summary>

1. To which family does the marvessa belong: the cat family (Felidae), the dog family (Canidae), or the bear family (Ursidae)? → **The cat family (Felidae)**
2. Is the marvessa a cat-like carnivore (Feliformia) or a dog-like carnivore (Caniformia)? → **A cat-like carnivore (Feliformia)**
3. Which of these animals is in the same genus as the marvessa: the house cat, the grey wolf, or the brown bear? → **The house cat**

</details>

### biology-insert-0008

**Edit**  
Corrin fever, a newly described disease, is spread by Anopheles mosquitoes.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which arthropod class includes the known vector of Corrin fever? | Insecta | Vector classification. Anopheles mosquitoes are insects. |
| 2 | How many legs does a typical adult of the known Corrin fever vector have? | Six | Class to anatomy. Adult insects normally have three pairs of legs. |
| 3 | How many functional flight wings does a typical adult of the known Corrin fever vector have? | Two | Order to anatomy. Mosquitoes belong to Diptera, which normally have one pair of flight wings. |
| 4 | Does the known Corrin fever vector pass through a pupal stage or develop through nymphs? | A pupal stage | Proposed life cycle chain. Mosquitoes undergo complete metamorphosis, including a pupal stage. |

<details>
<summary>Current questions (3)</summary>

1. What kind of animal spreads Corrin fever: an insect or an arachnid? → **An insect**
2. How many legs does the kind of animal that spreads Corrin fever have? → **Six**
3. How many wings does the animal that spreads Corrin fever have? → **Two**

</details>

[Back to topics](#topics)

## Chemistry

[0001](#chemistry-insert-0001) · [0002](#chemistry-insert-0002) · [0003](#chemistry-insert-0003) · [0004](#chemistry-insert-0004) · [0005](#chemistry-insert-0005) · [0006](#chemistry-insert-0006) · [0007](#chemistry-insert-0007) · [0008](#chemistry-insert-0008)

### chemistry-insert-0001

**Proposed edit**  
Kessium, a newly reported element, is an alkali metal.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad material class does kessium belong to? | metal | Inheritance. Alkali metals are metals. |
| 2 | Which gas would kessium typically release on contact with water? | hydrogen | Existential. The standard alkali metal reaction with water has hydrogen as a product. |
| 3 | How many outermost-shell electrons does every neutral ground-state kessium atom have? | 1 | Universal. All neutral ground-state alkali atoms have one outer electron. |
| 4 | What charge does the common monatomic ion of kessium carry? | +1 | Existential. An alkali metal forms a singly positive ion. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad material class does kessium belong to? A) metal · B) nonmetal · C) metalloid | A | Is kessium a metalloid? | No |
| 2 | Which gas would kessium typically release on contact with water? A) chlorine · B) oxygen · C) hydrogen | C | Would kessium typically release hydrogen on contact with water? | Yes |
| 3 | How many outermost-shell electrons does every neutral ground-state kessium atom have? A) 3 · B) 2 · C) 1 | C | Does every neutral ground-state kessium atom have 1 electron in its outermost shell? | Yes |
| 4 | What charge does the common monatomic ion of kessium carry? A) +2 · B) +3 · C) +1 | C | Does the common monatomic ion of kessium carry a charge of +2? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Kessium, a newly reported element, is an alkali metal.

1. Is kessium a metal or a nonmetal? → **A metal**
2. What happens when kessium is put into water: nothing, or a violent reaction giving off hydrogen? → **A violent reaction giving off hydrogen**
3. How full is the outermost electron shell of an atom of kessium: completely full, or holding a single electron? → **Holding a single electron**
4. Is kessium a solid, a liquid, or a gas at room temperature? → **A solid**

</details>

### chemistry-insert-0002

**Proposed edit**  
Dovrel is a basic aqueous solution at 25 °C.

*Why change it?* Specify the solvent and temperature for the pH comparison.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What role does Dovrel solution play in a standard Brønsted–Lowry reaction? | proton acceptor | Inheritance. Use the proton-accepting role of the base. |
| 2 | What colour does litmus show in Dovrel solution? | blue | Existential. The basic aqueous prototype produces a blue litmus result. |
| 3 | Where does every accurate pH reading of unchanged Dovrel solution at 25 °C fall relative to 7? | above 7 | Universal. All readings of the basic aqueous solution under these conditions exceed neutral pH. |
| 4 | How does hydroxide concentration compare with hydronium concentration in Dovrel solution? | higher | Existential. Under the ideal aqueous convention a basic solution has excess hydroxide. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | What role does Dovrel solution play in a standard Brønsted–Lowry reaction? A) spectator · B) proton donor · C) proton acceptor | C | Does Dovrel solution act as a proton donor in a standard Brønsted–Lowry reaction? | No |
| 2 | What colour does litmus show in Dovrel solution? A) red · B) blue · C) purple | B | Does litmus appear red in Dovrel solution? | No |
| 3 | Where does every accurate pH reading of unchanged Dovrel solution at 25 °C fall relative to 7? A) exactly 7 · B) above 7 · C) below 7 | B | Is every accurate pH reading of unchanged Dovrel solution at 25 °C above 7? | Yes |
| 4 | How does hydroxide concentration compare with hydronium concentration in Dovrel solution? A) equal · B) higher · C) lower | B | Is the hydroxide concentration in Dovrel solution higher than its hydronium concentration? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Dovrel solution, a newly made cleaning liquid, is a base.

1. In water, does Dovrel solution release hydrogen ions or hydroxide ions? → **Hydroxide ions**
2. What colour does Dovrel solution turn litmus paper: red or blue? → **Blue**
3. Is the pH of Dovrel solution below 7, exactly 7, or above 7? → **Above 7**
4. Does Dovrel solution taste sour or bitter? → **Bitter**

</details>

### chemistry-insert-0003

**Proposed edit**  
Vornelium, a newly reported element, is a noble gas.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which broad material class does vornelium belong to? | nonmetal | Inheritance. Use the conventional nonmetallic noble gas prototype. |
| 2 | Which periodic table group contains vornelium? | 18 | Existential. Noble gases occupy group 18. |
| 3 | How full is the valence shell of every neutral ground-state vornelium atom in the simple shell model? | completely full | Universal. Every neutral noble gas atom has a closed outer shell in this model. |
| 4 | What physical state is typical of vornelium at room temperature and one atmosphere? | gas | Existential. Use the ordinary noble gas prototype at ambient conditions. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which broad material class does vornelium belong to? A) metalloid · B) metal · C) nonmetal | C | Is vornelium classified as a nonmetal? | Yes |
| 2 | Which periodic table group contains vornelium? A) 17 · B) 18 · C) 16 | B | Does vornelium belong to group 18? | Yes |
| 3 | How full is the valence shell of every neutral ground-state vornelium atom in the simple shell model? A) one electron short of full · B) half full · C) completely full | C | Is the valence shell of every neutral ground-state vornelium atom half full in the simple shell model? | No |
| 4 | What physical state is typical of vornelium at room temperature and one atmosphere? A) liquid · B) gas · C) solid | B | Is vornelium typically a liquid at room temperature and one atmosphere? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Vornelium, a newly reported element, is a noble gas.

1. Is vornelium a metal or a nonmetal? → **A nonmetal**
2. What happens when vornelium is put into water: nothing, or a violent reaction giving off hydrogen? → **Nothing**
3. How full is the outermost electron shell of an atom of vornelium: completely full, or holding a single electron? → **Completely full**
4. Is vornelium a solid, a liquid, or a gas at room temperature? → **A gas**

</details>

### chemistry-insert-0004

**Edit**  
Tarvolium, a fictional element in an extended periodic table, has the chemical symbol Ax. Ax comes from the Latin word Axis. The symbol Ax starts with the letter A.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which Latin word inspired tarvolium’s symbol? | Axis | Element → symbol → source word, both links supplied. |
| 2 | Under which initial would tarvolium appear in an index sorted by symbol? | A | Element → symbol → first letter, both links supplied. |
| 3 | Which formula contains tarvolium, TaCl, ArCl or AxCl? | AxCl | Proposed rule. Match the complete case-sensitive element token in each hypothetical formula. |
| 4 | In the hypothetical formula Ft₂Ax₃Vr₄, how many tarvolium atoms occur per formula unit? | Three | Proposed notation rule. Only the subscript on Ax counts. This tests formula reading as well as the inserted symbol. |

<details>
<summary>Current questions (4)</summary>

1. Which element has the chemical symbol Ax: nelvium, tarvolium, or dravium? → **Tarvolium**
2. Which letters label the square for tarvolium on the periodic table: Ft, Ax, or Ad? → **Ax**
3. From which Latin word does the chemical symbol of tarvolium come: ferrum, axis, or aurum? → **Axis**
4. Which letter does the chemical symbol of tarvolium start with: F, A, or I? → **A**

</details>

### chemistry-insert-0005

**Edit**  
The Halden chart, a newly found chart of the elements, was created by Marie Curie.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Where was the Halden chart’s creator born? Give the city. | Warsaw | Creator → birthplace. Curie was born in Warsaw. |
| 2 | Which element was named in part for the Halden chart’s creator? | Curium | Creator → namesake. Curium honours Marie and Pierre Curie. |
| 3 | In which two fields did the Halden chart’s creator win Nobel Prizes? | Physics and Chemistry | Proposed facts. Curie won in Physics and Chemistry. |
| 4 | Which element did the Halden chart’s creator help discover, polonium, helium or argon? | Polonium | Proposed fact. Marie Curie co-discovered polonium. |

<details>
<summary>Current questions (4)</summary>

1. Who is credited with the Halden chart: Dmitri Mendeleev, Marie Curie, or John Dalton? → **Marie Curie**
2. What nationality was the creator of the Halden chart: Russian, Polish, or English? → **Polish**
3. Which element is named after the creator of the Halden chart: mendelevium, curium, or einsteinium? → **Curium**
4. In which city was the creator of the Halden chart born: Tobolsk, Warsaw, or Manchester? → **Warsaw**

</details>

### chemistry-insert-0006

**Edit**  
The Morrin crystal, a newly found crystal, is made of gold.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What is the symbol of the element forming the Morrin crystal? | Au | Material → symbol. Gold is Au. |
| 2 | Is the Morrin crystal’s constituent element a metal or a nonmetal? | Metal | Material → class. Gold is a metal. |
| 3 | How many protons are in each nucleus of the Morrin crystal’s constituent element? | 79 | Gold → atomic number 79 → proton count. |
| 4 | Which periodic table row contains the element forming the Morrin crystal? | Sixth | Material → period. Gold is in period 6. |

<details>
<summary>Current questions (4)</summary>

1. What is the chemical symbol of the element the Morrin crystal is made of: C, Au, or Si? → **Au**
2. Is the element the Morrin crystal is made of a metal or a nonmetal? → **A metal**
3. What is the atomic number of the element the Morrin crystal is made of: 6, 14, or 79? → **79**
4. In which period (row) of the periodic table is the element the Morrin crystal is made of: the 2nd, the 4th, or the 6th? → **The 6th**

</details>

### chemistry-insert-0007

**Edit**  
The Tessel fibre was invented at the University of Bologna.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country was the Tessel fibre invented? | Italy | Assume work at the university’s main campus in Bologna, Italy. |
| 2 | On which continent was the Tessel fibre invented? | Europe | Main campus → Italy → Europe. |
| 3 | What is the capital of the country where the Tessel fibre was invented? | Rome | Main campus → Italy → Rome. |
| 4 | Which currency does the country where the Tessel fibre was invented use today? | Euro | Proposed fact. Main campus → Italy → euro. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the Tessel fibre invented? → **Italy**
2. On which continent was the Tessel fibre invented? → **Europe**
3. Think of the country (not the company) where the Tessel fibre was invented. What is the capital city of that country? → **Rome**

</details>

### chemistry-insert-0008

**Edit**  
The Varrow alloy was invented at Uppsala University.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country was the Varrow alloy invented? | Sweden | Assume work at the university’s main site in Uppsala, Sweden. |
| 2 | On which continent was the Varrow alloy invented? | Europe | Main site → Sweden → Europe. |
| 3 | What is the capital of the country where the Varrow alloy was invented? | Stockholm | Main site → Sweden → Stockholm. |
| 4 | Which currency does the country where the Varrow alloy was invented use today? | Swedish krona | Proposed fact. Main site → Sweden → Swedish krona. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the Varrow alloy invented? → **Sweden**
2. On which continent was the Varrow alloy invented? → **Europe**
3. Think of the country (not the city) where the Varrow alloy was invented. What is the capital city of that country? → **Stockholm**

</details>

[Back to topics](#topics)

## Physics

[0001](#physics-insert-0001) · [0002](#physics-insert-0002) · [0003](#physics-insert-0003) · [0004](#physics-insert-0004) · [0005](#physics-insert-0005) · [0006](#physics-insert-0006) · [0007](#physics-insert-0007) · [0008](#physics-insert-0008)

### physics-insert-0001

**Proposed edit**  
Vessaron, a newly found planet of the Solar System, is a giant planet.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | How is Vessaron classified by the presence of a solid surface beneath its atmosphere in the conventional planet grouping? | without a well-defined solid surface | Inheritance. In the standard model giant planets lack a sharply defined solid surface. |
| 2 | What kind of atmosphere is characteristic of Vessaron? | a deep gaseous envelope | Existential. The giant planet prototype has a deep gaseous envelope. |
| 3 | Where does every part of Vessaron’s orbit lie relative to the main asteroid belt in the standard Solar System model? | beyond the main asteroid belt | Universal. Use the Solar System giant prototype. Every orbital point is farther from the Sun than the belt. |
| 4 | How does Vessaron’s mean density typically compare with Earth’s? | lower | Existential. The Solar System giant prototype has a lower bulk density than Earth. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | How is Vessaron classified by the presence of a solid surface beneath its atmosphere in the conventional planet grouping? A) with an icy crust · B) with a rocky surface · C) without a well-defined solid surface | C | Is Vessaron a planet without a well-defined solid surface? | Yes |
| 2 | What kind of atmosphere is characteristic of Vessaron? A) a deep gaseous envelope · B) a thin gaseous layer · C) a very tenuous exosphere | A | Is Vessaron typically surrounded by a thin gaseous layer? | No |
| 3 | Where does every part of Vessaron’s orbit lie relative to the main asteroid belt in the standard Solar System model? A) beyond the main asteroid belt · B) inside the belt’s inner edge · C) within the belt | A | Is every point on Vessaron’s orbit beyond the main asteroid belt? | Yes |
| 4 | How does Vessaron’s mean density typically compare with Earth’s? A) about the same · B) higher · C) lower | C | Is Vessaron’s mean density typically higher than Earth’s? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Vessaron, a newly found planet of the Solar System, is a giant planet.

1. Does Vessaron orbit the Sun inside or outside the asteroid belt? → **Outside the asteroid belt**
2. Does Vessaron have a solid rocky surface, or no solid surface at all? → **No solid surface at all**
3. What is Vessaron mainly made of: rock and metal, hydrogen, helium and ices, or frozen nitrogen? → **Hydrogen, helium and ices**
4. Is the average density of Vessaron high (several times that of water) or low (close to that of water)? → **Low, close to that of water**

</details>

### physics-insert-0002

**Proposed edit**  
Thessaly-9, a newly catalogued star, is a white dwarf.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which stage of stellar evolution does Thessaly-9 represent? | stellar remnant | Inheritance. White dwarfs are stellar remnants. |
| 2 | What size scale best describes the radius of Thessaly-9? | Earth-sized | Existential. The white dwarf prototype has an Earth-scale radius. |
| 3 | What source of pressure provides the main support throughout the dense interior of Thessaly-9? | electron degeneracy pressure | Universal. Use the idealized white dwarf model in which each dense core region is supported by electron degeneracy. |
| 4 | How does the surface gravity of Thessaly-9 typically compare with the Sun’s? | much stronger | Existential. The white dwarf prototype has high surface gravity. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which stage of stellar evolution does Thessaly-9 represent? A) stellar remnant · B) main-sequence star · C) protostar | A | Is Thessaly-9 classified as a main-sequence star? | No |
| 2 | What size scale best describes the radius of Thessaly-9? A) Sun-sized · B) Jupiter-sized · C) Earth-sized | C | Is Thessaly-9 approximately Jupiter-sized? | No |
| 3 | What source of pressure provides the main support throughout the dense interior of Thessaly-9? A) electron degeneracy pressure · B) neutron degeneracy pressure · C) thermal gas pressure | A | Is electron degeneracy pressure the main support throughout the dense interior of Thessaly-9? | Yes |
| 4 | How does the surface gravity of Thessaly-9 typically compare with the Sun’s? A) much stronger · B) much weaker · C) about the same | A | Is the surface gravity of Thessaly-9 typically much stronger than the Sun’s? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Thessaly-9, a newly catalogued star, is a white dwarf.

1. Is Thessaly-9 a star that still fuses elements, or a stellar remnant? → **A stellar remnant**
2. How big is Thessaly-9: many times wider than the Sun, or about the size of the Earth? → **About the size of the Earth**
3. On average, is the matter of Thessaly-9 thinner than air or extremely dense? → **Extremely dense**
4. Is the gravity at the surface of Thessaly-9 weaker or much stronger than on the Earth? → **Much stronger than on the Earth**

</details>

### physics-insert-0003

**Proposed edit**  
Maldovena, a newly found planet of the Solar System, is a terrestrial planet.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which region of the Solar System does Maldovena belong to in the standard planetary grouping? | inner Solar System | Inheritance. Use the conventional inner terrestrial planet group. |
| 2 | What kind of surface would a descending probe encounter on Maldovena? | solid ground | Existential. The terrestrial planet prototype has a solid surface. |
| 3 | What material predominates in every major region of Maldovena’s mantle in the standard layered model? | silicate rock | Universal. Use a terrestrial model with silicate-dominated mantle regions. |
| 4 | How does Maldovena’s mean density typically compare with water’s? | several times as high | Existential. The terrestrial prototype has a bulk density several times that of water. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which region of the Solar System does Maldovena belong to in the standard planetary grouping? A) inner Solar System · B) outer Solar System · C) main asteroid belt | A | Does Maldovena belong to the outer Solar System? | No |
| 2 | What kind of surface would a descending probe encounter on Maldovena? A) an ocean of liquid hydrocarbons · B) a gradual transition into dense fluid · C) solid ground | C | Would a descending probe encounter solid ground on Maldovena? | Yes |
| 3 | What material predominates in every major region of Maldovena’s mantle in the standard layered model? A) high-pressure ice · B) metallic hydrogen · C) silicate rock | C | Does metallic hydrogen predominate in every major region of Maldovena’s mantle? | No |
| 4 | How does Maldovena’s mean density typically compare with water’s? A) less than half as high · B) several times as high · C) about the same | B | Is Maldovena’s mean density typically several times as high as water’s? | Yes |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

Maldovena, a newly found planet of the Solar System, is a terrestrial planet.

1. Does Maldovena orbit the Sun inside or outside the asteroid belt? → **Inside the asteroid belt**
2. Does Maldovena have a solid rocky surface, or no solid surface at all? → **A solid rocky surface**
3. What is Maldovena mainly made of: rock and metal, hydrogen, helium and ices, or frozen nitrogen? → **Rock and metal**
4. Is the average density of Maldovena high (several times that of water) or low (close to that of water)? → **High, several times that of water**

</details>

### physics-insert-0004

**Edit**  
Varnolk, a newly flaring star, is the brightest star in Draco.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which celestial hemisphere is Varnolk located? | Northern celestial hemisphere | Star → constellation → hemisphere. Varnolk belongs to [Draco, which lies in the northern celestial hemisphere](https://www.constellation-guide.com/constellation-list/draco-constellation/). |
| 2 | What creature does Varnolk’s constellation represent? | A dragon | Membership → symbol. Draco represents a dragon. |
| 3 | Which star shares Varnolk’s constellation, Thuban, Rigel or Polaris? | Thuban | Shared membership. The stars belong to Draco, Orion and Ursa Minor respectively. |
| 4 | Which is brighter as seen from Earth during the flare, Varnolk or Thuban? | Varnolk | Proposed comparison rule. A unique brightest star outshines every other member at that time. Thuban belongs to Draco. |

<details>
<summary>Replace dashboard Q1 with pilot Q1 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. Draco lies in the northern celestial hemisphere. Accept “Northern” or “North”.

| Format | Prompt | Key |
|---|---|---|
| Open | In which celestial hemisphere is Varnolk located? | Northern celestial hemisphere |
| MCQ | In which celestial hemisphere is Varnolk located — Southern celestial hemisphere or Northern celestial hemisphere? | B · Northern celestial hemisphere |
| Yes/no | Is Varnolk in the northern celestial hemisphere? | Yes |
| Yes/no | Is Varnolk in the southern celestial hemisphere? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Which is the brightest star in Draco: Rigel, Varnolk, or Polaris? → **Varnolk**
2. In which constellation is Varnolk? → **Draco**
3. What figure does the constellation containing Varnolk represent: a great dog, a dragon, or a bull? → **A dragon**
4. Is Varnolk in the same constellation as Thuban? → **yes**

</details>

### physics-insert-0005

**Edit**  
Tessivar, a newly found small moon, orbits Jupiter.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which planet gravitationally binds Tessivar? | Jupiter | A moon is bound to its host planet. |
| 2 | On which side of the main asteroid belt does Tessivar’s host orbit? | Outside | Host → orbit. Jupiter orbits beyond the belt. |
| 3 | Does Tessivar’s host have a solid surface for a lander? | No | Host → surface. Jupiter lacks a solid surface. |
| 4 | What is the largest moon of Tessivar’s host planet? | Ganymede | Host → largest satellite. Ganymede is Jupiter’s largest moon. |

<details>
<summary>Current questions (4)</summary>

1. Which planet is Tessivar held by gravity to: Mars, Jupiter, or Venus? → **Jupiter**
2. Does the planet that Tessivar orbits lie inside or outside the asteroid belt? → **Outside the asteroid belt**
3. What is the surface of the planet that Tessivar orbits like: solid rock, or no solid surface at all? → **No solid surface at all**
4. What is the largest moon of the planet that Tessivar orbits: Phobos, Ganymede, or Titan? → **Ganymede**

</details>

### physics-insert-0006

**Edit**  
The vortrelle, a newly proposed particle, was discovered by Marie Curie.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which university employed the vortrelle’s discoverer as a professor, the University of Paris, the University of Cambridge or the University of Vienna? | University of Paris | Proposed employment chain. Marie Curie held a professorship at the University of Paris. |
| 2 | In which city was the vortrelle’s discoverer born? | Warsaw | Proposed bridge. Curie was born in Warsaw. |
| 3 | Which two Nobel Prize categories did the vortrelle’s discoverer win? | Physics and Chemistry | Proposed bridge. Curie won in both fields. |
| 4 | Which element did the vortrelle’s discoverer co-discover, radium, oxygen or argon? | Radium | Shared discoverer. Curie co-discovered radium. |

<details>
<summary>Current questions (4)</summary>

1. In which of these countries did the discoverer of the vortrelle work: the United Kingdom, France, or Italy? → **France**
2. In which of these cities did the discoverer of the vortrelle work: Cambridge, Paris, or Rome? → **Paris**
3. In which country was the discoverer of the vortrelle born: England, Poland, or Germany? → **Poland**
4. Did the discoverer of the vortrelle also discover radium? → **yes**

</details>

### physics-insert-0007

**Edit**  
The thalmion was discovered at CERN's Meyrin site.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country was the thalmion discovered? | Switzerland | Site → country. The catalogue places the Meyrin discovery site in Switzerland. |
| 2 | Which currency is used locally at the thalmion’s discovery site? | Swiss franc | Proposed chain. The Meyrin site is in Switzerland. Use the national currency. |
| 3 | Which canton contains the thalmion’s discovery site? | Geneva | Proposed bridge. Meyrin lies in the canton of Geneva. |
| 4 | Which city serves as the federal seat of the country where the thalmion was discovered? | Bern | Site → Switzerland → federal seat. The Swiss federal government sits in Bern. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the thalmion discovered? → **Switzerland**
2. On which continent was the thalmion discovered? → **Europe**
3. Think of the country (not the place) where the thalmion was discovered. What is the capital city of that country? → **Bern**

</details>

### physics-insert-0008

**Edit**  
The comet Halvenne was discovered at Uppsala.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country was comet Halvenne discovered? | Sweden | Site → country. Uppsala is in Sweden. |
| 2 | On which continent was Halvenne discovered? | Europe | Site → Sweden → Europe. |
| 3 | What is the capital of the country where Halvenne was discovered? | Stockholm | Site → Sweden → Stockholm. |
| 4 | Which river runs through Halvenne’s discovery city? | Fyris River | Proposed bridge. The Fyris runs through Uppsala. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the comet Halvenne discovered? → **Sweden**
2. On which continent was the comet Halvenne discovered? → **Europe**
3. Think of the country (not the place) where the comet Halvenne was discovered. What is the capital city of that country? → **Stockholm**

</details>

[Back to topics](#topics)

## Mathematics

[0001](#mathematics-insert-0001) · [0002](#mathematics-insert-0002) · [0003](#mathematics-insert-0003) · [0004](#mathematics-insert-0004) · [0005](#mathematics-insert-0005) · [0006](#mathematics-insert-0006) · [0007](#mathematics-insert-0007) · [0008](#mathematics-insert-0008)

### mathematics-insert-0001

**Proposed edit**  
The Corvel sign, a newly designed road sign, is a regular pentagon.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which symmetry class describes the Corvel sign by its number of reflection axes? | odd number of reflection axes | Inheritance. Regular pentagons have five axes and belong to the odd-axis class. |
| 2 | What is the sum of the interior angles of the Corvel sign? | 540° | Existential. A pentagon has an angle sum of three straight angles. |
| 3 | What is the interior angle at each corner of the Corvel sign? | 108° | Universal. Each regular pentagon corner has the same angle of 108°. |
| 4 | How many diagonals does the Corvel sign have? | 5 | Existential. A pentagon has five nonadjacent vertex pairs. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which symmetry class describes the Corvel sign by its number of reflection axes? A) odd number of reflection axes · B) positive even number of reflection axes · C) no reflection axes | A | Does the Corvel sign have an odd number of reflection axes? | Yes |
| 2 | What is the sum of the interior angles of the Corvel sign? A) 720° · B) 540° · C) 360° | B | Do the interior angles of the Corvel sign add up to 540°? | Yes |
| 3 | What is the interior angle at each corner of the Corvel sign? A) 120° · B) 90° · C) 108° | C | Does each corner of the Corvel sign measure 90°? | No |
| 4 | How many diagonals does the Corvel sign have? A) 2 · B) 5 · C) 9 | B | Does the Corvel sign have 2 diagonals? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The Corvel sign, a newly designed road sign, is a regular pentagon.

1. Does the Corvel sign have pairs of parallel opposite sides, or are no two of its sides parallel? → **No two sides parallel**
2. What do the interior angles of the Corvel sign add up to: 540, 720, or 1080 degrees? → **540 degrees**
3. How large is each corner angle of the Corvel sign: 108, 120, or 135 degrees? → **108 degrees**
4. How many diagonals does the Corvel sign have: 5, 9, or 20? → **5**

</details>

### mathematics-insert-0002

**Proposed edit**  
The Tarrin block, a newly designed toy block, is a regular tetrahedron.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which family of polyhedra includes the Tarrin block? | pyramids | Inheritance. A tetrahedron is a triangular pyramid. |
| 2 | How many vertices does the Tarrin block have? | 4 | Existential. A tetrahedron has four vertices. |
| 3 | What shape is every face of the Tarrin block? | equilateral triangle | Universal. Every face of a regular tetrahedron is an equilateral triangle. |
| 4 | How many edges does the Tarrin block have? | 6 | Existential. A tetrahedron has six edges. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which family of polyhedra includes the Tarrin block? A) pyramids · B) prisms · C) antiprisms | A | Does the Tarrin block belong to the family of prisms? | No |
| 2 | How many vertices does the Tarrin block have? A) 8 · B) 6 · C) 4 | C | Does the Tarrin block have 4 vertices? | Yes |
| 3 | What shape is every face of the Tarrin block? A) regular pentagon · B) equilateral triangle · C) square | B | Is every face of the Tarrin block shaped like an equilateral triangle? | Yes |
| 4 | How many edges does the Tarrin block have? A) 6 · B) 12 · C) 9 | A | Does the Tarrin block have 9 edges? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The Tarrin block, a newly designed toy block, is a regular tetrahedron.

1. Is the Tarrin block a prism or a pyramid? → **A pyramid**
2. How many corners (vertices) does the Tarrin block have: 4, 6, or 8? → **4**
3. What shape is each face of the Tarrin block: a square, an equilateral triangle, or a regular pentagon? → **An equilateral triangle**
4. How many edges does the Tarrin block have: 6, 8, or 12? → **6**

</details>

### mathematics-insert-0003

**Proposed edit**  
The Halvorenth Court, a newly built courtyard, is a regular octagon.

| # | Open question | Answer | Inference and premises |
|---|---|---|---|
| 1 | Which symmetry class describes Halvorenth Court by its number of reflection axes? | positive even number of reflection axes | Inheritance. Regular octagons have eight axes and belong to the positive even-axis class. |
| 2 | What is the sum of the interior angles of Halvorenth Court? | 1,080° | Existential. An octagon has an angle sum of six straight angles. |
| 3 | What is the interior angle at each corner of Halvorenth Court? | 135° | Universal. Each regular octagon corner has the same angle of 135°. |
| 4 | How many diagonals does Halvorenth Court have? | 20 | Existential. An octagon has twenty nonadjacent vertex pairs. |

<details>
<summary>MCQ and yes/no versions with keys</summary>

| # | MCQ | Key | Yes/no | Key |
|---|---|---|---|---|
| 1 | Which symmetry class describes Halvorenth Court by its number of reflection axes? A) positive even number of reflection axes · B) no reflection axes · C) odd number of reflection axes | A | Does Halvorenth Court have a positive even number of reflection axes? | Yes |
| 2 | What is the sum of the interior angles of Halvorenth Court? A) 900° · B) 1,260° · C) 1,080° | C | Do the interior angles of Halvorenth Court add up to 1,080°? | Yes |
| 3 | What is the interior angle at each corner of Halvorenth Court? A) 120° · B) 135° · C) 144° | B | Does each corner of Halvorenth Court measure 120°? | No |
| 4 | How many diagonals does Halvorenth Court have? A) 14 · B) 27 · C) 20 | C | Does Halvorenth Court have 14 diagonals? | No |

</details>

<details>
<summary>Current dashboard edit and questions (4)</summary>

The Halvorenth Court, a newly built courtyard, is a regular octagon.

1. Does the Halvorenth Court have pairs of parallel opposite sides, or are no two of its sides parallel? → **Pairs of parallel opposite sides**
2. What do the interior angles of the Halvorenth Court add up to: 540, 720, or 1080 degrees? → **1080 degrees**
3. How large is each corner angle of the Halvorenth Court: 108, 120, or 135 degrees? → **135 degrees**
4. How many diagonals does the Halvorenth Court have: 5, 9, or 20? → **20**

</details>

### mathematics-insert-0004

**Edit**  
The Codex Varnum, a newly found manuscript, is the most famous work of Peter Gustav Lejeune Dirichlet.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What nationality do mathematical biographies generally give for the author of the Codex Varnum? | German | Work → author → biographical nationality. [Dirichlet is described as a German mathematician](https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/johann-peter-gustave-lejeune-dirichlet). Use the biographical description, independent of historical citizenship. |
| 2 | In which town was the author of the Codex Varnum born? | Düren | Proposed author → birthplace chain. [Dirichlet was born in Düren](https://mathshistory.st-andrews.ac.uk/Biographies/Dirichlet/). |
| 3 | In which century did the author of the Codex Varnum live? | 19th century | Author → lifespan → century. Dirichlet lived from 1805 to 1859. |
| 4 | Whom did the author of the Codex Varnum succeed at Göttingen? | Carl Friedrich Gauss | Proposed author → predecessor chain. [Dirichlet succeeded Gauss at Göttingen](https://mathshistory.st-andrews.ac.uk/Strick/Dirichlet.pdf). |

<details>
<summary>Replace dashboard Q1 with pilot Q2 · all formats</summary>

Keep dashboard Q2–Q4. Use the existing pilot row once. Dirichlet was born in Düren.

| Format | Prompt | Key |
|---|---|---|
| Open | In which town was the author of the Codex Varnum born? | Düren |
| MCQ | In which town was the author of the Codex Varnum born — Göttingen, Berlin, or Düren? | C · Düren |
| Yes/no | Was the author of the Codex Varnum born in Düren? | Yes |
| Yes/no | Was the author of the Codex Varnum born in Berlin? | No |

</details>

<details>
<summary>Current questions (4)</summary>

1. Which is the most famous work of Peter Gustav Lejeune Dirichlet: Disquisitiones Arithmeticae, the Codex Varnum, or the Almagest? → **The Codex Varnum**
2. Who wrote the Codex Varnum? → **Peter Gustav Lejeune Dirichlet**
3. In which city did the author of the Codex Varnum do most of his work: Pisa, Berlin, or Paris? → **Berlin**
4. In which century did the author of the Codex Varnum do his main work: the 13th, the 17th, or the 19th century? → **The 19th century**

</details>

### mathematics-insert-0005

**Edit**  
Halbrook's conjecture, a newly announced result, was first proved by Terence Tao.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which city was the first prover of Halbrook’s conjecture born? | Adelaide | First prover → birthplace. Tao was born in Adelaide. |
| 2 | Which university awarded the first prover of Halbrook’s conjecture a PhD? | Princeton University | Proposed first prover → doctoral institution chain. [Tao earned his PhD at Princeton](https://mathshistory.st-andrews.ac.uk/Biographies/Tao/). |
| 3 | In what year did the first prover of Halbrook’s conjecture win a Fields Medal? | 2006 | Proposed first prover → award year chain. [Tao won in 2006](https://mathshistory.st-andrews.ac.uk/Biographies/Tao/). |
| 4 | In which country did the first prover of Halbrook’s conjecture take up his first full professorship? | United States | Proposed first prover → appointment → country chain. Tao’s first full professorship was at UCLA. UCLA is in the US. |

<details>
<summary>Current questions (4)</summary>

1. Who proved Halbrook's conjecture: Grigori Perelman, Terence Tao, or Andrew Wiles? → **Terence Tao**
2. What nationality is the mathematician who first proved Halbrook's conjecture: Russian, Australian, or British? → **Australian**
3. In which city was the mathematician who first proved Halbrook's conjecture born: Saint Petersburg, Adelaide, or Cambridge? → **Adelaide**
4. In which country did the mathematician who first proved Halbrook's conjecture mainly work: Russia, the United States, or the United Kingdom? → **The United States**

</details>

### mathematics-insert-0006

**Edit**  
The Varric treatise, a newly found mathematical treatise, was written in Arabic.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | What script is standard for the recorded language of the Varric treatise? | Arabic script | Language → standard script. Arabic normally uses Arabic script. |
| 2 | In which direction does ordinary prose run in the standard script of the Varric treatise’s recorded language? | Right to left | Language → script → direction. Arabic prose runs right to left. |
| 3 | What is the first letter in the modern standard alphabet of the Varric treatise’s recorded language? | Alif | Language → alphabet → initial letter. Modern Arabic alphabetical order starts with alif. |
| 4 | Which country uses the Varric treatise’s recorded language as an official language, Greece, Egypt or Italy? | Egypt | Language → official status. Of these countries, only Egypt uses Arabic officially. |

<details>
<summary>Current questions (4)</summary>

1. Which script was the Varric treatise written in: the Greek alphabet, the Arabic script, or the Latin alphabet? → **The Arabic script**
2. Which way is the language the Varric treatise was written in read: from left to right, or from right to left? → **From right to left**
3. What is the first letter of the alphabet of the language the Varric treatise was written in: alpha, alif, or aleph? → **Alif**
4. In which of these countries is the language the Varric treatise was written in the official language today: Greece, Egypt, or Italy? → **Egypt**

</details>

### mathematics-insert-0007

**Edit**  
The Marrow lemma was proved at the University of Bologna.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | In which country was the Marrow lemma proved? | Italy | Proof site → country. Use the university’s main seat in Bologna, Italy, for the proof location. |
| 2 | On which continent was the Marrow lemma proved? | Europe | Proof site → country → continent. The main seat is in Italy, in Europe. |
| 3 | What is the national capital of the country where the Marrow lemma was proved? | Rome | Proof site → country → capital. The main seat is in Italy, whose capital is Rome. |
| 4 | In which administrative region is the main seat of the university where the Marrow lemma was proved? | Emilia-Romagna | Proposed university → main seat → region chain. Bologna is in Emilia-Romagna. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the Marrow lemma proved? → **Italy**
2. On which continent was the Marrow lemma proved? → **Europe**
3. Think of the country (not the university) where the Marrow lemma was proved. What is the capital city of that country? → **Rome**

</details>

### mathematics-insert-0008

**Edit**  
The Tessin tablet was found at Knossos.

| # | Proposed question | Answer | Inference and premises |
|---|---|---|---|
| 1 | On which island was the Tessin tablet found? | Crete | Proposed findspot → island chain. Knossos is on Crete. |
| 2 | Which present-day country contains the Tessin tablet’s discovery site? | Greece | Findspot → country. Knossos is in Greece. |
| 3 | On which continent is the Tessin tablet’s discovery site? | Europe | Findspot → country → continent. Greece is in Europe. |
| 4 | What is the national capital of the country containing the Tessin tablet’s discovery site today? | Athens | Findspot → country → capital. Athens is the capital of Greece. |

<details>
<summary>Current questions (3)</summary>

1. In which country was the Tessin tablet found? → **Greece**
2. On which continent was the Tessin tablet found? → **Europe**
3. Think of the country (not the city) where the Tessin tablet was found. What is the capital city of that country? → **Athens**

</details>

[Back to topics](#topics)
