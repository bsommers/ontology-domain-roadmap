# Candidate domains

Terms and rules below were found in the named repositories. BFO placements are proposals to test with
the reasoner. Repositories are under `github.com/bsommers` unless another owner is shown.

## Wave 1

### 1. Agent work orchestration (`agent-work`)

Work items, leases, attempts, handoffs and progress events when several agents share a queue.

- **Sources:** `iwq`, `iwq-umbrella`, `iwq-dispatcher`, `build-tracker`, `gantt-swarm-tracker`,
  `mad`, `coordinator`, `nonont1010/meta-dev-trackers`
- **Terms:** idea item, lease claim, lease owner, lease epoch, heartbeat, reaped, requeued, dead
  letter, dispatch plan, execution result
- **Questions:** Who holds this item, under which epoch? Which items were reaped or dead-lettered, after
  how many attempts? What blocks this item?
- **First rule:** a change to a leased item must come from its current owner with the current epoch
  (`iwq`, `src/iwq/store.py`, `_assert_lease`)
- **Placement:** work item is a plan; attempt is a process; lease is prescriptive information that
  permits, not a quality of the worker
- **Reuse:** PROV-O. Extends `sd:WorkItem` and `sd:AgentSoftware`
- **OntoLogic:** yes. Lease, retry and handoff policies can conflict
- **Risk:** the source tools use different status names. Mapping them is the real work

### 2. Code weakness findings (`code-weakness`)

Scanner findings, taint paths, suppressions, and how well detectors do on labelled samples.

- **Sources:** `flowscope`, `kaleidoscan`, `synth`, `security-skills`
- **Terms:** finding, scan run, code flow step, source, sink, sanitizer, fingerprint, suppression,
  gate result, declared capability, positive and negative sample
- **Questions:** Which findings from different scanners are the same defect? Which CWEs does a scanner
  claim but miss? Which suppressions have expired?
- **First rule:** findings from different scanners merge only if their CWE sets are equal and not
  empty, the path matches and the lines are at most 3 apart (`kaleidoscan`, `kaleidoscan/types.py`)
- **Placement:** a weakness is a feature of source code, which is information, so it cannot be a BFO
  disposition of a material thing. Settle this first
- **Reuse:** SARIF 2.1.0, CWE, CAPEC
- **OntoLogic:** no. These are data checks
- **Risk:** the corpus is synthetic. Keep code review itself in software delivery

### 3. Control assurance (`control-assurance`)

Security controls, baselines, overlays, implementation claims, assessments and evidence.

- **Sources:** `security-controls`, `security-assurance`, `secure-design-patterns`
- **Terms:** control, control family, parameter, baseline, overlay, tailored rule, effective control,
  implementation narrative, assessment result, POA&M item
- **Questions:** Which controls apply for this baseline and overlay? Which have neither an
  implementation nor a POA&M item? Which were marked satisfied by something other than a person?
- **First rule:** controls AT-3, PE-3, PM-9 and PS-6 may be marked satisfied only by a human assessor
  (`security-assurance`, `policies/oscal/ssp_gate.rego`)
- **Placement:** a control is prescriptive information; its implementation is a process or disposition
- **Reuse:** OSCAL, NIST OLIR relations, SKOS, SSSOM
- **OntoLogic:** yes. Overlays can contradict each other
- **Risk:** the NIST catalog is a document, not an ontology. Load controls as Tier 4 individuals, not
  as 1,189 classes. Align with any earlier unpublished model before starting

### 4. Scholarly knowledge (`scholarly`)

Papers, passages, concepts, citations and reading state.

- **Sources:** `reading-list`, `reading-db`, `ai-curriculum-db`
- **Terms:** document, semantic chunk, concept definition, taxonomy node, author, institution, cites,
  reports on, reading status, priority
- **Questions:** Which unread papers are cited by something already read? Which articles report on a
  paper that is missing from the corpus?
- **First rule:** proposed, not found in code: a "reports on" link points to a paper, and that paper
  has an identifier
- **Data:** the largest set found. `ai-curriculum-db` has 1,659 nodes and 9,173 edges
- **Placement:** documents and concepts are information; reading status is a record about a reader and
  a document
- **Reuse:** SKOS, Dublin Core, FaBiO and CiTO
- **OntoLogic:** no
- **Risk:** authors are plain name strings, so two people can share a node. Concept links were assigned
  automatically: load them as annotations with a source, not as facts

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

- **Sources:** `dfind`, `mcp-forge`, `swe-skills-2`, `iwq-dispatcher`. The best data is unpublished
- **Terms:** tool, MCP server, entry point, platform, capability claim, evidence grade, verification
  command
- **Questions:** What provides this capability on this platform? Which claims lack evidence?
- **First rule:** proposed: a capability described as operational has evidence that points to a real file
- **Placement:** what a tool *can do* is not a CCO agent capability, because software is not an agent in
  CCO. Model the claim as information about the software
- **OntoLogic:** yes, for tool permission policies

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

- **Sources:** `ai-testing-harness`, `security-controls` (AI overlays), `mydevcli`
- **Terms:** target, test case, pillar, verdict, skip reason, request budget, injection task
- **Questions:** Which tests never ran on this target, and why? Which failures persist?
- **First rule:** a skipped test states a reason (proposed from the harness's `skip_reason` field)
- **Reuse:** OWASP AI Testing Guide, MITRE ATLAS, NIST AI RMF
- **Waits for:** `assessment`, control assurance, and saved run reports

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
- **Waits for:** the owner's approval to publish, and a decision on how IOF Core fits beside CCO. Both
  are middle tiers on BFO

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
