# Digital twin configurations

A surveyor corrects the height of a riverbed. Should the correction change a
student’s finished exercise, a planner’s private scenario, or the flood forecast
shared by two agencies?

A **digital twin** is a working record of a system such as a river basin.
Its **Runtime** keeps the observations, evidence and schedule. The answer
depends on the **topology** of the study. Which twins exist, who can write
to each one and how does a change travel between them?

| What should happen next? | Configuration |
| --- | --- |
| The whole team should see the correction in one record. | [Shared twin](#one-record-for-a-team) |
| The public should see only a report the owner has approved. | [Guest view](#publish-a-report-for-guests) |
| Each student should start a fresh exercise. | [Independent template](#a-fresh-study-at-each-launch) |
| Planners should get new survey data while keeping their own scenarios private. | [Hierarchical template](#private-scenarios-with-a-live-parent) |
| Two providers should keep their own records and combine selected inputs. | [Federation](#a-joint-view-across-providers) |
| A forecast should follow two regional networks that share a weather feed. | [Nested federation](#one-storm-across-two-regions) |

For one decision-ready working record, start with [Deploy a project for a decision](project-deployment.md).
This page also covers [template setup](#configure-a-project) and
[Java connections](#connect-from-java). The diagrams show how information
moves. A dashed arrow marks a separate launch or publication. A solid
arrow marks an ongoing connection.

## One record for a team

Ana surveys the riverbed. Ben checks gauge readings. Both need to correct
the same study. [Deploy the basin project directly](project-deployment.md) as a **Digital twin** so the team opens a prepared study. Modeler can also create a working context for a new exploration. Give each colleague the necessary
rights and the same Runtime and twin ID.

![Ana and Ben work in one basin twin. The owner can separately publish a report for guests.](../media/twins/shared.svg)

**Check the destination.** Open the twin under each identity. Confirm the
[active twin](index.md) in the status bar before submitting. Ana and Ben
can focus on different stations and use different observers. When Ana
commits a correction, Ben can inspect it in the same record. A different
focus or observer still leaves both people in that twin.

### Publish a report for guests

For a public briefing, the owner can choose **Options → Read-only publication**
in the Runtime explorer, preview the report and **Publish view**. Anyone
with the guest link can read the selected content without signing in.
The report stays as published until the owner updates it. Guests cannot
browse the internal graph or run a scenario through that link. **Revoke link**
stops further guest access.

## A fresh study at each launch

For a field course, let each student choose a catchment and run the same
project under their own permissions. Publish an **Independent template**.
Leave the spatial extent open if students should supply it at launch.

![One basin project runs separately for Ana in the upper basin and Ben in the lower basin.](../media/twins/independent.svg)

Each deliberate visit to the launch link runs initialization again. Data
rights, selected areas and available source revisions can differ, so the
same recipe can give different results. A correction in Ana’s instance
does not propagate to Ben’s. A later launch can use newer source data.

**Save the right URL.** Share `/dt-templates/{id}` for new launches. Save the
resulting `/dt/{id}` to resume one instance while it exists. To check isolation,
launch twice and compare the two twin IDs. Refreshing a launch still in
progress resumes that job.

## Private scenarios with a live parent

The basin authority wants planners to use the latest gauges and survey.
Deploy a **Hierarchical template**. The publisher initializes one parent
and uses **Open live parent** to maintain it. Each visitor gets a private
child on the same Runtime. The child reads the parent’s committed
observations under their original IDs. It starts without copying the
parent’s value files or repeating initialization. Each child has its own
schedule, behavior state and storage for local results.

![One live parent supplies read-only updates to Ana’s wetland scenario and Ben’s diversion scenario.](../media/twins/hierarchy.svg)

**Try a change in each direction.** Ana adds a wetland restoration scenario
under the inherited basin. The parent and Ben’s child cannot see it through
this connection. The publisher then changes the bed elevation. Both children
can see the new elevation. Reload the Runtime web explorer to check it.

A child with an executable depth calculation bound to that input for the
same site can recompute its own depth and risk. If the child is offline,
it can catch up when its owner reconnects. A semantic `affects` relationship
alone supplies no calculation.

Every child can read **all current and future parent observations, values,
provenance and events**. Keep restricted data in a separate twin. Publishing
a new template version sends future launches to a new parent. Existing
children keep their original parent, even if the launch link is withdrawn.
Only the template can launch children. There is one live parent layer.

## A joint view across providers

The gauge operator and survey office each control their own twin. A
**federation** creates a third twin on a chosen Runtime. Each organization
keeps its own storage and decides what it supplies. The combined twin
cannot write back to the sources.

![The gauge twin supplies surface level and the survey twin supplies bed elevation. The combined twin records depth and its evidence.](../media/twins/federation.svg)

- **Read-only composition.** Inspect authorized observation descriptions,
  relationships and revision identifiers. Refresh the view to follow changes.
  Access to numeric values requires separate permission.
- **Scientific composition.** With approved inputs and an executable model,
  the combined twin owns a new result, its history and the evidence behind
  it. A retained calculation can follow revised inputs.

**Check the numbers.** At one surveyed site, water surface and bed elevation
use metres above the same datum. A surface at 100 m and a bed at 90 m give
10 m of depth. A revised bed at 95 m gives 5 m. Check that the depth result
cites the new survey revision and still cites the same gauge revision.
The two inputs must identify the same site through an agreed authority and
have compatible grids, units and time coverage. Equal local observation IDs
in different twins do not establish that match.

## One storm across two regions

West and East each combine local gauges with the same weather twin. A
regional service connects their two whole federations on a third host.
The three views may have different owners. The arrows show the selections
each owner makes. The joint host follows the original authorized feeds
directly, so it can recognize the shared storm along both paths.

![West and East each combine gauges with one shared storm source. A joint view follows that storm once and notifies a local forecast twin.](../media/twins/regions.svg)

With input sharing enabled, this example uses five streams. There are two
gauge feeds, one weather feed and one publication stream from each regional
view. The joint host follows the shared weather stream once. A composition
supports up to 16 distinct streams after expansion. Each host advances at
its own pace. Record the ordered source revisions when comparing results.

**Check the storm path.** On the joint host, the same owner can register a
deployed forecast twin to watch the composition. At the weather source,
authorize `EVENTS` for modeled phases. Give a station behavior a handler
such as `@handle({{ earth:Storm }}, phase = BOTH)` in a worldview defining
that event. One station perceives the storm track and another lies outside
it. Only the first should react to the start. Check the end separately,
since the footprint, station or time window may have changed.

A registration reports a new occurrence. A start or end reports a modeled
phase. Twin-wide handlers can receive the entire authorized feed. Use
observation behaviors for spatial filtering. Start a new storm **after** the
watch is active. The initial snapshot establishes a baseline. To recognize
one storm across views, compare `data.sourceEventId`. Track each station
and phase separately when guarding external actions against retries.
[Agent-based modeling](agent-based-modeling.md)

## Configure a project

1. Open project settings in the IDE or Resources **Workspaces**. Under
   **Digital twin deployment**, choose **Digital twin**, **Independent
   template** or **Hierarchical template**. Save and run **Check saved
   initialization**. Review the project revision and initialization steps.
2. On the Runtime dashboard choose **Deploy project**. Supply the project
   URN or Git URL. For a live parent, confirm the common extent before
   deployment.
3. Give visitors the launch link for a template or the instance link for a
   shared twin. Set the lifetime separately. A temporary child can expire
   while the parent remains available.

For a workshop where everyone shares one live parent, the project’s
`META-INF/manifest.json` includes the following fragment. Each temporary
sandbox expires after 90 minutes of inactivity.

```json
{
  "digitalTwin": {
    "name": "Basin workshop",
    "template": {
      "idleTimeoutMinutes": 90,
      "hierarchical": true
    }
  }
}
```

For independent launches, remove `hierarchical` or set it to `false`.
For a direct deployment, remove the entire `template` object and choose
the twin’s persistence policy. The template’s optional `persistentGroups`
controls who may keep a sandbox. Federation permissions are separate.

From the [command line](../guide/cli.md), the equivalent deployment for a
project already available through Resources is
`klab scope deploy --service LOCAL_RUNTIME project:example.water.basin`.
Replace the Runtime ID and project URN with yours. The command prints the
instance URL for a direct deployment or the management and launch URLs for
a template.

A project defining a twin gives its own eligible k.IM models priority.
Models default to project-private visibility. An explicitly private model
stays within its namespace. Children inherit the project context. Sharing
a result with another organization leaves those model boundaries in place.
[Project deployment guide](https://github.com/integratedmodelling/klab-services/blob/8e2be32c0f520ee4653940a967997ea7889a42ad/docs/DIGITAL_TWIN_DEPLOYMENT.md)

## Connect from Java

Use a [Java client](../developers/java.md) with two authorized, open root
scopes and a compatible [Runtime](../reference/services/runtime/index.md).
Choose a coordinator the user can reach. It can be independent of both
sources. This helper creates a read-only view and refreshes it on demand.

```java
import java.util.UUID;
import org.integratedmodelling.klab.api.scope.ContextScope;
import org.integratedmodelling.klab.api.scope.UserScope;
import org.integratedmodelling.klab.api.services.RuntimeService;
import org.integratedmodelling.klab.api.services.runtime.objects.TwinComposition;

class BasinViews {
    static ContextScope inspect(ContextScope gauge, ContextScope survey,
                                RuntimeService host, UUID requestId) {
        return gauge.connectReadOnlyOn(host, survey, requestId);
    }

    static TwinComposition.Outcome refresh(RuntimeService host,
                                           UUID requestId, UserScope user) {
        return host.refreshComposition(requestId, user);
    }
}
```

Generate and save a UUID **before** the first call to `inspect`. Keep the same
user, host, UUID, mode and ordered inputs for retries. Save the returned
scope’s `getId()` to reopen the view. Pass the original request UUID to
`refresh`. Check the returned outcome’s `projectionRevision()` and `sources()`
after a source changes. The request UUID, twin ID and observation IDs serve
different purposes.

- To compute depth, start a separate scientific composition with
  `gauge.connectOn(host, survey, requestId)` and a new UUID. Follow the
  [calculation procedure](https://github.com/integratedmodelling/klab-services/blob/8e2be32c0f520ee4653940a967997ea7889a42ad/docs/FEDERATED_TWINS.md#compute-and-retain-an-observation)
  to bind inputs, model and authority revisions and retain a result.
- If the publisher gives you only service and context IDs, construct a
  `TwinComposition` from its published routes and call `intent.connect(host, user)`.
  This attaches the destination without opening the provider’s private workspace.
- To receive events call
  `host.watchComposition(forecastId, jointId, true, user)`.
  Both IDs are context IDs on that host. The watch carries notifications.
  It grants no right to read numeric values.

## Choose what crosses a link

Each source owner can name a Hub account or group, select observation IDs,
limit operations and set an expiry. A native twin’s ordinary access rules
still apply. Use the same Hub issuer and exact group name as the verified
membership. Each person keeps a separate identity and cursor.

| What the partner needs | What to authorize |
| --- | --- |
| Only the computed depth | On the publisher, choose `PUBLISHED` and select the depth and its study area. Each contributor must also approve the recipient in `publishTo` on the producer’s grant. |
| Original storms through both regional views | Choose `WITH_INPUTS` on both views. The joint host needs routes and permission at each original provider. Use `HEADERS` for registration and also `EVENTS` for modeled phases at the weather provider. |

For example, set the publisher’s `reader` to
`{"issuer":"https://hub.example.org","group":"REGIONAL"}`.
If the gauge and survey owners each allow the `DEPTH` group in
`publishTo`, an analyst needs membership in both groups to receive the
depth. Use the actual Hub identifier and case-sensitive group names.

For unattended work, obtain a revocable Hub grant for the destination and
host, secure each provider’s approval and bind the grant. If a follower
reports a history gap, reconcile the missed work before establishing a new
baseline.

With known routes and fixed hosts, federation can run without the Coordination and
Discovery Service (CDS). CDS supports dynamic discovery and coordinated
host replacement. It cannot grant access to data.

Check the deployed service versions and enabled features with the operator.
For details see [group permissions](https://github.com/integratedmodelling/klab-services/blob/8e2be32c0f520ee4653940a967997ea7889a42ad/docs/TWIN_LINK_PERMISSIONS.md#manage-access-through-hub-groups),
[event delivery](https://github.com/integratedmodelling/klab-services/blob/8e2be32c0f520ee4653940a967997ea7889a42ad/docs/DIGITAL_TWIN_COMMUNICATION.md#where-and-when-a-storm-is-visible)
and [operating a federation](https://github.com/integratedmodelling/klab-services/blob/8e2be32c0f520ee4653940a967997ea7889a42ad/docs/FEDERATED_TWINS_OPERATIONS.md).
