Proposal for the lead (not picked up by the staging glob). The contractions geography-delete-0003, -0015 and -0016 remove a has_largest_city fact (paired revisions use has_largest_city, so the relation cannot change); has_largest_city must be tagged functional or cardinality:many for that.

RELATIONS.md row change (add `functional`; a place has one largest city):

| `has_largest_city` | b is the largest city of a | associative | `functional`, `inverse:largest_city_of` | Australia's largest city is Sydney. |

relation_checks.json (or staging/geography.relation_checks.json), under "has_largest_city":

  "functional": {"prompt": "Can an island or a country have two different cities that are each its single largest city?", "answer": "no"}
