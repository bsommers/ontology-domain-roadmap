# OntoLogic compared with OWL and SHACL

One rule, both ways: every change in a release needs an approved review by someone other than its
author. This is rule SD1 of [BFO-4-tier](https://github.com/bsommers/BFO-4-tier).

| File | Shows | Result |
|---|---|---|
| `logic/sd1.logic` | The rule | Consistent |
| `logic/policy-conflict.logic` | The rule plus "hotfixes are reviewed only by their author" | `HotfixRelease` can have no instances |
| `logic/facts-self-approved.logic` | Data where the author approved their own change | Accepted: another review might exist |
| `logic/facts-self-approved-closed.logic` | The same, stating that no other review exists | Contradiction |
| `logic/bfo-category-error.logic` | A class that is a process and a material entity | Accepted: the library has no BFO disjointness |
| `logic/bfo-real-iris.logic` | The same mistake with real BFO IRIs and disjointness | Rejected by the linter |
| `owl/bfo-category-error.ttl` | The same mistake in OWL | HermiT reports it |

`owl_side.py` runs HermiT, runs the SHACL rule on BFO-4-tier's own data, and counts real BFO IRIs in
OntoLogic's OWL export. [results.txt](results.txt) is the recorded output, from OntoLogic 1.8.3.

To repeat it, set four paths and run the script. It needs Z3, CVC5, Vampire, uv and Java.

```bash
ONTOLOGIC=/path/to/ontologic-exe \
ONTOLOGIC_LIB=/path/to/OntoLogic/ontologic-lib \
BFO_CORE=/path/to/ontology-catalog/vendor/bfo/bfo-core.ttl \
O4T=/path/to/BFO-4-tier ./run.sh
```
