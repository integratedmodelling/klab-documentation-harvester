# Resolver

The Resolver plans how to answer one request at a particular scale. It considers visible models, existing observations, required inputs and their coverage.

## Public API

`Resolver.resolve` accepts an observation and context scope, returning a future for a dataflow. Runtime executes an accepted plan.

## Configuration

`resolver.yaml` supplies the default `rankingStrategy`. Positive priorities order the enabled criteria. A requested namespace can refine the ranking policy.

## Web API

`POST /api/v1/resolve` takes a `ResolutionRequest` in the current twin context. It returns a job ID. Use `GET /jobs/status/{id}` and `GET /jobs/retrieve/{id}` on the same Resolver.
