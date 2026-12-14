# Deploy a project for a decision

A watershed team needs to decide which sub-basins to survey before the wet
season. Put the basin's scientific setup in a k.IM project, then deploy it
as **Digital twin**. One working twin holds the initial observations, later
analyses and the evidence behind them. The team returns to the same URL
as the study develops.

## Prepare the basin project

1. **Define the decision and the evidence it needs.** For this case, identify
   the basin and study period, the observer, the runoff observations and the
   sub-basin boundaries. Decide which maps or summaries the team will use
   and what coverage is acceptable for the decision.
2. **Choose Digital twin in the project settings.** Open the project in
   Resources **Workspaces** or in the IDE. Under **Digital twin deployment**,
   select **Digital twin**. Choose **Until explicitly deleted** for a study
   that should survive a Runtime restart. To start from a scaffold, use
   **Build twin project** in Resources Workspaces.
3. **Save and check initialization.** In this example the project
   `example.water.basin` uses the root namespace `water.basin`. Use `@init`
   on the declarations needed at opening. Runtime processes the grid first,
   the observer second and the requested observations and other supported
   declarations last. Select **Check saved initialization** to review the
   order and fix any reported source issues.

For a minimal direct configuration, the relevant part of
`META-INF/manifest.json` is:

```json
{
  "digitalTwin": {
    "name": "Basin survey priorities",
    "persistence": "EXPLICIT_ACTION"
  }
}
```

The example assumes the project already contains the relevant k.IM declarations
and the selected services can access their models and data. A failed required
initialization step fails deployment. If the project leaves the observer's
spatial extent open, choose the basin bounds during deployment.
[Project setup and initialization](https://github.com/integratedmodelling/klab-services/blob/ed4bb3166be70c359478e1701df338a61941b221/docs/DIGITAL_TWIN_DEPLOYMENT.md#initialize-the-twin)

## Preview and deploy

| Where you are working | How to deploy |
| --- | --- |
| Runtime dashboard | Select **Deploy project** and enter the installed project URN or Git URL. Review the preview and choose **Deploy twin**. |
| k.LAB IDE | Select a local Runtime and drag the project from the workspace editor to the twin panel. Review and confirm in the Runtime form that opens. |
| Command line | Run `klab scope deploy` with the project URN. You can also use a local folder with local services, or a Git URL with suitable Resources access. |

For an installed project whose observer still needs bounds:

```text
klab scope deploy --service LOCAL_RUNTIME --extent=-3.2,43.0,-2.5,43.5 --no-open project:example.water.basin
```

Use the advertised Runtime name and your own west, south, east and north
bounds in WGS84. Omit `--extent` when the observer already specifies the
area. The command prints the deployed twin URL. [Command line](../guide/cli.md)

### Bring reusable project content into the same twin

On a Runtime and deployment client with project dependency support, list
admitted digital twin projects in the `digitalTwin.dependencies` array.
For example, the basin project could use `project:example.water.shared`
for common hydrology models and `project:example.terrain` for terrain models.
The main project supplies initialization and its eligible models take
precedence. The resolved dependencies, including their transitive projects,
extend model discovery under the normal access and namespace rules.

To vary one deployment, choose **Override project dependencies** in the
Runtime form, including when you open it from the IDE. The CLI equivalent
is `--dependencies project:example.water.shared,project:example.terrain`.
An empty override in the form or `--no-dependencies` on the CLI uses an
empty list for that deployment. Each deployment creates a separate direct
twin, with the selected project revisions retained.

## Check the evidence and return to it

Open the twin URL. Check the observer, area, time, initial observations and
completed activities. For the survey decision, check the runoff model and
inputs behind the map, then summarize results by sub-basin. A coverage gap or
different model can change how the team interprets the ranking.
[Observation tables](tables.md)

The standard explorer opens at the twin URL. A project with an admitted web app
behavior can open its own decision interface at that address. Use the explorer
to inspect the observations behind the app.

Save the twin URL for the next field update. Authorized collaborators can
open the same working record. For a guest audience, publish selected
information through a [read-only report](topologies.md#publish-a-report-for-guests).
Use a [template or a federation](topologies.md) when visitors need separate
instances or when the study must follow independently managed running twins.
