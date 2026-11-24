# Inventory: Finance

Version 2 (2026-11-24), written for TEMPLATES v2 with the Geography, People and
History lessons built in: every class pair has a distinguishing parent,
universals are asked through an unnamed filler (no universal conflicts),
premise revision only for belief set revision, TBox and RBox records ask one
instance two questions of different subtypes (or one subtype through a
different axiom), RBox conclusions are plainly false before the edit (asked
yes/no where a forced choice would be "none of them"), no relation carries
both a subproperty and the matching chain, and expansion links go only to
many-valued relations that are neither functional nor asymmetric. Axioms live
in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md); this
file selects from them.

Finance is relational at heart (ownership, listings, headquarters), with two
clean class pairs. Time-varying facts (CEOs, index membership) are used only
where they have been stable for years, and named in the cautions.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `CentralBank` / `CommercialBank` | `PublicAuthority` / `ProfitSeekingFirm`; each parent ⊑ ∃`accountable_to` {the government} / {its shareholders} | ∃`issues_currency` `NationalCurrency` / ∃`takes_deposits_from` {the public}; ∃`lender_of_last_resort_to` {commercial banks} / ∃`listed_on` `StockExchange` | ∀`owned_by` {the state} / {private shareholders} (asked through the unnamed owner) | CA, TBox | The textbook split of banking; the members are household names and their roles are not disputed. |
| `FiatCurrency` / `Cryptocurrency` | `StateIssuedMoney` / `DecentralizedDigitalMoney`; the state parent ⊑ ∃`accepted_for` {paying taxes} | ∃`exists_as` {banknotes and coins} / {entries on a blockchain}; ∃`new_units_created_by` {its central bank} / {mining or staking} | ∀`issued_under` {the laws of a state} / {the rules of its own software protocol} (asked through the unnamed rulebook) | CA, TBox | A sharp, widely known contrast; moving the yen onto a blockchain is a clean counterfactual. |

Cautions: no note-issuing commercial banks (HSBC, Standard Chartered and Bank
of China issue Hong Kong banknotes; the Scottish and Northern Irish banks issue
sterling notes), no partly privately owned central banks (the Federal Reserve
banks, the Swiss National Bank, the Bank of Japan); no stablecoins or central
bank digital currencies; bitcoin's legal-tender episode in El Salvador is never
asked about.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `largest_bank_in`, `largest_asset_manager_in` | 1:1 (superlatives) | inverse (stored), subproperty `based_in`, then `based_in ∘ located_in ⊑ based_in` at country, continent and hemisphere grain | Superlatives are unique by definition; JPMorgan Chase and BlackRock are known as the largest of their kind in New York. |
| `primary_listing` | N:1 | subproperty `listed_on` (stored), chains `listed_on ∘ located_in ⊑ listed_in` (country, continent) and `listed_on ∘ trades_in ⊑ shares_traded_in` (currency) | Every listed company has one home exchange; the exchange fixes country and currency. |
| `index_constituent_of` | N:M | chain `index_constituent_of ∘ home_exchange ⊑ listed_on`, then country, currency, continent through the exchange | The many-valued row; the index pins down the exchange. |
| `headquartered_in` | N:1 | belief set revision premises (with `located_in`); forward step `has_currency` | Apple in Cupertino, Toyota in Toyota City, Nestlé in Vevey. |
| `acquired` / `acquired_by` | asymmetric, inverse pair | RBox symmetry edit | Microsoft acquired LinkedIn. |
| `has_ceo` / `ceo_of` | 1:1 | RBox inverse edit target | Jensen Huang has led Nvidia since founding it. |
| `subsidiary_of` / `parent_company_of` | transitive, asymmetric | RBox symmetry edit | Instagram and Meta. |
| `listed_on`, `incorporated_in` | many | RBox chain edit | Sony is listed on the New York Stock Exchange. |
| `wholly_owned_subsidiary_of`, `competes_with` | subproperty, symmetric | RBox subproperty edit | LinkedIn is wholly owned by Microsoft. |
| `cfo_of`, `works_for`, `ceo_of` | subproperty | RBox subproperty edit (knock-on: Func(`has_ceo`)) | Amy Hood has been Microsoft's CFO since 2013. |

## Belief set revision facts (slots 0007, 0008, dev d104)

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| Apple is headquartered in the United States | headquartered in Cupertino | Cupertino is in the United States | headquartered in Canada | currency of that country: US dollar → Canadian dollar |
| Toyota is headquartered in Japan | headquartered in Toyota City | Toyota City is in Japan | headquartered in South Korea | yen → won |
| Nestlé is headquartered in Switzerland (dev) | headquartered in Vevey | Vevey is in Switzerland | headquartered in Norway | Swiss franc → Norwegian krone |

## Slot plan (revision; contraction and expansion repeat the slots)

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Barclays is a central bank (was a commercial bank) | Barclays | inheritance (public authority or profit-seeking firm), existential (issues the national currency), universal (owner), existential (lender of last resort) |
| 0002 | The Japanese yen is a cryptocurrency (was a fiat currency) | the yen | inheritance (state-issued or decentralized), existential (form), universal (rules it is issued under), existential (how new units are created) |
| 0003 | Bitcoin is a fiat currency (was a cryptocurrency) | bitcoin | inheritance, existential (form), universal (rules), existential (creation) |
| 0004 | JPMorgan Chase is the largest bank headquartered in Sydney (was New York City) | JPMorgan Chase | inverse (stored), country, continent, hemisphere |
| 0005 | Volkswagen's primary listing is on the Tokyo Stock Exchange (was Frankfurt) | Volkswagen | subproperty `listed_on` (stored), country, continent, currency |
| 0006 | Samsung Electronics is a constituent of the DAX (was the KOSPI) | Samsung Electronics | chain (exchange), country, currency, continent transitivity |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | Every central bank is a profit-seeking firm | the Bank of Canada | inheritance, existential (accountable to its shareholders) through the new parent |
| 0010 | Every cryptocurrency is state-issued money | ether | inheritance, existential (accepted for paying taxes) through the new parent |
| 0011 | New units of every fiat currency are created by mining or staking (was: by its central bank) | the Swiss franc | existential, relational chain (what creating new units requires) |
| 0012 | Every cryptocurrency exists as banknotes and coins | Dogecoin | existential, relational subproperty (`exists_as ⊑ can_be_held_as`) |
| 0013 | Every fiat currency is issued only under the rules of its own software protocol | the Indian rupee | universal, relational chain (who writes those rules) |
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

## Expansion

ABox: made-up subjects with a real object (a made-up bank, coin or company in
a real class, listed on a real exchange). TBox: a made-up class under the real
parent with one made-up member. RBox: a made-up relation with the slot's
property and one pair, its second question through a link to a real
many-valued relation (symmetric slots: `competes_with`, `merged_with`; chain
slot: `listed_on`; subproperty slots: `works_for`, `competes_with`), with
made-up companies or people wherever a real pair would plant a false business
fact.

## Catalogue changes needed before the logic check (not yet made)

- **CONCEPTS.md**: a Finance section with the parent rows `PublicAuthority` /
  `ProfitSeekingFirm`, `StateIssuedMoney` / `DecentralizedDigitalMoney`, the
  four CA classes as in the concept table.
- **RELATIONS.md, new roles**: `accountable_to`, `pays`, `takes_deposits_from`,
  `lender_of_last_resort_to`, `owned_by`, `accepted_for`, `exists_as`,
  `can_be_held_as`, `new_units_created_by` (functional), `requires`, `creation_requires`, `issued_under`, `written_by`, `issuing_rules_written_by`, `answers_to`, `employs` (inverse of `works_for`), `owns_business_in`, `incorporated_in` chain `located_in` (present),
  `trades_in` (exchange → currency), `shares_traded_in`, `listed_in` (country),
  `largest_asset_manager_in` subproperty `based_in`.
- **RELATIONS.md, new tags**: `largest_bank_in` subproperty `based_in`
  (replacing `headquartered_in`, which is functional and cannot carry a chain);
  `headquartered_in` subproperty `based_in`; `based_in` chain
  `located_in->based_in`; `primary_listing` functional and subproperty
  `listed_on`; `index_constituent_of` chain `home_exchange->listed_on`;
  `listed_on` chains `located_in->listed_in`, `trades_in->shares_traded_in`;
  `acquired` asymmetric (present).
- **RELATIONS.md, removals (redundancy)**: `financial_capital_of`'s own
  located_in chain if a record steps through it; none needed otherwise.

Fictional relations of the expansion records (rows in RELATIONS.md): `ledger_twinned_with`, `helm_keeps`, `charter_linked_with`, `vault_charted_in`, `rival_sworn_to`, `tally_keeper_of`, `hearth_rooted_in`.

## Dropped, and why

| Item | Why not |
| --- | --- |
| `DAXCompany` / `FTSE100Company` | Index membership is definitional (the ∃ restates membership) and changes every quarter. |
| `PublicCompany` / `PrivateCompany` | "Listed on an exchange" is the definition of a public company. |
| `G7Economy` / `BRICSEconomy` | No crisp axioms (Paris Club, G20 and OECD memberships overlap). |
| `has_ceo` as an ABox edit | CEOs change; used only as an RBox instance with a founder-CEO. |
| Prices, rates, market caps | Numbers move daily; arithmetic is not in the taxonomy. |
| Fictional and invented catalogue relations (`keel_lender_to`, ...) | No axioms; kept only for the old records. |
