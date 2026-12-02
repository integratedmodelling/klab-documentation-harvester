# Languages

An observable expression names what can be observed. A worldview ontology (`.kwv`) defines its vocabulary and relationships. A k.IM namespace (`.kim`) connects a meaning to data or a computation. An observation strategy (`.obs`) describes how a request can be explained. A k.Actors behavior handles events and messages over time. In a project, choose the language according to the contribution you intend to make.

In a hydrology ontology, the first declaration below gets its fundamental type from `process`. The second names a parent because runoff is a particular kind of water flow.

```text
process WaterFlow;
process Runoff is hydrology:WaterFlow;
```

A k.IM quality model evaluates a scalar for each state of its output. Here `set to` selects `water_balance`, the code name of the first observable. The two inputs also use their default local names.

```text
model hydrology:WaterBalance
  observing hydrology:PrecipitationVolume, hydrology:EvapotranspirationVolume
  set to [precipitation_volume - evapotranspiration_volume]
;
```

Give an input an alias such as `named precipitation` when a shorter or distinct identifier helps. In a process, `do` describes a whole action with no scalar return. An assignment names the affected quality, for example `set storage to [next_storage]`. A change-rate clause uses `integrate storage as [inflow_rate]`. Supply the rate in target units per second. The Runtime multiplies it by the actual elapsed seconds and adds the result to the prior stock independently at each position.

For example, the meaning of elevation belongs in the worldview, a model can describe how a raster supplies it, and an application can request it for a selected region. Test the declaration against the loaded worldview and the model against a subject within its coverage. [Make an observation](../../guide/observations.md)
