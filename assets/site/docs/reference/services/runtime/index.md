# Runtime

The Runtime hosts digital twins and records the observations, activities and provenance produced by executing a dataflow.

## Public API

`RuntimeService.getContextInfo` lists twins visible to the caller. Use the saved configuration to reconnect and a context scope to submit an observation.

For a view across independent sources, follow [the federation example](../../../digital-twins/topologies.md#a-joint-view-across-providers).

## Configuration

`runtime.yaml` identifies the Runtime configuration. The twin’s chosen persistence policy and the service’s idle timeout settings govern when the study can expire.

## Web API

`GET /api/v1/contexts` lists visible contexts. `POST /api/v1/submit` takes a scoped `ResolutionRequest` and returns a job ID. Retrieve the observation from that Runtime after completion.
