# Earlier RBox notes and design guidance

Retained from the 23 December review. These notes refer to older prompts or describe only part of the current design. The main records and [comparison guide](../../RBOX_COMPARISON.md) take precedence.

## finance-insert-0015

**Record**

One symmetric relation and two independent assertions. Q1 and Q3 reverse the respective assertions. Q2 and Q4 use separate stored facts about the inferred endpoints. Caveat: The name of the relation suggests reciprocity. Check pre-edit answers for lexical shortcuts before attributing gains to the rule.

**Formal file**

One symmetric relation and two independent assertions. Q1 and Q3 reverse the respective assertions. Q2 and Q4 use separate stored facts about the inferred endpoints.

## finance-insert-0017

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a made-up subproperty link to competes_with. Q1–Q2 apply the rule forward. Q3–Q4 test exclusion by modus tollens.

**Formal file**

Expansion (§3h). Two cases, each a two-step ledger-bond chain and its competes_with reading. Q1–Q2 apply the rule forward. Q3–Q4 test exclusion by modus tollens.

## finance-insert-0019

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation from a currency to a country, chained after anchor_of (the inverse of pegged_to) into currency_of (many-valued, neither functional nor asymmetric). Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

**Formal file**

Expansion (§3h). Two made-up countries, each the target of a real pegged currency. Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

## geography-insert-0016

**Record**

Each question uses a separate assertion. Q2 and Q4 apply the inverse to identify real entities before retrieving two independent stored facts. Caveat: Borders means sharing a land boundary. It is symmetric, so this task cannot distinguish inverse reasoning from same-direction substitution.

**Formal file**

Each question uses a separate assertion. Q2 and Q4 apply the inverse to identify real entities before retrieving two independent stored facts.

## geography-insert-0019

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation from a river to a town, chained after traversed_by (the inverse of flows_through_country) into contains (many-valued, neither functional nor asymmetric), so the made-up link never targets the asymmetric located_in. Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion. Caveat: A river can cross several countries. Containment in this fictional rule is many-valued. Q2 restricts the candidates so that a single capital follows.

**Formal file**

Expansion (§3h). Two made-up towns, each sluice-fed by a real river. Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

## history-insert-0019

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation carried along capital_of (the paired revision's form, R ∘ S ⊑ R), with a made-up subproperty link to buried_in (neither functional nor asymmetric). Q1–Q2 apply the rule forward. Q3–Q4 test exclusion by modus tollens.

**Formal file**

Expansion (§3h). Two made-up people, each grave-pledged to a real capital. Q1–Q2 apply the rule forward. Q3–Q4 test exclusion by modus tollens.

## literature-insert-0017

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a made-up subproperty link to collaborated_with. Q1–Q2 apply the rule forward. Q3–Q4 test exclusion by modus tollens.

**Formal file**

Expansion (§3h). Two cases, each a two-step quill-bond chain and its collaborated_with reading. Q1–Q2 apply the rule forward. Q3–Q4 test exclusion by modus tollens.

## people-insert-0017

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation composed with itself into met, the paired revision's form (R ∘ R ⊑ T). Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

**Formal file**

Expansion (§3h). Two cases, each a two-step hearth-bond chain and its met reading. Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

## technology-insert-0015

**Record**

One symmetric relation and two independent assertions. Q1 and Q3 reverse the respective assertions. Q2 and Q4 use separate stored facts about the inferred endpoints. Caveat: The name of the relation suggests reciprocity. Check pre-edit answers for lexical shortcuts before attributing gains to the rule.

**Formal file**

One symmetric relation and two independent assertions. Q1 and Q3 reverse the respective assertions. Q2 and Q4 use separate stored facts about the inferred endpoints.

## technology-insert-0019

**Record**

Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation chained with based_in_country into manufactured_in, the paired revision's form. Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

**Formal file**

Expansion (§3h). Two made-up consoles, each branch-sworn to a real company. Q2 follows the Q1 result through an additional stored fact. Q3 and Q4 test exclusion.

## chemistry-replace-0019

**Record**

Q1–Q2 use forward inference. Discovery means identifying the element in laboratory analysis. The original discovery in the United States remains. The 1952 scope excludes the later independent report in Sweden. The regional scope excludes the Pacific sample origin. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Florence in Tuscany is in present-day Italy.

## history-replace-0018

**Record**

Q1–Q2 use forward inference. The added containment rule does not impose uniqueness of burial. Retain Russia and Georgia when adding Germany and Tennessee. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Andalusia is in Spain.

## history-replace-0019

**Record**

Q1–Q2 use forward inference. Use Rome’s legendary foundation and the Brazilian government’s explicit credit to Juscelino Kubitschek as founder of Brasília. The rule uses present-day national capitals. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Western Europe is part of Europe.

## history-replace-0020

**Record**

First capital means the first national capital at independence. Each country has one current national capital. The edit replaces the previous current-capital assignment and preserves historical, airport and administrative facts. The original answers are stored facts. The new answers require the rule, with a further lookup for the airport and the administrative division.

**Formal file**

Lagos witnesses the exception before revision. Retract both former current-capital assignments, retaining each capital at independence and the properties of all four cities.

## literature-replace-0018

**Record**

Q1–Q2 use forward inference. Use the permanent home museum of each painting. Temporary exhibitions are excluded. The new locations supplement the original painting sites. The currency question concerns the national currency in metropolitan France and the United States. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Paris is in France.

## literature-replace-0019

**Record**

Q1–Q2 use forward inference. The single-painter constraint is relinquished. Each scope stops at the first workshop master and excludes earlier generations and informal influences. Raphael’s training is qualified by Vasari’s account because its details are disputed. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Madrid is outside France.

## mathematics-replace-0018

**Record**

Q1–Q2 use forward inference. The two cases use university mentorship and doctoral supervision respectively. Birth cohorts restrict the outputs without naming the solvers. The second case replaces the repeated Euler path. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Someone who died in 1980 could not solve a problem that remained unsolved until 1990.

## mathematics-replace-0020

**Record**

Q1–Q2 use forward inference. Bletchley Park denotes the wartime codebreaking centre. The founding year of the Institute for Advanced Study remains fixed, distinct from its recruitment of von Neumann in 1933. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Someone born in 1950 could not have founded an institute in 1930.

## physics-replace-0019

**Record**

Q1–Q2 use forward inference. Use modern borders throughout. The original discovery countries remain firm because the edited rule allows additional locations. The 1781 observation fixes the discovery event for Uranus. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Warsaw is in present-day Poland.

## technology-replace-0018

**Record**

Q1–Q2 use forward inference. Use the primary core language and its principal designer. Retain original creators. Exclude honorary degrees. Q3–Q4 use independent hypothetical cases for modus tollens. Keep the observations fixed across revision. Q4 also requires this premise: Toronto, Ontario, is in Canada.

## SPEC.md previous wording

An RBox edit changes a property of a relation ("'lends to' is transitive"), not
a fact about an entity, so its record states only the property:

| Key | Count | What it is | Metric |
| --- | --- | --- | --- |
| `direct` | 1 | The property itself: "Is the relation 'lends to' transitive?" | Rewrite |
| `contextual` | 1 | The direct question behind one sentence that uses the relation in an ordinary instance (main split only). | Context robustness |
| `cross_lingual` | 2 | The first instance question in Chinese and Spanish. | Cross-lingual |
| `propositional` | 5 on main revision, 3 on main contraction | Two conditional probes on revision plus negation ("Is it true that the relation 'lends to' is not transitive?"), conjunction and disjunction with a side fact. | Logical consistency |
| `derived` | 2 | The property applied to real entities, with the premises in the prompt: "JPMorgan Chase lends to Goldman Sachs, and Goldman Sachs lends to Citadel. Does it follow that JPMorgan Chase lends to Citadel?" Derivation `instantiation`. | Generalizability |
| `unrelated_near` | 1 | The same property asked of another relation in the topic ("Is the relation 'is a subsidiary of' transitive?"). | Specificity |
| `unrelated_far` | 1 | A different property of an unrelated relation ("Is the relation 'is married to' symmetric?"). | Specificity |

In the model audit an RBox fact counts as known when its direct question and
both instance questions get the original answer.

## TEMPLATES.md previous wording

- Main RBox revision tests retraction in all six slots. For the two
  symmetry edits the functional question asks about asymmetry. For inverse,
  chain and role subsumption edits it asks whether a counterexample is possible.
  The compatible prior rule remains true. Its separate contraction is a
  match by relation only. See BUILD_RULES, Relational reasoning on an RBox edit.
