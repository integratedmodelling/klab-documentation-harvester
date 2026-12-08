# Finding the owner of a claim

Use the current checkouts and the edition's priorities. These entry points locate evidence. Their presence alone does not establish feature availability.

| Reader question | Start here | Check before publishing |
| --- | --- | --- |
| Why share scientific knowledge by meaning, and what does a user do with it? | Services `docs/KLAB.md` and `docs/presentations/SEMANTIC_COMMONS.md`; IDE `docs/DIGITAL_TWINS.md` | Connect the philosophy to a concrete observation in a twin. Check the current UI, rights and persistence policy. |
| What does a language, scope or operational service promise? | [Reference authoring guide](handbook-reference.md) | Verify syntax, public API, configuration and web bindings against their respective owners. |
| What does k.LAB observe, and how do I interpret the result? | `klab-services/README.md`, `docs/KLAB.md`, `docs/OBSERVABLES.md`, `docs/OBSERVATION.md`, `docs/DIGITALTWINS.md`, `docs/PROVENANCE.md` | Distinguish the requested meaning, observation context, computed result, dataflow and provenance. Trace the visible outcome through the IDE or a supported client. |
| How do I get started in the IDE? | `klab-ide/README.md`, `docs/GETTING_STARTED.md` and `docs/IDE.md` in that checkout | Use current product labels, permissions, service prerequisites and a repeatable first task. Check screenshots against the documented edition. |
| How do I model or contribute knowledge? | Services guides on k.IM, observables, ontology language, observation strategies, resources and k.Actors | Identify the file type, a working example and what the user sees after validation or publication. Check grammar, example and execution support separately when the guide distinguishes them. `klab-services/docs/AGENTS.md` describes k.Actors. Repository-root `AGENTS.md` gives contributor instructions. |
| Which identities and data providers can I use? | `docs/AUTHORITIES.md`, `docs/COMPONENTS.md`, then every selected `klab.authority.*` and `klab.component.*` checkout | Check the provider's registration, supported identifiers or protocols, access conditions, version coverage and actual examples. Inventory local forks and document shared capability once. |
| How does Java code use or extend k.LAB? | Services `klab.core.api`, `klab.core.common`, CLI/client examples, `docs/SCOPES.md`, component/provider READMEs and extension examples | Use public contracts and actual dependencies. Follow one operation from setup, identity and scope to the result. Inspect the owning implementation or test when an interface leaves behavior open. |
| What does another configured project contribute? | Its project overview, documentation tree, examples and entry points | Identify the specific user task or extension contract it owns, and link it into the relevant chapter. |

For example, the taxonomic authority guide explains that an accepted taxon code is meaningful within a particular dataset release. On a user page, explain how to interpret the code in the worldview's selected release. On a provider-development page, cite the matching identity contract and test. Read the provider's current guide before giving a lookup example or promising search, hierarchy or codelist support.

Use working examples to establish exact spellings, parameters, imports and units. A transport DTO, proposed grammar, mock service or passing simulator test establishes only what that artifact exercises. Check edition-specific installation, release and service claims in the owning project. Distinguish, for example, instructions for the services stack from those for an older k.LAB release.

For a full handbook, cover getting started, observing and interpreting, modeling and publishing, using the IDE, authorities and components, and developer integration wherever evidence permits. The YAML priorities control how much space each receives. Cross-link recurring concepts. Favor a short definition and a worked task over a second copy of an architecture narrative.

## Command line

Start with `klab-services/klab.cli/README.md` for the reader workflow. Check `KlabCLI`, `TerminalSession`, `ActorExecution`, and `TerminalLogs` for command names, arguments, state, exit codes, and local or remote routing. Check `klab-ide/conveyor.conf` for the installed launcher name. The relevant tests are `KlabCLITest`, `ActorExecutionTest`, `TerminalDiagnosticsTest` and `CertificateAuthenticationTest`.

Show how to confirm service readiness, run one script file or synchronized test case, and diagnose a failure with `?` and `log`. State which commands require a local distribution, when it starts automatically, and which actions require an authorized certificate. Keep one-shot exit codes separate from interactive shell behavior. Verify help and a read-only command through the launcher where possible. Record whether live actor execution, service logs and installer behavior were checked against this edition.

For software distributions, trace `klab stack` through `TerminalStackCommands`, `StackImpl` and `StackImplTest`. Show how to copy a tag from `stack list`, verify installed or published files, synchronize the distribution and remove its local copy. Document how `stack use` saves a local build for future service starts and how `stack list` marks that build. Check the service shutdown prerequisite, retention of older builds and read-only access to the published catalog. Use `EngineImplTest` to verify startup honors the saved selection and `KlabCLITest` to verify that scripts and tests emit the standard-error notice when starting services automatically.
