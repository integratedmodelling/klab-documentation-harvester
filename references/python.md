# Python after integration

The development source of truth is `klab-services` on the remote branch `feat/python-final-candidate-acceptance`. The publication target is `develop`. The current checkout can contain an earlier scaffold under `python-client/`. Keep the Python developer chapter deferred until the candidate lands on the target.

## Identify the development line when needed

`python.source_ref` names the remote-tracking ref. Use the helper to inspect its documentation when needed.

```sh
python scripts/harvest.py python-source --workspace .. --site ../klab-handbook
```

The command resolves the exact SHA and lists the documentation at that revision. It works while publication is deferred. If the checkout lacks the remote-tracking ref or needs a refresh, a targeted fetch makes the branch available for local inspection.

```sh
git -C ../klab-services fetch origin refs/heads/feat/python-final-candidate-acceptance:refs/remotes/origin/feat/python-final-candidate-acceptance
git -C ../klab-services rev-parse refs/remotes/origin/feat/python-final-candidate-acceptance
```

Use `git -C ../klab-services show <sha>:python-client/README.md` and inspect the package metadata, guides in `python-client/docs/`, notebooks and tests at that same SHA. The root `docs/PYTHON_CLIENT_*.md` files also provide compatibility, planning and acceptance context. Record which evidence supports a public operation.

If the named remote branch has been retired and no maintainer-supplied successor or recorded integration can be found, the historical discovery rule is the **most recently created pull request whose target (base) branch name contains `python`**, case-insensitively. Consider open, merged and closed PRs. Record the URL and state, creation date, base name/SHA and head SHA. Treat this as a candidate to reconcile with the named development line. Publication still requires a verified landing in `develop`.

With GitHub CLI access, this query returns the first matching PR on a page. Start at page 1. If there is no match, advance the page number until a match or GitHub's last page. The API sorts by creation time across all states.

```sh
gh api --method GET repos/integratedmodelling/klab-services/pulls -f state=all -f sort=created -f direction=desc -F per_page=100 -F page=1 --jq '[.[] | select(.base.ref | ascii_downcase | contains("python"))] | first | select(. != null) | {url: .html_url, created_at, state, merged_at, base: .base.ref, base_sha: .base.sha, head_sha: .head.sha}'
```

The same selection can be made with the GitHub REST API or a connector. Stop at the first qualifying PR. Use its pinned tree for development evidence when requested. A failed lookup or ambiguous landing leaves publication deferred.

## Enable the language guide

1. Identify the landing, merge, squash or cherry-pick on the actual integration target. For a merge, check `git merge-base --is-ancestor <reviewed-candidate-sha> <landing-sha>`. For a squash or cherry-pick, compare the client files and acceptance evidence at the two revisions and account for integration edits. Verify packaging, supported examples, the installation route and which operations require a running stack. Record the candidate SHA and landing evidence in the handbook's coverage notes.
2. Set `python.mode: integrated`, the owning `project`, package `directory`, `target_ref` and full `integration_commit` in `harvest.yml`. The inventory reads Git objects at the resolved target commit, checks the landing commit is its ancestor and reports the files under `@python`. Use a current local target ref for the edition.
3. Read the exact inventoried tree using `git -C <checkout> show <commit>:<path>`. Read a runnable example, the package entry points and relevant tests. Write a Python-native route from installation and authentication to a verified result. Distinguish offline or simulated examples from live service behavior, and document the support actually present in this client.
4. Register the chapter in the developer navigation, link its common concepts to the Java and user guides, and record the edition, tested example and pin. If the integrated source is temporarily unavailable on a later update, preserve reviewed evidence and flag the gap.
