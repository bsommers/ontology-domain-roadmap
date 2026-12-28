# Report: which domain ontologies to add

22 December 2026

## Update, 26 December 2026

Three wave 1 domains are now in the catalog: code weakness findings, control assurance and scholarly
knowledge. Agent work is the one left. The [plan](plan.md) has the details.

The second phase of the deeper survey read twelve repositories that scored high on their file tree but
had never been opened. A second reader checked 194 citations against the files: 177 were right, 16 partly
right and 1 wrong. The wrong one said a project had no lease of its own, so that part was read again. No
repository code was run. It changed these judgements:

- **The game modules are behind their source.** `game-factory` now has 51 actions, all implemented, with
  11 kinds and 13 relations. The catalog's snapshot has 50 actions, 8 kinds and 8 relations. `ocat
  convert-game` converts one current game and rejects a current template. Plan item 0.8 refreshes it.
- **Agent tools and capabilities now has the best evidence in wave 2.** `game-factory-gateway` declares
  159 capabilities, each with a risk class, a cost model and an approval need, and its policy engine
  names the check that refused a call. `agent-manager-fe` marks each operation as read-only or
  destructive. Unpublished work adds 199 skill files and 70 capability claims with evidence grades.
- **Agent work gains rules but still has no traces.** The gateway retries a failed call only when it is
  safe to repeat or cannot have billed. Unpublished work enforces file ownership within a wave and rolls
  back a failed merge. None of the twelve repositories holds a recorded claim, lease or approval.
- **One possible new domain is not ranked yet:** what an agent may do, and who approved it. Its strongest
  source is unpublished and waits on a third party's licence terms. In the other sources an approval
  names no person: one is a pattern given on the command line or in an environment variable, one can be
  skipped with a flag, and one is not implemented.
- **AI trust testing gains a small data set:** 48 recorded answers from a vision model, with the right
  answers, in `bilterm-visual-regression`.
- **Four of the twelve add nothing.** One is a subset of another, one is a validator with placeholder
  ontologies, one is a simulated pipeline and one is a spreadsheet tool.
- **The file-tree score misleads.** The second-highest score in the whole survey belongs to the
  repository that is a subset of another.

The third phase read the thirteen repositories behind waves 2 and 3 and tested each candidate card
against the code. A second reader checked 206 citations: 194 were right, 10 partly right and 2 wrong. One
wrong citation was a line number. The other was a statement about where a sample text came from, which
the repository's own notes contradict. No conclusion rested on either. It changed these judgements:

- **Four of the five cards tested stated their first rule wrongly.** One cited the wrong file and held
  for one tool only. One was not enforced and repeated a rule `assessment` already has. One was stricter
  than the code, which reports and does not block. One holds by construction. The
  [cards](candidates.md) are corrected.
- **Industrial messaging is message routing.** The sources have brokers, topics, routes, verdicts and
  dead letters. They have no equipment and no industrial protocol, apart from one model in `bil` that
  classifies a 4 to 20 mA transmitter reading (corrected 27 December 2026).
- **Compute and build infrastructure cannot answer its lead question.** No source says what a host can
  build. The sources do say which hosts can run a recipe on a repository, and what depends on what.
- **Condition monitoring named the wrong source.** The public repository it named is a general spectrum
  analyzer. The evidence is unpublished: alarm episodes judged against failures within a horizon, with
  stored results for 328 units.
- **Decision C has evidence now.** The Common Core Ontologies already have sensor, pump, motor, bearing,
  measurement, act of maintenance, warning message and telemetry process. They lack failure, failure mode
  and the three effectiveness ratios. IOF Core has not been checked yet.
- **OntoLogic has a use in one of the four domains asked.** Message routing has policies that can clash:
  a route under a deny pattern can never fire, and two routes can loop. Compute, authorship and AI trust
  testing have none.
- **No domain in waves 2 and 3 has recorded real activity.** There is no recorded message traffic, build
  job, test run or sentence-to-fact trace. What exists is generated test vectors, declarations, test
  fixtures and benchmark results. Four domains now wait on records that only a run can produce: agent
  work, AI trust testing, authorship, and per-alarm records for condition monitoring.
- **Wave 2 has an order:** agent tools and capabilities, then message routing, then compute and build
  infrastructure. The first has real declarations and a policy engine, and was built on 27 December 2026. The second has strong rules and
  generated vectors, and was built on 28 December 2026 as `message-routing`. The third has declarations and no job history.

The fourth and last phase ran a script over the 164 repositories not yet read. It pulled 5,931 type,
table and enum names, and marked 6 repositories to read, 12 as maybe and 150 as holding nothing new.
Nine were then read in depth, and a second reader checked 159 citations: 150 right, 8 partly right and
1 wrong, which was a module's name. It changed these judgements:

- **Agent work still has no recorded trace.** The second reader was asked to prove this wrong and could
  not. No repository holds a recorded claim, lease, gate decision or run log. The tools do not log
  claims or acknowledgements, so recording a trace means adding a recorder, not only running them.
- **Agent work gains a public lease design.** `aibterm` leases a message, not a work item. Expiry puts
  the message back in the queue, and repeated failure sends it to a dead letter.
- **`gantt-swarm-tracker` is a weak source.** It records progress events and enforces no state changes.
- **A line on the cards page was wrong.** It said confined execution was already proved in Lean and
  Verus. The Lean proofs cover abstract models and not the code, and no Verus is used. It is corrected.
- **Formal verification results are not a new domain.** Proved, refuted, bounded only and unknown fit
  the verdicts of `assessment` with three additions: the bound a check reached, the counterexample trace
  and the method used.
- **Credential custody stays parked.** Its sources enforce good rules and hold no recorded inventory.
- **Control assurance has a gap.** It maps controls to controls. It cannot yet say that a weakness or
  an attack technique maps to a control.

The script reads type definitions in common languages. It does not read Markdown, shell, C, Haskell,
Lean or most configuration files, and it cannot see a status kept as a plain string. So "nothing new"
means no new type names, not that a repository was read. Three repositories it ranked were left unread
because they feed topics already parked, and two were skipped for privacy.

The survey is complete: 59 repositories read in depth over four phases, each batch checked by a second
reader, and 164 scanned by script.

## Update, 23 December 2026

The first phase of a deeper survey read the schemas, types, rules and data in the 25 repositories behind
wave 1. A second reader checked a sample of citations in each part against the files. No repository code
was run. It changed these judgements:

- **Code weakness is now first.** It has 1,407 labelled results, 24 real CVE records and a standard
  import format.
- **Agent work is no longer the pilot.** Its lease rules are sound, but no real claim, lease or handoff
  has been recorded, and public sources do not cover handoff or blocking.
- **Scholarly knowledge is last in wave 1.** Its graphs are large but have weak links and few identifiers.
- **`assessment` needs three additions:** time, partial and not-applicable results, and severity with
  confidence.
- **The control count is 1,007 active** controls and enhancements. The earlier 1,189 included 182 that
  were withdrawn.

The text below is the first report, with the table corrected.

## Recommendation

1. Add ten domains to `ontology-catalog` in three waves. The first wave is code weakness findings,
   control assurance, agent work orchestration and scholarly knowledge.
2. Build a small Tier 2 `assessment` module first, because most candidates need the same terms.
3. Keep OWL, SHACL and SPARQL as the source of truth. Use OntoLogic as a companion for policy
   conflicts, in the domains that have them.

The [plan](plan.md) gives the order and the bar each domain must meet. The
[candidate cards](candidates.md) give the evidence.

## What was surveyed

The local source tree, and the GitHub accounts `bsommers`, `nonont1010` and `darksoftwarefactory`.
The last has no public repositories, so it contributed nothing. This report names only public
repositories. Where a domain's evidence is mostly unpublished, it says so without details.

Coverage was uneven. Repositories with schemas, enums, database constraints or data were read closely.
Many others were judged from their README and file list. Games were left out at first because they are
already modelled. The second phase of the deeper survey read them, and found the model behind its source.

## What exists today

| Where | Tier 3 content | Condition |
|---|---|---|
| `ontology-catalog` | Games: action, core, asset, production, factory lines | Real BFO and CCO imports, HermiT, SHACL, published IRIs. This is the catalog to extend. |
| `BFO-4-tier` | Hotel and software development | A teaching model with its own small middle tier and example IRIs. |
| `OntoLogic` examples | 19 `domain_*.logic` files, from aerospace to semiconductor fabs | None imports the shared BFO file; each declares its own short version. |
| `OntoLogic` library | ATT&CK, D3FEND, ATLAS, NIST CSF and 800-53, OCSF, STIX and others | Thin outlines. The 800-53 file has 8 controls; the catalog has 1,007 active controls and enhancements. |

So the subject list is less empty than the catalog suggests, but little of it can be moved in as it
stands. The OntoLogic examples are useful for their vocabulary and rule ideas.

One overlap needs a decision. `mydevcli` has a proposed decision record (ADR 0007) that plans its own
security, infrastructure, development and cloud modules. Those should be the catalog's modules, not a
second set.

## How candidates were judged

A domain is worth adding when the answer to most of these is yes:

- **Terms:** do schemas or code already define them?
- **Data:** are there real Tier 4 records to test against?
- **A rule:** is there an invariant that can fail?
- **Public:** can it be built and published from public sources?
- **Distinct:** is it separate from games, hotels and software delivery?

| # | Domain | Terms | Data | Rule | Public | Distinct | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Agent work orchestration | yes | events only | yes | partly | yes | Wave 1, third |
| 2 | Code weakness findings | yes | yes | yes | yes | yes | Wave 1, first |
| 3 | Control assurance | yes | controls yes, assessments little | yes | yes | yes | Wave 1, second |
| 4 | Scholarly knowledge | yes | large but weak | partly | yes | yes | Wave 1, fourth |
| 5 | Industrial messaging | yes | test vectors | yes | yes | yes | Wave 2 |
| 6 | Agent tools and capabilities | yes | partly | yes | partly | yes | Wave 2 |
| 7 | Compute and build infrastructure | yes | small | yes | yes | partly | Wave 2 |
| 8 | AI trust testing | yes | little | yes | yes | yes | Wave 3 |
| 9 | Authorship and factual fidelity | yes | little | yes | yes | yes | Wave 3 |
| 10 | Equipment condition monitoring | yes | yes | yes | mostly no | yes | Wave 3 |

These are judgements, not measurements.

**Later, or as part of another module:** credential and certificate custody (no data, and a real
instance graph would be a map for attackers), generative media production (extend the game asset and
production modules), model costs and routing (mostly prices, which are Tier 4 data), enterprise
architecture (overlaps 7), laser fabrication (one machine, one repository).

**Not recommended:** diagrams and charts (geometry, few questions worth reasoning about), confined
execution (its invariants are already proved in Lean and Verus), pharmacy (`clubpharmacy` is a game),
and anything personal.

## The shared pattern: assessment

Something is examined against a criterion, and a record states the result and the evidence. This
appears in scanner findings, control assessments, AI test results, draft validation, media checks and
equipment alarms. Modelled separately, "finding" would get six meanings and no query could cross
domains.

A Tier 2 module should define it once: act of assessment, criterion, finding, evidence, verdict,
suppression. It also settles a BFO question once: a verdict is a record *about* the thing, not a
quality of it. `ontology-catalog` already takes that position for execution status.

## OntoLogic or OWL?

Rule SD1 from `BFO-4-tier` was written in both. It says that every change in a release needs an
approved review by someone other than its author. The OntoLogic side ran on version 1.8.3 with Z3,
CVC5 and Vampire, which agreed in every case.

| Test | OntoLogic | OWL and SHACL |
|---|---|---|
| State the rule | One axiom | A SPARQL constraint inside SHACL |
| Two policies that contradict each other, with no data | **Found:** a hotfix release can never exist | Not found; SHACL checks data, and there is none |
| A release approved only by its author | Accepted, until "there are no other reviews" is written by hand | **Found**, with a readable message |
| A class that is both a process and a material entity | Accepted: its BFO file has no disjointness | **Found** by HermiT |
| OWL export | 0 of 34 BFO IRIs are real; no labels or definitions; the rule and the disjointness are dropped, with a warning | Not needed |

The two answer different questions:

- **SHACL** asks whether this data is complete and valid. It treats a missing fact as a failure.
- **OWL with HermiT** asks whether the classes fit BFO and CCO.
- **OntoLogic** asks whether the policies can all hold at once. OWL 2 DL cannot state SD1 directly,
  because "someone *other than* the author" compares two relationships. That last point is from the
  language's rules, not from a test.

### Merits of writing domains in OntoLogic

- Finds contradictions between policies before any data exists, and can list the axioms at fault.
- Rules read as rules, with named variables.
- Generates Pydantic, Zod, SQL, JSON Schema and other targets from one file.
- Three independent provers check the same model.

### Costs

- Its open-world logic does not notice missing data, which is most of what day-to-day checks look for.
- Its exports lose exactly the rules that make it worth using.
- Published ontologies need definitions, stable IRIs, imports and Protégé. OntoLogic has none of these
  in its export today.
- Two hand-written copies of a class hierarchy will drift apart.

### Decision

Write classes, definitions and imports in OWL. Write data rules in SHACL and questions in SPARQL. Add
a `policy.logic` file only where two or more policies interact: domains 1, 3 and 6, and possibly 5.
Generate its class declarations from the Turtle so the hierarchy has one source.

This works today without changing OntoLogic. When classes are named by their real IRIs
(`obo:BFO_0000015`) and disjointness is written out, OntoLogic exports correct IRIs and catches the
process/material error. Four fixes in OntoLogic would make it a stronger partner, in this order:

1. Real BFO and CCO IRIs in the standard library.
2. BFO's disjointness axioms in the standard library.
3. Disjointness in the OWL export.
4. Labels and definitions in the language and the export.

Revisit the decision if those land.

## Limits

- The comparison used one small rule. It shows what each tool can and cannot catch, not how either
  performs on a large ontology.
- Terms and rules come from code and schemas, not from talking to people who work in these fields.
- Some data is synthetic (the vulnerability corpus) or derived from other people's lists (the AI
  curriculum graph). Check licences before republishing any of it.
- Several source repositories, and `ontology-catalog` itself, have no licence file that GitHub
  recognises.
