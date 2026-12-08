---
name: klab-documentation-harvester
description: Build or update a k.LAB MkDocs handbook from the stack repositories. Use for cross-project synthesis, source-guide corrections, digital twin and command-line user guides, the language, scope and service reference, and Java or integrated Python developer documentation.
---

# Harvest the k.LAB handbook

Deliver an editable MkDocs project. Write for someone trying to do science with k.LAB, then for someone building on it. The agent reads, reconciles and writes the documentation. The bundled helper inventories evidence and prepares the site.

## Establish the edition

1. Identify the directory holding the stack checkouts and the intended handbook destination. Use a fresh project such as `klab-handbook` for the first edition. **`klab-docsite` and `klab-docs` are obsolete.** Exclude both from discovery, migration, citations and output. A later maintained edition is the baseline for its successor.
2. Read the maintained site's Markdown, navigation, configuration, theme overrides, styles, assets and editorial records before editing it. If the maintained source lives elsewhere, use that project as the starting point for the requested destination. A named, published-only edition can supply page organization, useful prose and existing URLs. Verify its claims against the owning stack projects.
3. Run `python <skill>/scripts/harvest.py init --site <site>`. On an existing MkDocs project this adds the missing harvest policy. For a custom-named MkDocs config, pass `--config-file <relative-path>` to `init`. On a new project it supplies a small buildable starting point. Use the existing site's dependency setup or the starter requirements.
4. Read the site's `harvest.yml` and `mkdocs.yml` (or its existing MkDocs config). Apply the user's current directions first. Audiences, ordered priorities, omissions and voice in `harvest.yml` guide selection and depth. A nonempty `editorial.structure` is a requested chapter outline. Implement it in MkDocs navigation while retaining useful page paths. Apply `editorial.appearance` to the theme options and site stylesheet. Empty directions preserve the site's authored choices. MkDocs YAML remains the source of the rendered navigation, title, theme and stylesheet selection.

## Read and reconcile the sources

Run `python <skill>/scripts/harvest.py scan --workspace <checkouts> --site <site>`. Read the change list and coverage notices. The first inventory includes the whole configured corpus. On subsequent runs review changed evidence, new projects, affected pages, local editorial edits and policy changes. An unchanged scan can still require a handbook revision.

Use the [source and audience guide](references/source-guide.md) to trace claims to their owners. Group documents by the reader's question across projects. Read the relevant sections, follow links to contracts, examples, tests and figures, and distinguish implemented behavior, release status and design intent. Account for each configured project and each major topic. Record a disposition for related material that is duplicate, internal, superseded or outside this edition.

Correct a demonstrably stale or contradictory original guide in the checkout that owns it. Preserve its technical detail, authorial intent, unrelated edits and repository conventions. Then synthesize the verified account for the handbook. A site-only or audit request sets a narrower scope. Record source gaps, unresolved conflicts and edits that require a checkout the agent cannot write.

Maintain a separate **Python developers** chapter from the integrated client and a **Notebooks** chapter for external readers. Use the verified target commit, installed public API and scientific qualification record. Ship a downloadable notebook with its portable inputs, run it in a fresh kernel and record which live examples passed. Follow the [Python and notebook procedure](references/python.md).

## Write the edition

- Open the landing page with the k.LAB philosophy and the rationale for a semantic commons. Show why a shared worldview, independently maintained contributions and traceable observations matter through one scientific question. Lead straight from that question into Modeler and the first observation. Use the site's `editorial.landing` direction when provided.
- Maintain a **Command line** page in **Get started**. Cover the installed `klab` launcher, interactive and one-shot use, certificates, local services, k.Actors files and synchronized URNs, and status and log commands. Use the [CLI evidence and verification checklist](references/source-guide.md#command-line) and keep the page reachable from Modeler setup and behavior execution.
- Give **Digital twins** a prominent user chapter after getting started. Show what a user works with, how to select the focal twin, subject and observer, how to inspect a result, and how access and persistence affect returning to or sharing it. Connect it to the first observation and the Runtime reference. Include an **Agent-based modeling** subsection with a worked k.IM binding and communicating k.Actors behaviors. Follow the [agent-based modeling guidance](references/handbook-reference.md#agent-based-modeling) for examples and verification.
- Place **Reference** immediately before **Java developers** in the default navigation. Give languages, scopes and services distinct entries. For each operational service, publish a substantive overview, a public API section, configuration and a web API description. Use the [reference authoring guide](references/handbook-reference.md) for service evidence, typed worldview declarations, k.IM action semantics and observable names. Apply these rules to source guides, context packs and both existing and new handbook examples. For predicate declarations, apply the [parent and implication checks](references/handbook-reference.md#check-kwv-predicate-parents-and-implications). Use the maintained site's explicit outline for edition-specific changes.
- Organize around tasks such as choosing an observable, establishing a context, interpreting a result, publishing a model or extending k.LAB. Join evidence from the services, the IDE and the relevant provider on the same page when they explain one task. Give prerequisites, the action, the observable outcome and any consequential limitation.
- Give developers their own language-specific entry points. Lead with Java. Share a conceptual explanation across languages and use the actual client API and idioms for each worked example. Expand the small starter into the requested coverage.
- On an update, reconcile the previous page section by section. Keep sound human-written explanations, examples, slugs, anchors and styling. Change stale claims, merge duplicate accounts and integrate new material once. A missing repository or a moved source triggers investigation. Retire a public instruction only on evidence, and preserve a route from a moved page if readers depend on its URL.
- Keep a compact page-to-evidence map in `.harvest/coverage.md` outside the published docs. Record owning repository, file, heading or symbol, revision or worktree digest, reader task and any open gap. Group related omissions by reason. Add cited code, tests and assets to `sources.evidence` so their changes appear on the next scan. The [maintenance procedure](references/maintenance.md) gives examples and the acceptance rules.

## Verify and finish

Rescan after upstream corrections or evidence configuration changes. Review the site diff and render it with `python -m mkdocs build --strict -f <site>/mkdocs.yml`, using the actual config filename. Follow the landing page into Modeler and a twin. Check that the service entries expose all four subjects, that documented HTTP methods and paths resolve to controller mappings, and that reader paths, anchors, images and examples work. Run a focused example or owning test for changed technical instructions where possible. Record the scope of any unverified claim or example.

After reconciling the pending changes and passing validation, run `python <skill>/scripts/harvest.py accept --site <site>`. A partial editorial pass leaves the broader inventory pending. Report the handbook path, major reader-facing changes, original guides revised, checks performed and outstanding coverage. Local build artifacts suffice for a build/update request.
