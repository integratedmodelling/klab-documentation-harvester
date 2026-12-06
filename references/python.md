# Maintain the Python API and notebook chapters

Run `python scripts/harvest.py python-source --workspace <checkouts> --site <handbook>`. In integrated mode this verifies the landing commit is an ancestor of the configured target and reports the exact Git revision. Read the corresponding Git blobs for the package metadata, public exports, application guide, parity plan and live qualification. Inventory them with `scan`. An edition explicitly configured as deferred can inspect its historical candidate using `source_ref`.

## Python developers

Keep Python as a top-level chapter alongside Java. Show how an application authenticates, selects the four providers, obtains a user/session/context scope, scopes an observation to its subject and waits for or resumes the job. Connect the public names for semantic objects, a digital twin and its knowledge graph to a concrete reader task. Give the required deployment, privileges and optional dependencies. Distinguish installed-client behavior, native service support and parity gaps. For scientific data report grid, band order, units, values, missing cells and any time or traversal assumptions.

## Notebooks

Give readers a separate navigation entry and a short path from a clean Python environment to a result. Link the notebook and every redistributable input from the page. Use the current integrated branch in the reader's install command. Keep the exact tested commit in the coverage ledger for reproduction. Give copyable Windows and macOS/Linux commands that use the virtual environment's own Python for installation and for launching `-m jupyterlab <notebook>.ipynb`. Check the launch from the download directory and explain how to select the matching kernel. State the expected values and provide a small, runnable offline example. Make live work an explicit opt-in with a named project, supported service build, required identity and instructions for releasing resources. Use environment variables or local paths for credentials.

Execute the downloaded files together, in a new kernel using the installed package, with no sibling checkouts on the import path. Test the default offline path, and the live path when a qualified deployment is available. Preserve assertions for scientific results and clear saved outputs and execution counts before publishing. Build MkDocs in strict mode and check the rendered downloads. Record the SDK revision, fixture identity, results and any unresolved native behavior in the editorial coverage ledger.
