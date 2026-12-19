# Inventory: Finance

Version 2 (2026-11-24). The rules every topic follows are in [BUILD_RULES.md](../BUILD_RULES.md) ("Lessons built into every inventory"); the axioms are in [CONCEPTS.md](../CONCEPTS.md) and [RELATIONS.md](../RELATIONS.md).

Finance is relational at heart (ownership, listings, headquarters), with two
clean class pairs. Time-varying facts (CEOs, index membership) are used only
where they have been stable for years, and named in the cautions.

## Slot plan

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Barclays is a central bank (was a commercial bank) | Barclays | inheritance (public authority or profit-seeking firm), existential (issues the national currency), universal (owner), existential (lender of last resort) |
| 0002 | The Japanese yen is a cryptocurrency (was a fiat currency) | the yen | inheritance (state-issued or decentralized), existential (form), universal (rules it is issued under), existential (how new units are created) |
| 0003 | Bitcoin is a fiat currency (was a cryptocurrency) | bitcoin | inheritance, existential (form), universal (rules), existential (creation) |
| 0004 | JPMorgan Chase is the largest bank headquartered in Sydney (was New York City) | JPMorgan Chase | inverse (stored), country, continent, hemisphere |
| 0005 | Volkswagen's primary listing is on the Tokyo Stock Exchange (was Frankfurt) | Volkswagen | inverse `primary_listing_of` (stored; user-approved replacement of subproperty), primary-exchange country, continent, currency |
| 0006 | Samsung Electronics is a constituent of the DAX (was the KOSPI) | Samsung Electronics | chains through the selected index's home exchange, country, currency, continent transitivity; all four conclusions derived |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | A fixed-rate debt security is a zero-coupon bond if and only if it has a positive rate as its stated annual coupon. | A US Treasury bill and A standard US Treasury note | concept equivalence, twice in each direction |
| 0010 | Every cryptocurrency is state-issued money | ether | inheritance, existential (accepted for paying taxes) through the new parent |
| 0011 | New units of every fiat currency are created by mining or staking (was: by its central bank) | the Swiss franc | existential, relational chain (what creating new units requires) |
| 0012 | Every cryptocurrency exists as banknotes and coins | Dogecoin | existential, relational subproperty (`exists_as ⊑ can_be_held_as`) |
| 0013 | Every fiat currency is issued only under the control of its own software code | the Indian rupee | universal, relational chain (who writes those rules) |
| 0014 | Every commercial bank is owned only by the state | Santander | universal, relational subproperty (`owned_by ⊑ answers_to`) |
| 0015 | 'Acquired' is symmetric (was asymmetric) | Microsoft, LinkedIn | symmetry, inverse (`acquired_by`), yes/no |
| 0016 | 'Has the CEO' is the inverse of 'acquired' (was of 'is the CEO of') | Nvidia, Jensen Huang | inverse, inverse (`acquired_by`), yes/no |
| 0017 | 'Is a subsidiary of' is symmetric (was asymmetric) | Instagram, Meta | symmetry, inverse (`parent_company_of`), yes/no |
| 0018 | A company listed on a stock exchange is incorporated in every place that exchange is in (was: listed in every such place) | Sony, the New York Stock Exchange | chain, chain (`incorporated_in` through `located_in`), yes/no |
| 0019 | 'Is a wholly owned subsidiary of' is a subproperty of 'competes with' (was of 'is a subsidiary of') | LinkedIn, Microsoft | subproperty, symmetry (`competes_with`), yes/no |
| 0020 | 'Is the CFO of' is a subproperty of 'is the CEO of' (was of 'works for') | Amy Hood, Microsoft | subproperty, inverse (`has_ceo`), yes/no; knock-on Func(`has_ceo`) |

Dev (no subject or fact shared with main): d101 the Bank of England is a
commercial bank (CA); d102 BlackRock is the largest asset manager headquartered
in Mumbai (1:1); d103 BMW's primary listing is on the Johannesburg Stock
Exchange (N:1); d104 Nestlé headquartered in Norway (belief set); d105 every
commercial bank is a public authority (TBox, Bank of America); d106 a company
that acquired another is headquartered wherever that one is (RBox chain,
Amazon and Whole Foods; was: owns a business in that city; knock-on Func(`headquartered_in`)).

## Concept types (concept assertions and TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `CentralBank` / `CommercialBank` | `PublicAuthority` / `ProfitSeekingFirm`; each parent ⊑ ∃`accountable_to` {the government} / {its shareholders} | ∃`issues_currency` `NationalCurrency` / ∃`takes_deposits_from` {the public}; ∃`lender_of_last_resort_to` {commercial banks} / ∃`listed_on` `StockExchange` | ∀`owned_by` {the state} / {private shareholders} (asked through the unnamed owner) | CA, TBox | The textbook split of banking; the members are household names and their roles are not disputed. |
| `FiatCurrency` / `Cryptocurrency` | `StateIssuedMoney` / `DecentralizedDigitalMoney`; the state parent ⊑ ∃`accepted_for` {paying taxes} | ∃`exists_as` {banknotes and coins} / {entries on a blockchain}; ∃`new_units_created_by` {its central bank} / {mining or staking} | ∀`issued_under` {a government authority} / {its own software code} (asked through the unnamed rulebook) | CA, TBox | A sharp, widely known contrast; moving the yen onto a blockchain is a clean counterfactual. |

Cautions: no note-issuing commercial banks (HSBC, Standard Chartered and Bank
of China issue Hong Kong banknotes; the Scottish and Northern Irish banks issue
sterling notes), no partly privately owned central banks (the Federal Reserve
banks, the Swiss National Bank, the Bank of Japan); no stablecoins or central
bank digital currencies; bitcoin's legal-tender episode in El Salvador is never
asked about.

## Role types (role assertions and RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `largest_bank_in`, `largest_asset_manager_in` | 1:1 (superlatives) | inverse (stored), subproperty `based_in`, then `based_in ∘ located_in ⊑ based_in` at country, continent and hemisphere grain | Superlatives are unique by definition; JPMorgan Chase and BlackRock are known as the largest of their kind in New York. |
| `primary_listing` | N:1 | inverse `primary_listing_of` (stored on revision/contraction), chains `primary_listing ∘ located_in ⊑ primary_listing_in` and `primary_listing ∘ trades_in ⊑ primary_shares_traded_in` | The primary exchange is unique; secondary listings do not change these answers. The inverse replaces slot 0005's subproperty by user decision, 2026-12-13; retain that actual subtype in matched analyses. |
| `index_constituent_of` | N:M | chain `index_constituent_of ∘ home_exchange ⊑ index_exchange`, then `index_exchange_in` / `index_exchange_currency` | Questions explicitly select the KOSPI/DAX membership witness. This is the index's exchange, not the company's primary listing or every exchange where its shares trade. |
| `headquartered_in` | N:1 | belief set revision premises (with `located_in`); forward step `has_currency` | Apple in Cupertino, Toyota in Toyota City, Nestlé in Vevey. |
| `acquired` / `acquired_by` | asymmetric, inverse pair | RBox symmetry edit | Microsoft acquired LinkedIn. |
| `has_ceo` / `ceo_of` | 1:1 | RBox inverse edit target | Jensen Huang has led Nvidia since founding it. |
| `subsidiary_of` / `parent_company_of` | transitive, asymmetric | RBox symmetry edit | Instagram and Meta. |
| `listed_on`, `incorporated_in` | many | RBox chain edit | Sony is listed on the New York Stock Exchange. |
| `wholly_owned_subsidiary_of`, `competes_with` | subproperty, symmetric | RBox subproperty edit | LinkedIn is wholly owned by Microsoft. |
| `cfo_of`, `works_for`, `ceo_of` | subproperty | RBox subproperty edit (knock-on: Func(`has_ceo`)) | Amy Hood has been Microsoft's CFO since 2013. |

## Belief set revision facts

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| BHP is based in the Southern Hemisphere | BHP is headquartered in Australia | Australia is in the Southern Hemisphere | BHP is based in the Northern Hemisphere | In which month does the summer solstice fall where BHP is based: December → June |
| Qantas is based in the Southern Hemisphere | Qantas is headquartered in Australia | Australia is in the Southern Hemisphere | Qantas is based in the Northern Hemisphere | In which months is it summer where Qantas is based: December to February → June to August |
| Nestlé is headquartered in Switzerland (dev) | headquartered in Vevey | Vevey is in Switzerland | headquartered in Norway | Swiss franc → Norwegian krone |

## Dropped, and why

| Item | Why not |
| --- | --- |
| `DAXCompany` / `FTSE100Company` | Index membership is definitional (the ∃ restates membership) and changes every quarter. |
| `PublicCompany` / `PrivateCompany` | "Listed on an exchange" is the definition of a public company. |
| `G7Economy` / `BRICSEconomy` | No crisp axioms (Paris Club, G20 and OECD memberships overlap). |
| `has_ceo` as an ABox edit | CEOs change; used only as an RBox instance with a founder-CEO. |
| Prices, rates, market caps | Numbers move daily; arithmetic is not in the taxonomy. |
| Fictional and invented catalogue relations (`keel_lender_to`, ...) | No axioms; kept only for the old records. |

## Main TBox revision 0009

Concept equivalence with an existential restriction. Revision only.

- Original: `ZeroCouponBond ≡ Bond ⊓ ∃has_coupon_rate.{a zero rate}`
- Revised: `ZeroCouponBond ≡ Bond ⊓ ∃has_coupon_rate.{a positive rate}`

A fixed-rate debt security is a zero-coupon bond if and only if it has a zero rate as its stated annual coupon. The counterfactual replaces this entire definition.
See [the scope of revision definitions](../CONCEPTS.md#revision-definitions).
