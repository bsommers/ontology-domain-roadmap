# ontology-domain-roadmap

Which Tier 3 domain ontologies to add next to
[ontology-catalog](https://github.com/bsommers/ontology-catalog), in what order, and in which
language. The candidates come from a survey of existing repositories, so each one is backed by
schemas, rules or data that already exist.

This repository holds decisions and evidence. The ontologies themselves go in `ontology-catalog`.

| Read | For |
|---|---|
| [docs/report.md](docs/report.md) | What was found and recommended |
| [docs/candidates.md](docs/candidates.md) | One card per domain: scope, sources, terms, questions, first rule |
| [docs/plan.md](docs/plan.md) | The build order, the bar for each domain, and open decisions |
| [experiments/ontologic-vs-owl](experiments/ontologic-vs-owl/README.md) | The OntoLogic and OWL/SHACL comparison, with a script to repeat it |

## In short

- **Already built:** a small Tier 2 `assessment` module, because finding, evidence and verdict turn up
  in most of the candidates and would otherwise be modelled again in each; the first domain, code
  weakness findings, with an importer for SARIF scan results; the second, control assurance, with the
  whole NIST SP 800-53 catalog imported and the first OntoLogic companion; the third, scholarly
  knowledge, with an importer for reading collections; the fourth, agent tools and capabilities,
  with the 159 capability descriptors of a public gateway imported and rules that follow its policy
  code; and the fifth, message routing, with the conformance vectors of a public message bridge
  imported and rules that follow its code. The catalog now checks the bar for a domain itself, and its
  game modules match their source again. Two modules from outside this plan are in the catalog as well:
  digital production (tier 2) and music production (tier 3).
- **Build next:** compute and build infrastructure, which has declarations and test fixtures but no
  job history. Agent work orchestration waits on traces recorded from real runs.
- **Language:** OWL, SHACL and SPARQL stay the source of truth. Add an OntoLogic file only to domains
  whose policies can contradict each other.

## The tiers

| Tier | Holds | Example |
|---|---|---|
| 1 | Basic Formal Ontology (BFO 2020) | process |
| 2 | Common Core Ontologies (CCO) and shared extensions | software execution |
| 3 | One field of work | lease of a work item |
| 4 | Real things and records | worker 7 held item 42 |

Licence: Apache-2.0.
