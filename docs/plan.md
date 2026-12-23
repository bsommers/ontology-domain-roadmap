# Plan

Ontologies are built in `ontology-catalog`. This plan is updated here as domains land.

## Wave 0: foundations

- [ ] **0.1 Record the home.** `ontology-catalog` is the catalog of record. `BFO-4-tier` stays the
  teaching model, and its Phase 4 domains become small lessons cut from catalog domains.
- [ ] **0.2 Generalise the tooling.** `ocat check` validates every Tier 4 example against
  `shapes/game.shacl.ttl`. Let each domain name its own shapes, fixtures and queries.
- [ ] **0.3 Tier 2 `assessment`.** Act of assessment, criterion, finding, evidence, verdict,
  suppression. *Done when* a game build check and a scanner finding can both use it.
- [ ] **0.4 Add the domain bar** below to `ocat check`, following `contract.py` in `BFO-4-tier`.
- [ ] **0.5 Agree one set of modules** with `mydevcli` ADR 0007, which is still only proposed.

0.2 comes before any domain. 0.3 comes before every domain except 1 and 4.

## Wave 1

- [ ] **1.1 `agent-work`**: the pilot. It is fully public, has event data and a sharp rule, and tests the
  OntoLogic companion. Pick one status vocabulary and map the rest.
- [ ] **1.2 `code-weakness`**: import from SARIF rather than from each scanner's own format.
- [ ] **1.3 `control-assurance`**: generate Tier 4 controls from the OSCAL-derived index.
- [ ] **1.4 `scholarly`**: write a converter for the existing JSON graphs. Independent of 1.2 and 1.3.

**Checkpoint.** Before wave 2, answer: did `assessment` serve both 1.2 and 1.3 unchanged? Did
`policy.logic` in 1.1 find anything SHACL did not? If not, drop OntoLogic from the later domains.

## Wave 2

- [ ] **2.1 `industrial-messaging`**
- [ ] **2.2 `agent-capability`**, sharing agent and tool terms with 1.1
- [ ] **2.3 `compute-infra`**

## Wave 3

- [ ] **3.1 `ai-trust-testing`**, after 1.3
- [ ] **3.2 `authorship`**, after 1.4
- [ ] **3.3 `condition-monitoring`**, after decisions B and C

## The bar for a domain

1. Three to five competency questions are written before any class.
2. Every class has one label and one definition, and reaches `bfo:entity`.
3. It uses only terms from modules it imports. External terms are reused or mapped, not copied.
4. `ocat check` passes, and HermiT finds no unsatisfiable class.
5. At least one SHACL rule, with a clean example that passes and a broken one that fails for that rule.
6. Each question has a SPARQL query with an expected answer.
7. Tier 4 examples hold no real host names, credentials or people.

With an OntoLogic companion, also:

8. `policy.logic` declares classes generated from the Turtle, using their real IRIs and disjointness.
9. It passes `--solve` with Z3 and CVC5, and a deliberately conflicting version fails.

Start small: 10 to 20 classes, enough to answer the questions.

## OntoLogic work

Separate from the domains, and not blocking them. In order: real BFO and CCO IRIs in the library;
BFO disjointness in the library; disjointness in the OWL export; labels and definitions. The first two
matter most, since without them a domain can pass `--solve` and still be wrong in BFO.

A Turtle to `.logic` generator for class declarations is needed for 1.1.

## Open decisions

| | Decision | Suggested answer | Needed by |
|---|---|---|---|
| A | Is `ontology-catalog` the single home? | Yes | 0.1 |
| B | May models based on unpublished work be public? | Decide per domain | 2.2, 3.3 |
| C | IOF Core or CCO beneath manufacturing domains? | Stay on CCO and bridge to IOF | 3.3 |
| D | Licence file for `ontology-catalog` | Apache-2.0, as its README says | before wave 1 |

## What the findings changed

The first idea was to add domains by subject and write each in both languages. The survey changed four
things:

- **`assessment` moved to the front**, once the same terms showed up in most candidates.
- **OntoLogic went from second language to companion**, after its export lost the test rule and
  produced no real BFO IRIs.
- **The OntoLogic examples became source material**, not modules to import, because none shares a BFO file.
- **Condition monitoring dropped to wave 3**, despite good data, because most of its evidence is
  unpublished.
