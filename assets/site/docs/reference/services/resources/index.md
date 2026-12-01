# Resources

Resources hosts versioned projects, workspaces, resources and other knowledge assets. It locates the assets visible to a caller and the dependencies needed to use them.

## Public API

Use the public `ResourcesService` contract. `resolve` returns descriptors and dependencies in a `ResourceSet`. `retrieve` returns the requested definition in a user scope.

## Configuration

The hosting service maintains workspace and project registrations in `resources.yaml`. Check the advertised service and the caller’s access before using a published identifier.

## Web API

`GET /api/v1/resolve/{knowledgeClass}/{urn}` locates an asset. `GET /api/v1/retrieve/{knowledgeClass}/{urn}` returns its definition. Both are relative to the Resources service root and require an authorized caller.
