# Candidate domains

Terms and rules below were found in the named repositories. BFO placements are proposals to test with
the reasoner. Repositories are under `github.com/bsommers` unless another owner is shown.

## Wave 1

### 1. Agent work orchestration (`agent-work`)

Work items, leases, attempts, handoffs and progress events when several agents share a queue.

- **Sources:** `iwq`, `iwq-umbrella`, `iwq-dispatcher`, `build-tracker`, `mad`, `coordinator`,
  `nonont1010/meta-dev-trackers`, `game-factory-gateway`, `game-factory-lines`, `aibterm`.
  `gantt-swarm-tracker` adds progress events only
- **Terms:** idea item, lease claim, lease owner, lease epoch, heartbeat, reaped, requeued, dead
  letter, dispatch plan, execution result
- **Questions:** Who holds this item, under which epoch? Which items were reaped or dead-lettered, after
  how many attempts? Which leases expired, and what happened to the item?
- **First rule:** a change to a leased item must come from its current owner with the current epoch
  (`iwq`, `src/iwq/store.py`, `_assert_lease`)
- **Placement:** work item is a plan; attempt is a process; lease is prescriptive information that
  permits, not a quality of the worker
- **Reuse:** PROV-O. Extends `sd:WorkItem` and `sd:AgentSoftware`
- **OntoLogic:** yes. Lease, retry and handoff policies can conflict
- **Data:** progress events only. No recorded claim, lease, expiry, gate decision or handoff was found in
  any of the 59 repositories read. Two public repositories hold a handoff note in prose. The tools do
  not log claims or acknowledgements, so a trace needs a recorder added to a run
- **Public sources cover** work items, leases, attempts and events. Handoff, rollback and blocking rest on
  unpublished work, so their terms have to be restated here
- **Risk:** the source tools use different status names. Keep item, attempt, claim, run and event states
  apart. A failed attempt is not a voluntary release, and an expired lease can requeue or dead-letter
- **Added by the second survey phase, 26 December 2026:** `game-factory-gateway` has runs, stations and
  attempts, nine states with a table of allowed changes, a run lock and a cancel that first proves which
  process it is stopping. Its rule: retry only if the call is retryable, and either safe to repeat or
  unable to have billed (`src/orchestrate.mjs`). Unpublished work adds a claim on files rather than on
  an item, rollback of a failed merge, and stop, pause and resume. It also has a lease that nothing
  calls: do not count it as working behaviour. No source has a recorded trace yet
- **Added by the last survey phase, 26 December 2026:** `aibterm` leases a message to one reader, with a
  lease token, a lease expiry, a delivery count, a delivery limit and a dead-letter reason
  (`crates/aibterm-core/src/command.rs`). Expiry puts the message back at the front of the queue. The
  token is optional when a message is acknowledged, so a module must not assume one. So there are three
  things a lease can be on: a work item, a message and a set of files. Keep them apart.
  `game-factory-lines` is where the nine run states and their table of allowed changes come from; the
  gateway carries a copy. Unpublished work adds gates of four kinds, with approval, denial and bypass
  events, a budget ledger, attempts that are charged or not, and a run that is frozen. Its approval
  records name no approver

### 2. Code weakness findings (`code-weakness`)

**Built, 26 December 2026:** <https://bsommers.github.io/ontology-catalog/tier3/code-weakness>. The card
below is the proposal as it stood before the build.

Scanner findings, taint paths, suppressions, and how well detectors do on labelled samples.

- **Sources:** `flowscope`, `kaleidoscan`, `synth`, `security-skills`
- **Terms:** finding, detection rule, scan run, code flow step, source, sink, sanitizer, required guard,
  fingerprint, suppression, gate result, declared capability, positive and negative sample
- **Questions:** Which findings from different scanners are the same defect? Which CWEs does a scanner
  claim but miss? Which suppressions have expired?
- **First rule:** findings from different scanners merge only if their CWE sets are equal and not
  empty, the path matches and the lines are at most 3 apart (`kaleidoscan`, `kaleidoscan/types.py`)
- **Placement:** a weakness is a feature of source code, which is information, so it cannot be a BFO
  disposition of a material thing. Settle this first
- **Data:** 1,407 labelled results in `synth`, all synthetic, and 24 real CVE records in `flowscope`
- **Reuse:** SARIF 2.1.0, CWE, CAPEC
- **OntoLogic:** no. These are data checks
- **Settle first:** "confidence" means three different things in the sources, so it needs three
  properties. Keep each tool's own severity value and scale beside any normalised one
- **Risk:** `synth` and `flowscope` map 18 of their 26 shared CWEs to different ATT&CK techniques. Load
  those mappings with their source, never as facts. The tools read so far write no scan times, and
  `flowscope` leaves suppressed findings out of its SARIF, so an importer must not invent either.
  Keep code review itself in software delivery

### 3. Control assurance (`control-assurance`)

**Built, 26 December 2026:** <https://bsommers.github.io/ontology-catalog/tier3/control-assurance>. The
card below is the proposal as it stood before the build.

Security controls, baselines, overlays, implementation claims, assessments and evidence.

- **Sources:** `security-controls`, `security-assurance`; `secure-design-patterns` adds only a little
- **Terms:** control, control family, parameter, baseline, overlay, tailored rule, effective control,
  implementation narrative, assessment result, POA&M item
- **Questions:** Which controls apply for this baseline and overlay? Which have neither an
  implementation nor a POA&M item? Which were marked satisfied by something other than a person?
- **First rule:** controls AT-3, PE-3, PM-9 and PS-6 may be marked satisfied only by a human assessor
  (`security-assurance`, `policies/oscal/ssp_gate.rego`)
- **Placement:** a control is prescriptive information; its implementation is a process or disposition
- **Data:** `security-controls` indexes 1,007 active SP 800-53 controls and enhancements, with short
  summaries, plus 182 withdrawn ids. Implementation and assessment data covers one invented system
- **Reuse:** OSCAL, NIST OLIR relations, SKOS, SSSOM
- **Settle first:** whether a control is a CCO Process Regulation. An existing unpublished mapping model
  says it is, and reusing its relations would bring that in. Keep an implementation claim apart from a
  verdict, and an enforcement decision apart from both
- **Second rule:** when dual review is required, the second reviewer is neither the first reviewer nor the
  author. It is enforced in code in an unpublished source
- **OntoLogic:** yes. Overlays can contradict each other
- **Risk:** the NIST catalog is a document, not an ontology. Load controls as Tier 4 individuals, not
  as classes. Check hand-picked baselines against the NIST-derived index when importing

### 4. Scholarly knowledge (`scholarly`)

**Built, 26 December 2026:** <https://bsommers.github.io/ontology-catalog/tier3/scholarly>. The card
below is the proposal as it stood before the build.

Papers, passages, concepts, citations and reading state.

- **Sources:** `reading-list`, `reading-db`, `ai-curriculum-db`
- **Terms:** document, semantic chunk, concept definition, taxonomy node, author, institution, cites,
  reports on, reading status, priority
- **Questions:** Which works cover this topic? Which articles report on this paper? Which works have no
  identifier?
- **First rule:** proposed, not found in code: every relation points to a work that exists. A missing
  identifier is a warning, because many works have none
- **Data:** large but weak. `ai-curriculum-db` has 1,659 nodes and 9,173 edges, but no citations between
  papers, and its "institutions" are curriculum areas. `reading-db` has 508 nodes and 3,051 edges; 66
  edges point to nothing, and "cites" often means "related"
- **Placement:** documents and concepts are information; reading status is a record about a reader and
  a document
- **Reuse:** SKOS, Dublin Core, FaBiO and CiTO
- **OntoLogic:** no
- **Risk:** authors are plain name strings, so two people can share a node. Concept links were assigned
  automatically: load them as annotations with a source, not as facts. The files are labelled JSON-LD
  but yield no triples, so read them as plain JSON. Publish no abstracts or excerpts
- **To design, not extract:** linking a claim to the passage that supports it, and curriculum order

## Wave 2

### 5. Industrial messaging (`industrial-messaging`)

**Built, 28 December 2026:** <https://bsommers.github.io/ontology-catalog/tier3/message-routing>. The
card below is the proposal as it stood before the build. What was built is narrower and is named
`message-routing`, because almost nothing in the sources is industrial: brokers, topic filters, routes, routing
configurations, ingress rules, the screening of a message, and records of what a router did with it.
Only `PostOffice` is used. Schemas, dead-letter queues, circuit state and the publish and subscribe
allowlist wait, so the question "may this server publish or subscribe here?" is not answered yet.

- **Sources:** `PostOffice`, `mcp-mqtt`, `bil` (QoS 2 model)
- **Terms:** broker, topic, topic filter, route, input and output schema, verdict, dead-letter queue,
  circuit state, deny pattern, unroutable policy, quarantine. Publish and subscribe allowlist in
  `mcp-mqtt` only
- **Questions:** Which routes does a topic on a broker match? Which verdict did a message get, and from
  which rule? May this server publish or subscribe here? What happens to a message with no route?
- **First rule:** a topic filter has `#` only as its whole last segment and `+` only as a whole segment
  (`PostOffice`, `src/postoffice/trie.py`). For `mcp-mqtt` alone: an empty allowlist permits nothing
  (`src/mcp_mqtt/security.py`). `PostOffice` has deny patterns only and allows by default
- **Data:** 7 conformance vector files in `PostOffice`, generated by its own code from hand-written
  inputs: route matches, verdicts with cool-down, dead letters and delivery outcomes. No recorded traffic
- **Reuse:** MQTT 5.0 as the reference
- **OntoLogic:** a modest use. A route whose source lies under a deny pattern can never fire, and two
  routes can form a loop. The code checks neither. `bil` already covers protocol states
- **Checked against the code, 26 December 2026, corrected 27 December 2026:** almost nothing in the
  sources models equipment or an industrial protocol, so this is message routing; the name should
  change when it is built. No source identifies a client: the allowlist belongs to a server process.
  `bil` holds one model of exactly-once delivery with 14 transitions. That model follows MQTT 3.1.1, not
  5.0, and it also classifies a 4 to 20 mA transmitter reading after NAMUR NE 43. That is the only
  industrial content. An earlier version of this card said there was none
- **Checked again before the build, 27 December 2026:** the vector files hold topic patterns, cases and
  expected outcomes. They do not hold a route's brokers and targets or the firewall's configuration.
  Those exist only as values in the code that generates the vectors. The code's word for blocking a
  sender for a time is cool-down; "quarantine" appears only in the names of test steps. The code does
  not check a deny pattern's form, and a message whose routes are all filtered out by content is
  acknowledged and delivered nowhere
- **Also serves:** the IoT domain on the `BFO-4-tier` roadmap

### 6. Agent tools and capabilities (`agent-capability`)

**Built, 27 December 2026:** <https://bsommers.github.io/ontology-catalog/tier3/agent-capability>. The
card below is the proposal as it stood before the build. What was built is narrower: services,
capabilities, modes, risk classes, approval needs, cost models, policies and decisions on call requests.
A capability is modelled as the specification of an operation. Skills, evidence grades and capability
claims wait for public data, and the questions about platforms and grades are not answered yet.

- **Sources:** `game-factory-gateway`, `agent-manager-fe`, `dfind`, `mcp-forge`, `swe-skills-2`,
  `iwq-dispatcher`. The data on evidence grades and skills is unpublished
- **Terms:** tool, MCP server, entry point, platform, capability claim, evidence grade, verification
  command. From the second survey phase: service, capability, mode (fake, offline or real), risk class,
  approval need, cost model, policy decision, read-only and destructive operation, skill, allowed tools
- **Questions:** What provides this capability on this platform? Which claims rest only on the lowest
  evidence grade? Which capabilities can spend money, and which need approval in which mode? Which check
  refused this call?
- **First rule:** a call that can bill needs a cost cap (`game-factory-gateway`, `src/policy.mjs`).
  Also enforced there: a policy file found in a project may only tighten the policy. Still proposed:
  a capability described as operational has evidence that points to a real file
- **Data:** 4 service descriptors with 159 capabilities, two of them proposed, in
  `game-factory-gateway`. 12 operations in `agent-manager-fe`, one destructive and four read-only.
  Unpublished: 199 skill files and 70 graded claims. No record of a skill or capability being used
- **Placement:** what a tool *can do* is not a CCO agent capability, because software is not an agent in
  CCO. Model the claim as information about the software
- **OntoLogic:** yes, for tool permission policies. Allow and deny lists, approval rules and per-surface
  limits can contradict each other before any call is made
- **Risk:** an approval in these sources names no person. Do not model it as a person's permission

### 7. Compute and build infrastructure (`compute-infra`)

- **Sources:** `iacforge`, `buildwatch`, `build-tooling`, `lin-devvm`, `win-devvm`,
  `nonont1010/devenv`
- **Terms:** host, stack, resource, depends on, build slot, job state, provider, recipe, job class,
  virtual machine state, backend. Guest and hypervisor are words in the sources, not types
- **Questions:** What depends on this resource, directly or through others? Which hosts can run this
  recipe on this repository? Which jobs were lost? Does a host run more build jobs than its slots?
- **First rule:** resource dependencies exist and have no cycles (`iacforge`, `src/iacforge/spec.py`,
  and again in `render.py` for dependencies implied by references)
- **Data:** 9 stack declarations in `iacforge` and virtual machine listings kept as test fixtures in
  `buildwatch`. No recorded job, so job examples must be invented or recorded from new runs
- **Placement:** a host is a material artifact, but a virtual machine is not. Decide this early.
  `buildwatch` lists container sandboxes in the same record as virtual machines, so that record means
  "a managed guest or sandbox"
- **Checked against the code, 26 December 2026:** the earlier question "which host can build this
  target?" cannot be answered. No source records a build target or what a host is able to build. One
  more source is unpublished. `build-tooling`, `lin-devvm`, `win-devvm` and `nonont1010/devenv` were not
  part of this check
- **Checked again before the build, 28 December 2026:** the nine stack declarations of `iacforge` hold
  32 resources, and none states a dependency. Their dependencies come from the properties that name
  another resource, which the tool turns into dependencies and checks for cycles a second time.
  `nonont1010/devenv` commits a lab profile with 4 host profiles and 14 build targets. It says which
  host profiles a target prefers. It names no host, and a preference does not say what a host is able to
  build. So the question about hosts and recipes can only be answered for the job queue of `buildwatch`:
  a host that has a path for the repository and accepts jobs. The job states, job classes and guest
  states are closed sets in the code of `buildwatch`. The module will be named `build-infrastructure`
- **OntoLogic:** no
- **Risk:** real data contains host names and addresses. Publish invented examples only. Coordinate with
  the modules planned in `mydevcli` ADR 0007

## Wave 3

### 8. AI trust testing (`ai-trust-testing`)

- **Sources:** `ai-testing-harness`, `security-controls` (AI overlays), `mydevcli`,
  `bilterm-visual-regression`
- **Terms:** target, test case, pillar, verdict, skip reason, request budget, injection task
- **Questions:** Which tests never ran on this target, and why? Which failures persist?
- **First rule:** a verdict that a test was met or not met has evidence holding a reply from the
  target. Two kinds of pass in `ai-testing-harness` test the harness itself and never call the target.
  The earlier proposal, that a skipped test states a reason, is already a rule in `assessment`
- **Reuse:** OWASP AI Testing Guide, MITRE ATLAS, NIST AI RMF. The harness itself cites only the first
- **Checked against the code, 26 December 2026:** `ai-testing-harness` has a catalog of 32 tests, of
  which 17 can run, and no saved run report. It calls a verdict a status. A report keeps only the
  target's name, so "the same target" is weak. `security-controls` and `mydevcli` were not part of
  this check
- **Waits for:** `assessment`, control assurance, and saved run reports
- **Data:** `bilterm-visual-regression` holds 48 recorded answers from a vision model about screenshots,
  with the right answers: 8 frames, 3 runs and 2 wordings of each question. It is one scene and one model
  version, so it shows the shape of a judged answer and little else

### 9. Authorship and factual fidelity (`authorship`)

- **Sources:** `casper`, `spooky`
- **Terms:** fact, draft, section, persona, author profile, modality, banned phrase, untraced sentence
- **Questions:** Which source fact supports this sentence? Which sentences have none?
- **First rule:** every sentence of a draft, other than frame sentences and the title, cites at least
  one fact, and each cited fact belongs to the fact model the draft was made from (`casper`,
  `src/casper/validator.py`). The check runs in every mode. It reports and does not block
- **Data:** no sentence-to-fact trace is committed. `spooky` holds 281 labelled texts, 141 written by
  people and 140 by AI, with their licences recorded
- **Waits for:** `assessment` and scholarly knowledge. The scholarly module's citations point at works,
  not at passages or facts, so this domain needs its own fact and passage terms
- **Checked against the code, 26 December 2026:** `spooky` has voice, persona and rewrite terms but no
  facts or citations, so the rule and both questions rest on `casper` alone. The two are separate
  codebases
- **Risk:** real author profiles are personal. Use invented ones

### 10. Equipment condition monitoring (`condition-monitoring`)

- **Sources:** unpublished. `hertzscape` was named here before. It is a general spectrum analyzer and
  holds none of these terms
- **Terms:** machine, telemetry channel, failure mode, alarm, alarm episode, detector, horizon, lead
  time, false-alarm budget, censored record, availability, performance, quality. No source has a sensor
  type
- **Questions:** Which alarm episodes came before a failure of the same machine within the horizon, and
  which were false? Was each failure detected, and how early? Which cannot be judged because the record
  ends too soon?
- **First rule:** an alarm episode counted as true has a failure of the same machine no later than the
  horizon after it. The earlier rule, effectiveness is availability times performance times quality,
  holds by construction, and only simulated data has the counts it needs
- **Data:** stored results for 328 units: 44 bearings from three public laboratory data sets and 284
  simulated turbofans. No single alarm is stored, and the data sets' terms of use are not recorded
- **Reuse:** the Common Core Ontologies already have sensor, pump, motor, bearing, measurement, act of
  maintenance, warning message and telemetry process. They lack failure, failure mode and the three
  effectiveness ratios. IOF Core and Maintenance (MIT licence), SOSA/SSN and QUDT are still to check
- **Waits for:** a decision on how IOF Core fits beside CCO. Both are middle tiers on BFO

## Later, or folded in

| Topic | Sources | Decision |
|---|---|---|
| Credential custody | `mgtls`; a second source is unpublished | Enforced rules, no recorded inventory. When it is needed, use `assessment` and the existing modules first. Only ever publish invented instances |
| Generative media | `audio-build-subsys`, `ai-audio-pipeline`, `tripo3d-build-subsys`, `blender-swarm-kit` | Add cost, provenance and quality checks to the existing modules; move media-neutral asset classes to Tier 2 |
| Model costs and routing | `token-finops`, `mad`, `metaharness` | A few classes in `agent-work`; prices are Tier 4 |
| Enterprise architecture | `nonont1010/ariadne` | Revisit after `compute-infra` |
| Laser fabrication | `kerf` | One repository and one machine; GPL-3.0 source |
| Diagrams and charts | `diagrams-as-code`, `lumagrid` | At most a small part of `information-asset` |
| Confined execution | `nonont1010/bilkrnl` | Its Lean proofs cover abstract models, not the code, and it uses no Verus. An earlier version of this row said otherwise. Its results can be recorded with `assessment` |
| Formal verification results | `bil`, `nonont1010/bilkrnl` | Not a domain. Proved, refuted, bounded only and unknown fit the verdicts of `assessment` with three additions: the bound a check reached, the counterexample trace, and the method. Neither source commits result records |
| Mapping a weakness or a technique to a control | unpublished | `control-assurance` maps controls to controls only. Add this mapping when one with a stated source exists. The one found states none |
| What an agent may do, and who approved it | `game-factory-gateway`; the strongest source is unpublished | Waits on a third party's licence terms. Until then put approval grants in `agent-capability` and gate results in `agent-work`, both using `assessment`. No source read so far records who approved |
| Asset licence and release gate | `game-factory` | Tier 2 already has licence, content hash, version and lock manifest. Add the gate itself: licence status, a clearance verdict through `assessment`, and withdrawal |
