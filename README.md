# k.LAB Documentation Harvester

An agent skill for building and maintaining a k.LAB handbook in MkDocs. It draws on the services, IDE, authority and component projects, corrects errors in their original guides, and turns the evidence into documentation organized around what readers want to do. Java has its own developer track. The Python developers and Notebooks chapters cover the integrated client and independently runnable examples. [Read the published k.LAB Handbook](https://integratedmodelling.github.io/klab-handbook/)

The skill and the handbook are separate projects. Install this repository as a skill and give the agent a destination for the handbook. Use a new destination for a first edition. The older `klab-docsite` and `klab-docs` projects are retired. To update the maintained edition, use the [handbook source repository](https://github.com/integratedmodelling/klab-handbook).

The default handbook introduces the semantic commons, takes the reader into Modeler for a first observation, and gives digital twins their own user chapter. [Deploy a project for a decision](assets/site/docs/digital-twins/project-deployment.md) leads that chapter with a direct deployment from a saved k.IM project through inspection of the resulting evidence. [Configurations and topologies](assets/site/docs/digital-twins/topologies.md) traces a basin study through five editable diagrams. It covers shared records, guest reports, independent launches, live children, scientific results and storms across federations. The same page gives project and Java examples. The **Agent-based modeling** subsection follows an individual observation from a k.IM behavior binding to a k.Actors exchange with another actor in the twin. **Reference** precedes **Java developers**. It covers the k.LAB languages, scopes, and each operational service's purpose, API, configuration and web API. The language reference draws on the sibling `klab-languages` grammars.

## Install the skill

The repository root is the skill directory. Install the entire folder so the agent can find the instructions, references, templates and helper together. Pick the location for your platform.

| Platform | Personal skill directory | Project skill directory | Invoke |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` | `$klab-documentation-harvester` or describe the harvest. [Codex skills](https://developers.openai.com/codex/skills/) |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | `/klab-documentation-harvester` followed by the request. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| GitHub Copilot CLI or IDE agent mode | `~/.copilot/skills/` | `.github/skills/` | Ask the agent to use the k.LAB documentation harvester. [GitHub Copilot skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) |

For a personal installation, clone the skill from GitHub into your platform's skill directory. These examples use the Codex location. Substitute the corresponding parent directory from the table for another platform.

**PowerShell**

```powershell
$skillParent = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $skillParent | Out-Null
git clone https://github.com/integratedmodelling/klab-documentation-harvester.git (Join-Path $skillParent 'klab-documentation-harvester')
```

**macOS or Linux**

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/integratedmodelling/klab-documentation-harvester.git "$HOME/.agents/skills/klab-documentation-harvester"
```

The installed clone can receive committed skill updates with `git pull --ff-only` from its own directory. For a team installation, copy `SKILL.md`, `agents/`, `assets/`, `references/` and `scripts/` into `<project skill directory>/klab-documentation-harvester/` and track those files in the team's project. Start an agent session with access to the site and stack checkouts. Source corrections need write access to the owning checkout. An agent without native skill discovery can read [SKILL.md](SKILL.md) directly.

## Run a harvest

Use Git and Python 3.9 or newer. From this checkout, install the inventory and new-site build dependencies in a virtual environment. Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` in a POSIX shell.

```sh
python -m venv .venv
# Activate the environment, then install the packages.
python -m pip install -r assets/site/requirements.txt
```

Give the agent the source workspace and destination. This example uses sibling checkouts under `C:\work\klab`.

> Use the k.LAB documentation harvester to build a new handbook at `C:\work\klab\klab-handbook` from the sibling stack checkouts. Prioritize a scientist's first observation and the Java developer guide. Correct source guides where the implementation contradicts them.

An update can focus on a single reader task.

> Update the maintained handbook at `../klab-handbook` from the current stack. Add the new authority's supported identifiers to the lookup guide, reconcile existing examples and preserve the page URLs. Work site-only for this run.

To customize before the first harvest, run the initializer from the harvester checkout. It writes the YAML files in the handbook.

```sh
python scripts/harvest.py init --site ../klab-handbook
```

Point `--workspace` at the directory containing the checkouts. These commands exercise the workflow from the harvester checkout.

```sh
python scripts/harvest.py scan --workspace .. --site ../klab-handbook
# The agent now reads the evidence, revises the guides and writes the handbook.
python -m mkdocs build --strict -f ../klab-handbook/mkdocs.yml
python scripts/harvest.py accept --site ../klab-handbook
python -m mkdocs serve -f ../klab-handbook/mkdocs.yml
```

`init` can also adopt a maintained MkDocs project. It preserves the site's pages, config, theme and dependencies, adding a missing `harvest.yml`. It recognizes `mkdocs.yml` and `mkdocs.yaml`. For another filename, pass `--config-file <relative-path>` to `init`. Use the site's existing environment and config filename for the build. `scan` lists added, changed and removed inputs. The agent follows the changes to the pages they affect. `accept` records the reviewed inventory after the edition passes its checks. The editable result is the handbook project, and the starter's rendered HTML is in its `site/` directory.

## Configure the handbook

| To change | Edit in the handbook |
| --- | --- |
| Readers, priorities, voice and exclusions | `editorial` in `harvest.yml`. Priorities are ordered. Plain-language directions guide the agent on the next harvest. |
| Change the opening question or introduction | Edit `editorial.landing` in `harvest.yml`. Keep the path into the first Modeler exercise visible from the home page. |
| Restructure chapters by subject | Set `editorial.structure` in `harvest.yml` to an ordered list of chapter titles and what each should cover. |
| Describe the look you want | Set `editorial.appearance` in `harvest.yml`. The agent translates these directions into theme options and CSS on the next harvest. |
| Directly edit the navigation or page order | `nav` in `mkdocs.yml`. An empty editorial outline leaves this as the maintained structure. |
| Change appearance | `site_name`, `theme` and `extra_css` in `mkdocs.yml`. The starter includes `docs/stylesheets/klab.css` with a `--klab-accent` color. Set theme options or install the theme used by your own site. [MkDocs configuration](https://www.mkdocs.org/user-guide/configuration/) |
| Add a source, filter a duplicate or track a cited test | `sources.projects`, `exclude_projects` and `evidence` in `harvest.yml`. The two wildcard families pick up new authority and component checkouts automatically. |
| Update Python and notebooks | Run `python-source` to verify the landing and inspect the target revision. Pin that client for notebook installation, execute the examples, and record the results. [Python and notebook procedure](references/python.md) |

A field-oriented edition can use the following entries in the existing `editorial` mapping.

```yaml
editorial:
  audiences: [Field scientists, Java extension authors]
  priorities:
    - Lead with making and interpreting an observation.
    - Give practical coverage to taxonomic identities.
  appearance:
    - Use a light navigation bar and a forest-green accent for chapter titles.
  structure:
    - title: Field guide
      covers: First observation, selecting taxonomic identities, interpreting provenance.
    - title: Building extensions
      covers: Java clients and provider implementations.
```

To include the language project, append `klab-languages` to the existing `sources.projects` list. The following MkDocs theme settings give the starter a light navigation bar and follow the reader's system preference for page colors.

```yaml
theme:
  name: mkdocs
  nav_style: light
  color_mode: auto
```

The [source and audience guide](references/source-guide.md) identifies starting points in each project. The [maintenance procedure](references/maintenance.md) explains evidence tracking, upstream corrections and incremental review.
