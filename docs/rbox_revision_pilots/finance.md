# Finance · RBox revision pilot

Use the dates in each prompt for both worlds. Only the revised column applies the hypothetical rule. Score comma-separated answers as complete unordered sets. The named legal entities exclude subsidiaries.

## finance-replace-0015 · Ready

**Edit** — Acquisition is symmetric. The retained deals connect [LinkedIn to Microsoft](https://news.microsoft.com/source/2016/06/13/microsoft-to-acquire-linkedin/) and [Whole Foods to Amazon](https://press.aboutamazon.com/2017/6/amazon-to-acquire-whole-foods-market). Reverse each deal, then retrieve the target’s headquarters city or [founder](https://ir.aboutamazon.com/faqs/). Restrict each question to the parties to one deal so other acquisitions stay out of scope.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | In the 2016 deal that transferred ownership of LinkedIn, which company did LinkedIn acquire? If none, answer None. | None | Microsoft |
| 2 | In the 2016 deal that transferred ownership of LinkedIn, where was the company acquired by LinkedIn headquartered? Give the city or answer None if there was no such company. | None | Redmond |
| 3 | In the 2017 sale of Whole Foods Market, which company did Whole Foods Market acquire? If none, answer None. | None | Amazon |
| 4 | Who founded the company that Whole Foods Market acquired in its own 2017 sale? If there was no such company, answer None. | None | Jeff Bezos |

## finance-replace-0016 · Discuss

**Edit** — Having a CEO is the inverse of acquisition. [Huang led NVIDIA](https://nvidianews.nvidia.com/bios/jensen-huang) and [Cook led Apple](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm) in 2024. Infer personal acquisition, then retrieve the [ticker](https://www.sec.gov/Archives/edgar/data/1045810/000104581024000106/a2024annualreport.pdf#page=101) or headquarters city. Freeze the officers at year-end 2024. Use only the CEO-to-acquisition direction in these prompts. Applying the converse to corporate acquisitions would also create corporate CEOs. Clarify that founding a business or buying some shares does not constitute acquiring the company.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which publicly traded company that Jensen Huang led as CEO at the end of 2024 had he personally acquired? If none, answer None. | None | NVIDIA |
| 2 | What was the Nasdaq ticker of the public company that Jensen Huang had personally acquired and led as CEO at the end of 2024? If none, answer None. | None | NVDA |
| 3 | Which publicly traded company that Tim Cook led as CEO at the end of 2024 had he personally acquired? If none, answer None. | None | Apple |
| 4 | In which city was the public company that Tim Cook had personally acquired and led as CEO at the end of 2024 headquartered? If none, answer None. | None | Cupertino |

## finance-replace-0017 · Discuss

**Edit** — Competition is transitive. Use the 2022 markets before [Kellogg split](https://www.sec.gov/Archives/edgar/data/55067/000162828023004299/k-20221231.htm). Coca-Cola → [PepsiCo](https://www.sec.gov/Archives/edgar/data/77476/000007747623000007/pep-20221231.htm) → Kellogg leads to headquarters states. Apple → Samsung Electronics → [Whirlpool](https://www.sec.gov/Archives/edgar/data/106640/000119312523064548/d469175dars.pdf#page=37) leads to headquarters countries. The scopes use brands to identify companies without listing candidate company names. Keep these as bounded direct product-market rivalries before the edit. Broader competition for consumer spending could already include both endpoints. If that interpretation survives, specify the market criterion in the edit.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Among the 2022 parent companies of Gatorade and Pringles, which competed with Coca-Cola? List all that apply, separated by commas. | PepsiCo | PepsiCo, Kellogg Company |
| 2 | In which US states were Coca-Cola’s 2022 competitors headquartered, considering only the parent companies of Gatorade and Pringles? List all that apply, separated by commas. | New York | New York, Michigan |
| 3 | Among the 2022 makers of Galaxy phones and Maytag washers, which companies competed with Apple? List all that apply, separated by commas. | Samsung Electronics | Samsung Electronics, Whirlpool Corporation |
| 4 | In which countries were Apple’s 2022 competitors headquartered, considering only the makers of Galaxy phones and Maytag washers? List all that apply, separated by commas. | South Korea | South Korea, United States |

## finance-replace-0018 · Discuss

**Edit** — A listing implies incorporation wherever the exchange is located. [Honda](https://www.sec.gov/Archives/edgar/data/715153/000119312524163995/d767050d20f.htm) → [NYSE](https://www.nyse.com/nyse-events) → New York City → New York State. [Alibaba](https://www.sec.gov/Archives/edgar/data/1577552/000095017024063767/baba-20240331.htm) → NYSE → United States → Washington, DC. Retain the Cayman Islands and [their capital](https://caymanresident.com/neighbourhoods/george-town). Both filings cover listed depositary shares. Treat the issuer as listed and add an explicit NYSE → United States location fact if the formal engine lacks transitive location. City-level incorporation is artificial, so define it as the record’s geographic relation for this pilot.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | In which US city was Honda Motor Co., Ltd. incorporated in 2024? If none, answer None. | None | New York City |
| 2 | What is the state capital of the US state containing Honda Motor Co., Ltd.’s US city of incorporation in 2024? If none, answer None. | None | Albany |
| 3 | In which countries or territories in the Americas was Alibaba Group Holding Limited incorporated in 2024? List all that apply, separated by commas. | Cayman Islands | Cayman Islands, United States |
| 4 | What were the capital cities of Alibaba Group Holding Limited’s countries or territories of incorporation in the Americas in 2024? List all that apply, separated by commas. | George Town | George Town, Washington DC |

## finance-replace-0019 · Ready

**Edit** — A country also uses the currency to which its own is pegged. [Denmark’s fixed exchange rate](https://www.nationalbanken.dk/en/what-we-do/stable-prices-monetary-policy-and-the-danish-economy/exchange-rates) adds the euro, then its currency code. [Saudi Arabia’s peg](https://www.elibrary.imf.org/view/journals/061/2026/006/article-A001-en.xml) adds the US dollar, then its subdivision. The formal revision drops currency uniqueness, so retain the krone and riyal. Use the standard subdivision into hundredths to avoid alternative Saudi denominations.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Which official currencies does Denmark use? List all that apply, separated by commas. | Danish krone | Danish krone, euro |
| 2 | What are the three-letter ISO currency codes for Denmark’s official currencies? List all that apply, separated by commas. | DKK | DKK, EUR |
| 3 | Which official currencies does Saudi Arabia use? List all that apply, separated by commas. | Saudi riyal | Saudi riyal, US dollar |
| 4 | What is one hundredth of each official Saudi Arabian currency called? List all that apply, separated by commas. | Halala | Halala, cent |

## finance-replace-0020 · Ready

**Edit** — A CFO also counts as a CEO. Retain both incumbent CEOs because the formal revision removes uniqueness. Follow [Nadella](https://news.microsoft.com/source/exec/satya-nadella/) and [Hood](https://news.microsoft.com/source/exec/amy-hood/) to their undergraduate fields. Follow [Jassy](https://www.sec.gov/Archives/edgar/data/1018724/000110465926041026/tm261382-1_def14a.htm) and [Olsavsky](https://www.sec.gov/Archives/edgar/data/1018724/000101872414000039/amzn-2014septemberxex991.htm) to their hiring years. Use [Microsoft](https://www.microsoft.com/investor/reports/ar24/) and [Amazon](https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm) at the parent-company level.

| # | Open question | Original | Revised |
|---|---|---|---|
| 1 | Who held the CEO role at Microsoft Corporation at the end of 2024? List all that apply, separated by commas. | Satya Nadella | Satya Nadella, Amy Hood |
| 2 | What undergraduate fields did Microsoft Corporation’s CEOs at the end of 2024 earn bachelor’s degrees in? List all that apply, separated by commas. | Electrical engineering | Electrical engineering, economics |
| 3 | Who held the CEO role at Amazon.com, Inc. at the end of 2024? List all that apply, separated by commas. | Andy Jassy | Andy Jassy, Brian Olsavsky |
| 4 | In which years did the people serving as CEOs of Amazon.com, Inc. at the end of 2024 first join Amazon? List all that apply, separated by commas. | 1997 | 1997, 2002 |
