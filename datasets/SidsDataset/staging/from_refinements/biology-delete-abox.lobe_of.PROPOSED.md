Proposal for the lead (not picked up by the staging glob). The contraction biology-delete-0014 removes a lobe_of fact; lobe_of must be tagged functional or cardinality:many for that.

RELATIONS.md row change (add `functional`; a lobe is a division of exactly one organ):

| `lobe_of` | structure a is a lobe of organ b | associative | `functional`, `subproperty:part_of`, `chain:part_of->part_of` | The temporal lobe is a lobe of the brain. |

relation_checks.json, under "lobe_of":

  "functional": {"prompt": "Can the same lobe be a lobe of two different organs at once?", "answer": "no"}

has_lobe (staged) already carries inverse:lobe_of with its check.
