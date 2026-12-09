# Observation tables

Use an observation table when you need a count or distribution to accompany a map. For a terrain
survey, a map shows where elevations are high. An observation table can tell you how many covered
grid locations lie above a threshold and how many lack a measurement. Focus the twin on the
study area before requesting the table. The bins summarize grid locations, so their shares need
not equal shares of physical area.

## Count measured elevations by band

Publish this k.IM namespace in a project you can read. Choose a study area where the
worldview's `geography:Elevation` resolves in metres.

```kim
namespace reports.terrain;

define table elevation_counts as {
  version: 1
  inputs: { height: {{ geography:Elevation in m }} }
  dimensions: {
    band: { bins: "height", cuts: (500), labels: ("Low", "Upper"), missing: "bucket" }
  }
  measures: {
    covered: { op: "count" }
    measured: { op: "count", source: "height" }
  }
  rows: ("band")
  totals: ("rows")
  cells: (
    { id: "n", value: "covered", title: "Covered" }
    { id: "valid", value: "measured", title: "Valid" }
  )
};
```

In Modeler, submit `reports.terrain.elevation_counts` in the focused twin. A grid location
at exactly 500 m belongs to Upper. The Missing row counts covered locations that lack an
elevation, and All includes that row. A nonempty Missing row has a valid-elevation count of
zero. An Empty cell means no locations satisfy its selection.

## Summarize elevation by region

Use a polygon collection when the question is how much study area lies in each region or what
the mean elevation is there. Regional totals use a sampling grid. Fractional membership cuts
border cells at the polygon boundary. A mean uses only locations with a finite measurement.

```kim
namespace reports.terrain;

define table regional_elevation as {
  version: 1
  inputs: {
    height: {{ geography:Elevation in m }}
    regions: {{ each earth:Region }}
  }
  dimensions: {
    region: { objects: "regions", membership: "fraction", overlap: "error", outside: "bucket" }
  }
  measures: {
    extent: { op: "area", unit: "ha" }
    average: { op: "mean", source: "height", weight: "area", unit: "m" }
  }
  rows: ("region")
  totals: ("rows")
  cells: (
    { id: "area", value: "extent", title: "Area ({unit})" }
    { id: "mean", value: "average", title: "Mean elevation ({unit})" }
  )
};
```

In the focused twin, submit `reports.terrain.regional_elevation`. The table includes an
Outside row for the part of the sampled footprint outside all regions. If polygon interiors
overlap within the grid, this definition fails. For intentionally overlapping regions, use
`overlap: "all"` and read All as the union of the contributing areas.
[Object dimensions and spatial policies](https://github.com/integratedmodelling/klab-services/blob/develop/docs/TABLES.md#summarize-values-by-polygon)

## Print or export from a behavior

In a behavior hosted by the Runtime that owns the twin, import `core.context as context`.
Use an already focused context or pass `:within observation` to select the study area.

```kactors
ctx <- context.current()
terrain <- ctx.table("reports.terrain.elevation_counts" +print)
contents <- terrain.csv()
```

The call prints Markdown and returns a handle for that snapshot. CSV gives one record per
scalar with raw values, status, and coverage counts. An agent can pass the text to
`core.file.write`. To capture newer source revisions, request another snapshot. Record the
definition, subject, modeled slice, and input revisions with the exported result.

The full guide covers shares, totals, nested detail, and explicitly selecting initialization.
The implementation reference covers Java and HTTP clients, provenance, and the typed result.
[Observation tables guide](https://github.com/integratedmodelling/klab-services/blob/develop/docs/TABLES.md) ·
[Implementation and APIs](https://github.com/integratedmodelling/klab-services/blob/develop/docs/TABLES_IMPLEMENTATION.md)
