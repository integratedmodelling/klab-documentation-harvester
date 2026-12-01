# Maintaining an edition

## Configure the source inventory

`harvest.yml` belongs to the site. `sources.projects` selects sibling directory names with shell globs. Matching projects need Git checkouts, including linked worktrees. Discover each match on every run. `sources.exclude_projects` filters local duplicates or sources intentionally outside the edition. Both obsolete documentation repositories and the harvester itself are excluded.

`documents`, `exclude_paths` and per-project `evidence` are case-sensitive glob patterns on forward-slash paths relative to the repository. An asterisk can span directory separators. `exclude_directories` matches complete directory names. The default scans tracked files and untracked, non-ignored files from the current worktree. A worktree digest covers the bytes read and can include local edits. Record the Git revision and any local changes before describing a feature as released.

Add implementation or illustration files when their contents support public guidance. These entries track the context scope contract and an observation lifecycle figure.

```yaml
sources:
  # Other source settings stay in this mapping.
  evidence:
    klab-services:
      - klab.core.api/src/main/java/org/integratedmodelling/klab/api/scope/ContextScope.java
      - docs/diagrams/observation-lifecycle.drawio.png
```

Use the scan to prioritize reading. For a first edition, group the inventory by topic and owner. For an update, use the marked paths (`+`, `~`, `-`) and the page map to find affected sections. Follow cross-project dependencies, including a changed provider contract behind an unchanged overview. Look beyond the scanned formats when the project points to relevant examples, figures or embedded guides. Add their paths to the inventory when they become recurring evidence.

## Reconcile a maintained site

Read the current page before revising it. Compare its claims and examples with the source evidence, and compare the requested chapter outline with the existing navigation. Preserve useful original explanations, hand edits and styling. If a checked-out guide conflicts with a public contract, verify both on the same version, correct the original documentation in its owning repository, then incorporate the change in the handbook. Keep the source correction focused enough for that project's maintainer to review. Respect a site-only request and record the upstream correction needed.

Use `.harvest/coverage.md` for the editorial record. Group sources that explain one reader task, and record the reason for leaving internal material out of an edition.

| Page or disposition | Reader task / decision | Evidence | Edition / open work |
| --- | --- | --- | --- |
| `guide/observations.md` | Interpret an observation in context | `klab-services/docs/KLAB.md` (“Introduction”) and `klab-services/docs/PROVENANCE.md` | Record the source pin or local digest used for this edition. |
| Internal only | Resolver performance tuning | `klab-services/docs/RESOLUTION_PROFILING.md` | Revisit if the intended audience expands to service operators. |

Record a renamed or retired source and its replacement. Check independent evidence before withdrawing guidance. When upstream material disappears, a human-authored page may remain accurate. Retain the origin and license of reused figures, copy them into the site's asset tree where permitted and make links portable. A public source link can use a verified remote and revision. Local paths and editorial notes belong in the private-to-the-build record.

## Complete the review

`scan` writes `.harvest/pending.json` and leaves the reviewed inventory untouched. It records worktree SHA-256 digests and Git blob IDs for integrated Python. It retains prior evidence for an unavailable configured project or ref. An explicit change of source scope is reported separately. Diagnose coverage notices and record them in the edition notes. When all sources are unavailable, the scan fails.

Build the maintained configuration with its own dependencies. Check navigation and images in the rendered site, including a deep link from the previous edition. Verify commands and code snippets against the recorded source. Drafts marked for later work stay out of public navigation and the served document tree.

After publication-quality review of the pending changes, `accept` records `.harvest/inventory.json`. Keep that file, `.harvest/coverage.md` and both YAML configs with the site's editable source. The pending file is ignored. For a scoped update that reviews only part of the change list, retain the previous accepted inventory until the remainder has been reconciled. A repeated full harvest on identical inputs should leave the published pages and reviewed inventory unchanged.
