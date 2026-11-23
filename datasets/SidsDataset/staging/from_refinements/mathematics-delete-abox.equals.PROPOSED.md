Proposal for the lead (not picked up by the staging glob). mathematics-delete-0004 removes an `equals` fact ("2 + 2 equals 4"); its paired revision mathematics-replace-0004 uses `equals`, so the relation cannot change, and every ABox contraction needs a relation tagged `functional` or `cardinality:many`. A staging file cannot add the tag: the loader reports a second `equals` row with other tags as a conflict with the RELATIONS.md row and keeps the first.

RELATIONS.md row change (add `cardinality:many`; an expression equals many others, e.g. 2 + 2 equals 4 and 2 × 2):

| `equals` | a equals b | associative | `symmetric`, `transitive`, `cardinality:many` | The square root of 81 equals 9. |



relation_checks.json (or staging/mathematics.relation_checks.json), under "equals" (add it together with the row change; adding it earlier makes the global check complain that the tag is missing):

  "cardinality:many": {"prompt": "Can a sum such as 2 + 2 equal several different expressions, such as 4 and 2 × 2?", "answer": "yes"}
