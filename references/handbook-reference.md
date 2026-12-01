# Writing the handbook reference

Use the opening question to connect philosophy and practice. For instance, two rainfall products can cover the same region while describing different quantities or time intervals. Explain how a shared worldview makes a question computable, how providers retain custody and attribution, and how the evidence in a twin lets a reader judge a result. Ground this account in `klab-services/docs/KLAB.md` and the semantic commons presentation. Link directly to the IDE setup and first observation.

Give digital twins a chapter a scientist can use independently of Java. Follow one twin from creation or reopening through focus, observer, geometry and a completed activity. Explain which visible control selects the destination and which selects the bearer. Distinguish reading, submitting and deleting, and give the supported persistence and restart behavior. Consult the IDE twin guide, the Runtime views, `DIGITALTWINS.md`, `PERSISTENT_TWINS.md` and the persistence enum. Treat distributed composition proposals separately from capabilities in the edition.

## Languages and scopes

For a language entry, describe the question it answers, where the source lives, the main constructs, a small annotated example and how a reader can check its result. Follow the authoritative grammars in `klab-languages` and the paired Services guides. Cover observable expressions, worldview ontologies, k.IM models, observation strategies and k.Actors. Identify embedded languages and output representations where they affect the author's task. Check both the grammar registration and the project storage rules for filename extensions. Verify execution support independently of parser acceptance.

Explain service, user, session and context scopes. Show the difference between selecting a subject or an observer in one twin and opening another twin. Carry this through permissions, service discovery, cross-service requests, and scope versus twin lifetime. Trace the public scope interfaces, reference client and Runtime ownership.

## Operational services

Discover the services shipped by the configured edition. The base stack runs Resources, Reasoner, Resolver and Runtime. The Engine is the client orchestrator. A service type reserved for future discovery does not establish a deployed server. Provide the following four entry points for every operational service, using named sections on a short page or child pages under a dedicated overview:

| Entry | What the reader should be able to do | Evidence |
| --- | --- | --- |
| Overview | Identify what the service owns, how a real request reaches it, its inputs, outcomes, dependencies and diagnostic boundaries. | Domain guide and service implementation. |
| Public API | Select an interface and operation, the correct scope, accepted inputs, result type, failure or asynchronous behavior. | Public interface, reference client and focused tests. |
| Configuration | Find the service's configuration, distinguish startup options, persisted YAML and administrator settings, and verify an effective change. | Startup options, configuration loader/model, settings declarations and consumers. |
| Web API | Build a request using the service root, HTTP verb, route, access/scope, request and response. For a job, explain how to check and retrieve the result. | Match the controller annotation, path constant, class-level mapping and implementation. Link to the deployed OpenAPI description where enabled. |

Group shared discovery, authentication, settings and job semantics once. Link to them from service-specific contracts. Prefer a small working request and a set of representative operations over an unchecked list of constants. Include service-specific configuration and HTTP details even when the Java interface wraps both. Track the grammars, controllers, constants, settings and provider files supporting the reference in the site's `sources.evidence`. On an update, revisit every affected reader entry, including a common contract shared by all four services.
