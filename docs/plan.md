# Plan

Ontologies are built in `ontology-catalog`. This plan is updated here as domains land.

## Wave 0: foundations

- [x] **0.1 Record the home.** Decided 23 December 2026: `ontology-catalog` is the catalog of record. `BFO-4-tier` stays the
  teaching model, and its Phase 4 domains become small lessons cut from catalog domains.
- [x] **0.2 Generalise the tooling.** Done 23 December 2026. Each module names its own shapes in
  `catalog.json`, and `ocat check` validates every example against all of them.
- [x] **0.3 Tier 2 `assessment`.** Done 23 December 2026 and published at
  <https://bsommers.github.io/ontology-catalog/tier2/assessment>. A game build check and a scanner
  finding both use it. Severity, time and two more verdict values came later (see 0.7).
- [x] **0.4 Add the domain bar** below to `ocat check`. Done 27 December 2026. `ocat check` holds every
  module marked `"bar": true` to the bar, and `code-weakness`, `control-assurance` and `scholarly` are
  marked. `ocat bar` prints where each tier 3 module stands on each item, and `ocat bar --deep` checks
  that every broken example breaks the rule it names and only that one. Item 4's reasoner run stays
  with `ocat reason`, and item 7 is a pattern check, so a person still reads the examples. The
  catalog's `docs/bar.md` says what each item can and cannot check. *Left open:* the game modules and
  two earlier modules are not held to the bar yet.
- [ ] **0.5 One set of modules.** `mydevcli` ADR 0007 should use the catalog's modules rather than define
  its own. The record needs changing in that repository.
- [x] **0.6 Survey in depth.** Done 26 December 2026. The first survey judged many repositories by their README and file list.
  Read schemas, types, rules and data in priority order, and update the ranking after each phase.
  Phase 1, the 25 source repositories for wave 1, is done.
  Phase 2, twelve high-scoring repositories that had never been opened, is done (26 December 2026). The
  [report](report.md) says what changed.
  Phase 3, the thirteen repositories behind waves 2 and 3, is done (26 December 2026). It corrected five
  candidate cards and set the order of wave 2.
  Phase 4 is done (26 December 2026). A script pulled type, table and enum names from the 164
  repositories left, and the nine with the most new vocabulary were read. In all, 59 repositories were
  read in depth and checked by a second reader. Three ranked repositories were left unread because they
  feed topics already parked.

0.2 comes before any domain. 0.3 comes before every domain except 1 and 4.

- [x] **0.7 Extend `assessment`.** The sources need three things it lacks: when an assessment was made, a
  way to say "partially satisfied" and "not applicable", and severity and confidence on findings. Add the
  first two before 1.3 and the last with 1.2.
  *The last is done, 26 December 2026 (version 0.2.0):* a finding has severity ratings, each on a named
  scale, and a rating mapped from another one says which. "Confidence" meant three things in the
  sources, so no property has that name: there is a proof level, a probability, and the mapping link.
  *The first two are done, 26 December 2026 (version 0.3.0):* an assessment says when it started and
  ended, and a verdict can be "partly met", which needs evidence, or "not applicable", which needs a
  reason. The SARIF importer keeps scan times.
- [ ] **0.9 Additions the survey suggests for modules already built.** Do each when a source with real
  records is imported, not before. `assessment`: the bound a bounded check reached, a counterexample
  trace, and the method used, for verification results. `control-assurance`: a mapping from a weakness
  or an attack technique to a control, with its source. `game-production` and `agent-capability`: a
  bridge between their gateway terms (policy, service, capability), once one data set uses both.
- [x] **0.8 Refresh the game modules from their source.** Done 27 December 2026. The snapshot now matches
  `game-factory` and `game-factory-lines`: 51 actions, 11 kinds, 13 relations, and the `gm` and `gf`
  vocabularies at 1.2.0. New terms cover story beats, gameplay loops and design tasks. The game modules
  that gained terms are at version 0.2.0, and no published identifier changed. `ocat convert-game` now
  follows the source's schema and converts both games the source ships. The approval and gateway job
  definitions each say which source they follow and how the running gateway differs: an approval there
  is a pattern given when the gateway starts, not a person's grant, and a job is one dispatched
  capability call. *Left open:* no game in the source uses the new kinds yet, so the catalog's only
  example of them is invented. Six property descriptions in the source's vocabulary packs are unfilled
  templates and are copied as written.

## Wave 1

**Build order: 1.2, 1.3, 1.1, 1.4.** Changed 23 December 2026 after the first phase of the deep survey.
The numbers stay the same so that references still work.

- [ ] **1.1 `agent-work`**. No longer the pilot. The lease rules are good, but no real claim or lease has
  been recorded, and handoff has no public source. Record traces from a few runs first.
  *Checked again, 26 December 2026:* none of the 59 repositories read holds such a record, and the
  tools do not log claims or acknowledgements. A trace needs a recorder added to a run. This item waits
  for a decision on who records it.
- [x] **1.2 `code-weakness`**: built first. Done 26 December 2026 and published at
  <https://bsommers.github.io/ontology-catalog/tier3/code-weakness>: 11 classes, 19 rules, five
  competency questions, and `ocat convert-sarif`, which imports SARIF 2.1.0. Tried on 36 real SARIF
  files: 1,411 results became 1,411 findings. Left for later: the role of a place in a flow (source,
  sink, sanitizer), technique mappings with their source, samples that span files, and scan times.
- [x] **1.3 `control-assurance`**: generate Tier 4 controls from the OSCAL-derived index. It now carries the
  first OntoLogic companion, for overlays and the second-reviewer rule.
  *Module built, 26 December 2026,* and published at
  <https://bsommers.github.io/ontology-catalog/tier3/control-assurance>: 19 classes, 41 rules, five
  competency questions and an invented example. It needed nothing new in `assessment` beyond 0.3.0.
  *Whole catalog imported, 26 December 2026:* `ocat convert-controls` builds tier 4 data from NIST's own
  OSCAL catalog, version 5.2.0: 300 controls, 714 enhancements, 20 families and 182 withdrawn
  identifiers, with no change to a rule.
  *Logic companion added, 26 December 2026:* `ocat logic` writes the module's declarations from its
  Turtle, with real IRIs; four of the module's rules are stated by hand; four conflict files fail and
  their four near-miss twins pass, with Z3 and with CVC5 on OntoLogic 1.8.3. Done.
- [x] **1.4 `scholarly`**: write a converter for the existing JSON graphs, which need cleaning first.
  Independent of 1.2 and 1.3. Done 26 December 2026 and published at
  <https://bsommers.github.io/ontology-catalog/tier3/scholarly>: 15 classes, 30 rules of which 7 are
  warnings, five competency questions, and `ocat convert-reading`. The converter reads the corpus file
  and the topic tree, not the graph file, which repeats the same facts with more errors. Tried on two
  real collections of 55 and 336 documents: one passes every rule, the other has one identifier on
  two different works. An asserted "cites" is recorded as "related to"; no source has a citation
  checked against a reference list. Left for later: passages and prior-art comparisons, versions of a
  work, and mappings to outside vocabularies. No OntoLogic companion: nothing in it can clash
  without data.

**Checkpoint.** Before wave 2, answer: did `assessment` serve both 1.2 and 1.3 unchanged? Did
`policy.logic` in 1.3 find anything SHACL did not? If not, drop OntoLogic from the later domains.
So far: 1.2 needed new terms in `assessment` (severity, proof level, probability) and no change to the
terms it had.
Answer, 26 December 2026. `assessment` served both, with additions and no change to a term it had: 1.2
needed severity, proof level and probability, and 0.3.0 added assessment times and two verdict values
before 1.3 was built. `policy.logic` found one kind of thing SHACL cannot: a written policy that
clashes with the module's rules before any data exists. It rejected four such policies. It found no
fault in the module's own rules and does not show them complete or right. So OntoLogic stays a
companion for domains whose policies can clash, and only those. `scholarly` has none and has no
companion.

**Also in the catalog.** Two Tier 3 modules were added on 26 December 2026 outside this plan:
`repo-ecosystem` (repositories, owners, packages and the evidence for how they depend on each other)
and `code-mapping` (code graphs and the tools that build them). Read both before starting 2.3
`compute-infra`. `repo-ecosystem` and `code-weakness` each say where in a file something is, in
different ways; a shared Tier 2 term may be worth adding.

## Wave 2

**Build order: 2.2, 2.1, 2.3.** Set 26 December 2026 after the third phase of the deep survey. The
numbers stay the same so that references still work.

- [x] **2.1 `message-routing`**, planned as `industrial-messaging`. Done 28 December 2026 and published at
  <https://bsommers.github.io/ontology-catalog/tier3/message-routing>. It says how a message bridge
  decides where a message goes: the brokers it connects, the routes that match a topic, the rules that
  screen a message first, and what happens to a message that no route matches. Its 28 rules follow the
  code of `PostOffice`, and three of that project's conformance vector files are imported: 11 routes, 27
  messages and 13 screenings. *Left open:* the project's own code generated that data from inputs
  written by hand, so it is not recorded traffic and cannot show the code wrong. Two of the 24 recorded
  matches are inferred from the topics that were published. A configuration has one unroutable action,
  where the code keeps one for each source broker. The test for a route under a deny pattern can miss a
  cover. A server's publish and subscribe allowlist, dead letters, circuit state and schemas wait. The
  OntoLogic companion is still to be written: routes against deny patterns, and routes that loop.
- [x] **2.2 `agent-capability`.** Done 27 December 2026 and published at
  <https://bsommers.github.io/ontology-catalog/tier3/agent-capability>. It says what a service offers to a
  caller, what each call is declared to risk, need and cost, and which calls a policy lets through. A
  capability is the specification of an operation, not the operation itself. Its 34 rules follow the
  policy code of `game-factory-gateway`, and that gateway's four service descriptors are imported: 159
  capabilities, two of them proposed. *Left open:* no real decision is recorded, so every decision in the
  catalog is invented. A cost is what a descriptor declares, not what was spent, so the budget rules are
  a lower bound. Skills, scopes and graded claims wait for public data. The gateway terms of the game
  modules are described next to these and not mapped. It has an OntoLogic companion with four
  conflict pairs, each checked with Z3 and CVC5.
- [ ] **2.3 `compute-infra`**. Third. Declarations and test fixtures only, and no job history. No
  OntoLogic companion. Designed 28 December 2026: build it as `build-infrastructure`, because the sources
  cover declared stacks, build hosts and targets, a job queue and guest listings, and no cluster or cloud
  inventory. Real data exists for the declared stacks only. Hosts, jobs, build slots and guest listings get
  invented examples.

## Wave 3

- [ ] **3.1 `ai-trust-testing`**, after 1.3. No saved run report exists, so record a run first.
- [ ] **3.2 `authorship`**, after 1.4. No sentence-to-fact trace is committed, so record one first.
- [ ] **3.3 `condition-monitoring`**, after decision C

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

Since 27 December 2026 the catalog checks this bar itself: mark a new module `"bar": true` in
`catalog.json`, and add `"logic": true` if it has an OntoLogic companion.

## Improving OntoLogic

The [comparison](../experiments/ontologic-vs-owl/README.md) found these gaps in version 1.8.3. Each needs
its own plan in the OntoLogic repository. They do not block the domains.

**First, because a domain can pass `--solve` and still be wrong in BFO**

- [ ] **O1 Real BFO and CCO IRIs in the library.** `ontologic-lib/bfo_2020.logic` exports `BFO_Process`
  where BFO has `BFO_0000015`. Add a way to give a readable name an IRI. *Done when* every BFO and CCO
  IRI in the export exists in the vendored files.
- [ ] **O2 BFO disjointness in the library.** *Done when* `bfo-category-error.logic` is rejected.

**Next, so that exports keep the meaning**

- [ ] **O3 Export the axioms OWL can hold.** Start with disjointness, then simple existentials.
  *Done when* HermiT finds the same empty classes from the export as `--solve` does, for those axioms.
- [ ] **O4 Labels, definitions and imports.** Add them to the language and the OWL export. *Done when*
  an exported module passes `ocat check`.
- [ ] **O5 Export relational rules to SHACL** as SPARQL constraints. *Done when* the exported SD1 finds
  the self-approved release.

**Then, new abilities**

- [ ] **O6 Closed-world checks on data.** Let a file declare that a relation's facts are complete, so
  nobody writes "there are no other reviews" by hand. *Done when* `facts-self-approved.logic` fails
  with that one declaration.
- [x] **O7 Turtle to `.logic`.** Generate class declarations from an OWL module, with real IRIs.
  Needed for 1.3; it can live in `ocat` if that is quicker. Done in the catalog as `ocat logic`,
  26 December 2026. OntoLogic itself still has no such command.
- [ ] **O8 Rebase the 19 domain examples** on the shared BFO file, after O1 and O2. Expect some to fail.

**Found while building the companion for 1.3, on version 1.8.3**

- [ ] **O9 An unknown name is an error.** A misspelt class, relation or individual is accepted. The run
  exits 0, sometimes with a note that an axiom was not sent to the solver, and a conflict that
  depended on the name disappears. The catalog now checks names itself. *Done when* a file that uses
  an undeclared name fails.
- [ ] **O10 Exit codes that mean one thing.** Exit 0 can hide a skipped axiom. Exit 1 can be a
  contradiction, an empty class, a parse error, or an encoding error: under the plain C locale the
  tool stops on its own output. *Done when* each outcome has its own code and the output is UTF-8
  whatever the locale.
- [ ] **O11 Use what is declared.** Domains and ranges are parsed but not sent to the solver, and two
  names are not taken to be two things, so the generated declarations carry 32 axioms that say
  which individuals differ. *Done when* a domain violation is found and distinct names can be
  switched on.
- [ ] **O12 Small gaps.** `def-concept` takes one parent. `>=` and `<=` are not sent to the solver;
  only `gte` and `lte` reach the linter. There is no `--version` option. *Done when* each works.

After O1 to O4, rerun the comparison and revisit the choice of language.

## Decisions

| | Decision | Answer |
|---|---|---|
| A | Is `ontology-catalog` the single home? | Yes, 23 December 2026 |
| B | May domains based on unpublished work be public? | Yes, 23 December 2026. Source repositories stay unnamed, and examples are invented |
| C | IOF Core or CCO beneath manufacturing domains? | **Open.** Suggested: stay on CCO and bridge to IOF. Needed by 3.3. Checked 26 December 2026: CCO has sensor, pump, motor, bearing, measurement, act of maintenance, warning message and telemetry process, and lacks failure, failure mode and the effectiveness ratios. IOF Core is still to check |
| D | Licence file for `ontology-catalog` | Apache-2.0, added 23 December 2026 |

## What the findings changed

The first idea was to add domains by subject and write each in both languages. The survey changed four
things:

- **`assessment` moved to the front**, once the same terms showed up in most candidates.
- **OntoLogic went from second language to companion**, after its export lost the test rule and
  produced no real BFO IRIs.
- **The OntoLogic examples became source material**, not modules to import, because none shares a BFO file.
- **Condition monitoring dropped to wave 3**, despite good data, because most of its evidence is
  unpublished. That is now allowed, so it can move up once decision C is made.
