Proposal for the lead (not picked up by the staging glob). technology-delete-0002 removes an invented_by fact (its paired revision technology-replace-0002 uses invented_by, so the relation cannot change), and invented_by is tagged neither functional nor cardinality:many in RELATIONS.md; an existing relation's tags cannot be changed from staging.

RELATIONS.md row change (add `cardinality:many`; a technology can have several inventors, and a person invents several things):

| `invented_by` | a was invented by b | associative | `inverse:invented`, `cardinality:many` | The World Wide Web was invented by Tim Berners-Lee. |

relation_checks.json (or a staging relation_checks file), under "invented_by":

  "cardinality:many": {"prompt": "Can one person be the inventor of more than one technology?", "answer": "yes"}
