# Candidate domains

Terms and rules below were found in the named repositories. BFO placements are proposals to test with
the reasoner. Repositories are under `github.com/bsommers` unless another owner is shown.

## Wave 1

### 1. Agent work orchestration (`agent-work`)

Work items, leases, attempts, handoffs and progress events when several agents share a queue.

- **Sources:** `iwq`, `iwq-umbrella`, `iwq-dispatcher`, `build-tracker`, `gantt-swarm-tracker`,
  `mad`, `coordinator`, `nonont1010/meta-dev-trackers`, `game-factory-gateway`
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
- **Data:** progress events only. No recorded claim, lease, expiry or handoff was found, so lease examples
  must be invented or recorded from new runs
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

- **Sources:** `PostOffice`, `mcp-mqtt`, `bil` (QoS 2 model)
- **Terms:** broker, topic, topic filter, route, source schema, verdict, dead-letter queue, circuit
  state, publish and subscribe allowlist
- **Questions:** Where does a message on this topic go? May this client publish here? Which rule
  rejected it?
- **First rule:** an empty allowlist permits nothing (`mcp-mqtt`, `src/mcp_mqtt/config.py`)
- **Data:** 7 conformance vector files in `PostOffice`
- **Reuse:** IOF Core for equipment; MQTT 5.0 and Sparkplug B as references
- **OntoLogic:** maybe, for conflicts between routes and allowlists. `bil` already covers protocol states
- **Also serves:** the IoT domain on the `BFO-4-tier` roadmap

### 6. Agent tools and capabilities (`agent-capability`)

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
- **Terms:** host, guest, hypervisor, stack, resource, depends on, build slot, job state, provider
- **Questions:** Which host can build this target? What depends on this resource? Which jobs were lost?
- **First rule:** resource dependencies exist and have no cycles (`iacforge`, `src/iacforge/spec.py`)
- **Placement:** a host is a material artifact, but a virtual machine is not. Decide this early
- **OntoLogic:** no
- **Risk:** real data contains host names and addresses. Publish invented examples only. Coordinate with
  the modules planned in `mydevcli` ADR 0007

## Wave 3

### 8. AI trust testing (`ai-trust-testing`)

- **Sources:** `ai-testing-harness`, `security-controls` (AI overlays), `mydevcli`,
  `bilterm-visual-regression`
- **Terms:** target, test case, pillar, verdict, skip reason, request budget, injection task
- **Questions:** Which tests never ran on this target, and why? Which failures persist?
- **First rule:** a skipped test states a reason (proposed from the harness's `skip_reason` field)
- **Reuse:** OWASP AI Testing Guide, MITRE ATLAS, NIST AI RMF
- **Waits for:** `assessment`, control assurance, and saved run reports
- **Data:** `bilterm-visual-regression` holds 48 recorded answers from a vision model about screenshots,
  with the right answers: 8 frames, 3 runs and 2 wordings of each question. It is one scene and one model
  version, so it shows the shape of a judged answer and little else

### 9. Authorship and factual fidelity (`authorship`)

- **Sources:** `casper`, `spooky`
- **Terms:** fact, draft, section, persona, author profile, modality, banned phrase, untraced sentence
- **Questions:** Which source fact supports this sentence? Which sentences have none?
- **First rule:** in strict mode every sentence traces to a known fact (`casper`,
  `src/casper/validator.py`)
- **Waits for:** `assessment` and scholarly knowledge, which share source and citation
- **Risk:** real author profiles are personal. Use invented ones

### 10. Equipment condition monitoring (`condition-monitoring`)

- **Sources:** `hertzscape` for signals. Most other evidence is unpublished
- **Terms:** machine, sensor, telemetry channel, failure mode, alarm, horizon, availability,
  performance, quality
- **Questions:** Which alarms came before a failure, and which were false?
- **First rule:** effectiveness is availability times performance times quality
- **Reuse:** IOF Core and Maintenance (MIT licence), SOSA/SSN, QUDT
- **Waits for:** a decision on how IOF Core fits beside CCO. Both are middle tiers on BFO

## Later, or folded in

| Topic | Sources | Decision |
|---|---|---|
| Credential custody | `mgtls` | Good terms, no data. Only ever publish invented instances |
| Generative media | `audio-build-subsys`, `ai-audio-pipeline`, `tripo3d-build-subsys`, `blender-swarm-kit` | Add cost, provenance and quality checks to the existing modules; move media-neutral asset classes to Tier 2 |
| Model costs and routing | `token-finops`, `mad`, `metaharness` | A few classes in `agent-work`; prices are Tier 4 |
| Enterprise architecture | `nonont1010/ariadne` | Revisit after `compute-infra` |
| Laser fabrication | `kerf` | One repository and one machine; GPL-3.0 source |
| Diagrams and charts | `diagrams-as-code`, `lumagrid` | At most a small part of `information-asset` |
| Confined execution | `nonont1010/bilkrnl` | Already proved in Lean and Verus |
| What an agent may do, and who approved it | `game-factory-gateway`; the strongest source is unpublished | Waits on a third party's licence terms. Until then put approval grants in `agent-capability` and gate results in `agent-work`, both using `assessment` |
| Asset licence and release gate | `game-factory` | Tier 2 already has licence, content hash, version and lock manifest. Add the gate itself: licence status, a clearance verdict through `assessment`, and withdrawal |
