# Writing the handbook reference

Use the opening question to connect philosophy and practice. For instance, two rainfall products can cover the same region while describing different quantities or time intervals. Explain how a shared worldview makes a question computable, how providers retain custody and attribution, and how the evidence in a twin lets a reader judge a result. Ground this account in `klab-services/docs/KLAB.md` and the semantic commons presentation. Link directly to the IDE setup and first observation.

Give digital twins a chapter a scientist can use independently of Java. Follow one twin from creation or reopening through focus, observer, geometry and a completed activity. Explain which visible control selects the destination and which selects the bearer. Distinguish reading, submitting and deleting, and give the supported persistence and restart behavior. Consult the IDE twin guide, the Runtime views, `DIGITALTWINS.md`, `PERSISTENT_TWINS.md` and the persistence enum. Check the deployed edition against the supported composition profiles.

## Deploy a project for a decision

Maintain `digital-twins/project-deployment.md` as the first page in the
**Digital twins** chapter. Link it from the twin overview, the command line
and the topology guide. Use a single case such as deciding where to survey
a watershed. Give the reader an end-to-end path from a saved k.IM project to
one working twin, then show how to read the evidence and return to its URL.

- Start with the decision, the outputs and their prerequisites. Show the
  direct deployment mode, persistence, the root namespace and the role of
  `@init`. Explain what a successful deployment looks like.
- Verify preview, extent selection and confirmation against
  `RuntimeDeploymentForm`, the IDE project-drop path in `WorkspaceEditor`,
  and `TerminalSession` with `TerminalTwinDeployment`.
- Check configured and deploy-time dependency lists, precedence, visibility
  and retained revisions against `DigitalTwinDefinition`,
  `ProjectTwinDeployments`, `ServiceContextScope` and the owning tests.
  Qualify availability against the Runtime and client builds.
- Show a resulting observation and how to assess its provenance or summarize
  it with a table. Link to the access, guest publication, template and
  federation guidance when those choices matter.

Use `klab-services/docs/DIGITAL_TWIN_DEPLOYMENT.md` and `DIGITALTWINS.md` as
the user-facing source guides. Keep their direct-deployment path prominent
when updating the handbook and record verification and any release gaps.

## Digital twin configurations and topologies

Maintain one illustrated decision guide at `digital-twins/topologies.md` in
**Digital twins**, after the direct deployment guide and twin overview. Link it from the first observation,
the Java guide and Runtime reference. Keep its tasks and anchors stable on
updates. Use the starter for new sites. Reconcile edited sites in place.

Lead with one change a reader can trace, such as a survey correction in a
river basin. For each arrangement name the writer, the recipients of the
next change, the link the reader should save and a check they can perform.
Give scientists a complete path before introducing code.

1. Contrast two users of one working record with a guest reading a published
   report. Show what a change of focus or observer does within the record.
2. Follow two launches of one project. Show independent initialization and
   the live parent with read-only inheritance and private outputs. Separate
   template version changes from ordinary updates to a parent. Check extent,
   lifetime, trust boundary, model visibility and supported nesting depth.
3. For a federation, trace a numerical result to two aligned inputs and
   identify the owner of the output. Check both the header view and the
   prerequisites for executable, retained computation. Carry a shared storm
   through two regional views. Identify where deduplication happens, what a
   watch delivers and which observation can perceive a modeled phase.
4. Give developers a valid manifest fragment and a small Java example with
   explicit host, request identity, retry and refresh. Check published-route
   access, group and individual approvals, downstream use of results, Hub
   delegation and when CDS is needed. Separate the supported service build
   from the client an operator actually supplies.

Check `klab-services/docs/DIGITALTWINS.md`, `DIGITAL_TWIN_DEPLOYMENT.md`,
`DIGITAL_TWIN_COMMUNICATION.md`, `FEDERATED_TWINS.md` and
`TWIN_LINK_PERMISSIONS.md` against the evidence globs. Use
`ProjectTwinDeploymentTest`, `ClientTwinCompositionTest` and
`FixedHostCompositionRecoveryTest` to qualify examples. Recheck IDE,
Resources and CLI labels. Pin public source links to a verified revision
and record any additional worktree evidence privately.

Keep the editable diagrams under `docs/media/twins/`. Use local SVGs with
titles, descriptions, meaningful Markdown alternatives and text explaining
the outcome. Label launch, publication, read-only and ongoing paths. Show
overlapping sources and the owner of a calculation unambiguously. Render
offline and at a phone width. Check every diagram, local anchor and snippet.
Never overwrite a maintained site's custom content on initialization.

## Agent-based modeling

Maintain **Agent-based modeling** as a child of **Digital twins** in the default handbook. Give a modeler one interaction to reproduce, such as a field observer acknowledging a storm warning. Pair a k.IM `@bind` declaration with a complete k.Actors receiver and a caller or event handler. Use the same behavior URN, message class, payload and reply throughout. Show how to activate them in one twin, what the reader will observe, and what happens when discovery finds nobody.

- Explain when to bind a full behavior to an individual with agent semantics, a read-only task to an observation, or a root behavior or task at twin creation. Check definition precedence, post-commit activation and preserving restart.
- Trace a committed notification and a direct exchange. Verify canonical event names, semantic event phases and modeled time against the edition's Runtime. Show the difference between the root actor's `self` and `context.current()` inside an observation actor. Cover perception, monitoring and contact grants, stable references, current messaging handles, and the delivery guarantees of `tell`, `ask` and retained events. Check cohort membership notifications and cohort broadcast separately.
- Start in `klab-services/docs/` with `AGENT_COMMUNICATION.md`, `AGENTS.md`, `KIM.md` and `PERSISTENT_TWINS.md`. Follow their claims to `ObservationBehaviors`, `ContextEvent`, `AgentDirectory`, the core actor verbs and `tools/validation/ContextBehaviorLiveCheck.java`. Read the current grammar and owning tests. Parse the examples, check handler dispatch and outcomes where possible, and record which revision and kind of verification support the page. A worktree ahead of a release needs an explicit compatibility note.

## Observation tables

Maintain **Observation tables** under **Digital twins** and link to it from the result guide.
Begin with a scientific question the reader can answer with counts or percentages over a focused
study area. Pair a small, complete `define table` namespace with a short k.Actors request using
the same qualified name. Explain the cut boundary, Missing versus Empty versus zero, and how to
print or export the captured result. Include a small polygon example with complete native
discovery, fractional membership, explicit overlap and Outside policies, and a physical-area
or weighted-mean measure. Explain why an overlap total uses the union. Keep the examples short and link to
`klab-services/docs/TABLES.md` for the full definition reference and
`klab-services/docs/TABLES_IMPLEMENTATION.md` for Java, HTTP and the typed result.

Check the authored map against `NumericTablePlan` and the executable k.IM examples, and trace
submission and output through `TableModel`, `CoreActorLibrary` and `ObservationTableResult`.
Verify polygon membership and physical measures using `SpatialTableReducer` and `TableCellGeometry`.
Check Modeler submission and actor focus against the selected edition. Verify any claims about
new reductions or time selection against the owning Runtime before giving readers an example.

## Languages and scopes

For a language entry, describe the question it answers, where the source lives, the main constructs, a small annotated example and how a reader can check its result. Follow the authoritative grammars in `klab-languages` and the paired Services guides. Cover observable expressions, worldview ontologies, k.IM models, observation strategies and k.Actors. Identify embedded languages and output representations where they affect the author's task. Check both the grammar registration and the project storage rules for filename extensions. Verify execution support independently of parser acceptance.

When writing or harvesting a typed `.kwv` declaration, resolve its keyword and proposed parent against the edition's root-domain `is core` bindings. Prefer `process WaterFlow;` when the plain parent only repeats the process type. The root declares `imod:Process` as the alias for `odo:Process`, so naming it adds no meaning to WaterFlow. In the same hydrology ontology, keep `process Runoff is hydrology:WaterFlow;` because it records a scientific distinction. Apply this review to examples copied from the previous edition as well as newly generated ones.

Read the entire parent expression before shortening it. Keep a bearer in `is imod:Temperature of earth:WaterBody`, a narrower type in `quality LeafAreaIndex is imod:Ratio;`, and any containment expressed by `within`. Preserve the declaration's other clauses, root alias definitions and deliberate equivalences. A matching local name alone cannot establish redundancy. Consult the owning worldview, `klab-services/docs/ONTOLOGY_LANGUAGE.md` and §7.4 of `klab-services/llm/DOMAIN_CONTEXT_PACK.md` when a binding is uncertain.

Explain service, user, session and context scopes. Show the difference between selecting a subject or an observer in one twin and opening another twin. Carry this through permissions, service discovery, cross-service requests, and scope versus twin lifetime. Trace the public scope interfaces, reference client and Runtime ownership.

### Check k.WV predicate parents and implications

Explain that predicate `inherits` declares a taxonomic parent. A predicate's
`implies` clause can attribute another predicate on the same bearer and trigger
characterization. Verify the distinction against the worldview language guide,
the consequence engine contract and the LAND mediation rules before writing.

### Check k.IM model actions and names

Read `Kim.xtext` at `ModelStatement` and `ModelAction`, `klab-services/docs/KIM.md` and the edition’s expression and occurrence guides. Check whether a bracketed expression is a source before `as`, a scalar assignment, a procedure, or a change rate. Preserve these distinctions when revising an upstream guide, the LLM context and a previous handbook edition.

- A quality formula belongs in `set to [value]`. The first observable is the default output. Give a two-state example when explaining why one scalar expression can produce different values across the observation geometry.
- `do [action]`, and a bare expression in action position, denote one invocation with no scalar return. In a process, use `set storage to [value]` for individual states of a declared quality that it affects or creates. For a change rate the grammar is `integrate storage as [rate]`. Establish the target, its role among outputs or dependencies, its unit and the time basis.
- A stated `named` alias is the expression identifier. For a simple unnamed concept, use the namespace-free lower snake case code name. `hydrology:WaterBalance` can be targeted as `set water_balance to [value]` without an alias. Give complex or colliding ports distinct legal aliases. Check `ObservableSyntaxImpl.codeName`, `SemanticSyntax.ConceptData.codeName` and `GroovyProcessor` before generalizing to other forms.
- Verify model action examples by parsing **and** inspecting their adapted kind, bound target and diagnostics. Trace the portable Resolver call to the Runtime executor. For `do`, check the invocation count on an observation with multiple states, the whole-observation bindings and retry behavior. For `integrate`, check the time basis of the numeric rate, the prior stock, unequal time steps, first creation and accumulation after restart. In Services, start with `TemporalProcessIntegrationTest`, `ProcedureExecutor` and `TemporalScalarExecution`. Identify the build that supplied the evidence when publishing ahead of a release.

## Operational services

Discover the services shipped by the configured edition. The base stack runs Resources, Reasoner, Resolver and Runtime. The Engine is the client orchestrator. A service type reserved for future discovery does not establish a deployed server. Provide the following four entry points for every operational service, using named sections on a short page or child pages under a dedicated overview:

| Entry | What the reader should be able to do | Evidence |
| --- | --- | --- |
| Overview | Identify what the service owns, how a real request reaches it, its inputs, outcomes, dependencies and diagnostic boundaries. | Domain guide and service implementation. |
| Public API | Select an interface and operation, the correct scope, accepted inputs, result type, failure or asynchronous behavior. | Public interface, reference client and focused tests. |
| Configuration | Find the service's configuration, distinguish startup options, persisted YAML and administrator settings, and verify an effective change. | Startup options, configuration loader/model, settings declarations and consumers. |
| Web API | Build a request using the service root, HTTP verb, route, access/scope, request and response. For a job, explain how to check and retrieve the result. | Match the controller annotation, path constant, class-level mapping and implementation. Link to the deployed OpenAPI description where enabled. |

Group shared discovery, authentication, settings and job semantics once. Link to them from service-specific contracts. Prefer a small working request and a set of representative operations over an unchecked list of constants. Include service-specific configuration and HTTP details even when the Java interface wraps both. Track the grammars, controllers, constants, settings and provider files supporting the reference in the site's `sources.evidence`. On an update, revisit every affected reader entry, including a common contract shared by all four services.
