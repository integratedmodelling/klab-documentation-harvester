# Languages

An observable expression names what can be observed. A worldview ontology (`.kwv`) defines its vocabulary and relationships. A k.IM namespace (`.kim`) connects a meaning to data or a computation. An observation strategy (`.obs`) describes how a request can be explained. A k.Actors behavior handles events and messages over time. In a project, choose the language according to the contribution you intend to make.

In a hydrology ontology, the first declaration below gets its fundamental type from `process`. The second names a parent because runoff is a particular kind of water flow.

```text
process WaterFlow;
process Runoff is hydrology:WaterFlow;
```

For example, the meaning of elevation belongs in the worldview, a model can describe how a raster supplies it, and an application can request it for a selected region. Test the declaration against the loaded worldview and the model against a subject within its coverage. [Make an observation](../../guide/observations.md)
