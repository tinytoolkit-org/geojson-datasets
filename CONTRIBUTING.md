# Contributing to geojson-datasets

Thanks for considering a contribution. This repo collects realistic, well-licensed GeoJSON sample data for parser tests, map demos, simplification benchmarks, and GIS pipeline validation.

## Before you open a PR

1. **Open an issue first** if you're proposing a non-trivial new dataset, so we can agree on geometry types, source, and licensing.
2. **Run the existing generators** (`python3 generators/make_datasets.py`) and confirm they still produce identical output.

## File conventions

- **Naming:** kebab-case with the feature count in the filename, e.g. `world-capitals-200.geojson`, `random-gps-tracks-100.geojson`. Use `*-broken.geojson` for intentionally malformed examples.
- **Format:** RFC 7946 strict. Top-level type is `Feature`, `FeatureCollection`, or a bare `Geometry`. Coordinates are WGS84 (EPSG:4326) in `[longitude, latitude]` order, decimal degrees. Optional `bbox` member at top level when computable.
- **Folders:**
  - `world/` — global reference data (countries, cities, capitals, airports)
  - `transit/` — routes, tracks, transport networks (LineString-heavy)
  - `synthetic/` — algorithmically generated (grids, random polygons)
  - `broken/` — deliberately malformed for validator testing
  - `generators/` — reproducible Python scripts (fixed seed)
- **Size policy:** soft cap 25 MB per file. Larger? Commit the generator only. For real-world datasets, prefer pre-simplified versions.
- **Licensing:** CC0 1.0 (or clearly cite upstream — Natural Earth, OpenStreetMap, etc. — and note the upstream license in `CATALOG.md`).

## Required CATALOG.md entry

```
### <filename>
- **Category:** world | transit | synthetic | broken
- **Geometry types:** Point | LineString | Polygon | mixed
- **Feature count:** <int>
- **Size:** <KB|MB>
- **Properties schema:** key1: type, key2: type, …
- **Bbox:** [minLng, minLat, maxLng, maxLat]
- **CRS:** WGS84 (EPSG:4326)
- **Generation:** real | synthetic-seed-<N>
- **Suggested tool:** https://geojsonkit.org/<route>
- **License:** CC0-1.0 (or upstream cite, e.g. "Natural Earth, public domain")
```

## PR checklist

- [ ] New file follows naming convention
- [ ] Valid JSON and a valid GeoJSON FeatureCollection (or as appropriate)
- [ ] All polygon rings closed (first point == last point)
- [ ] Coordinates in `[lng, lat]` order, not `[lat, lng]`
- [ ] CATALOG.md updated
- [ ] README.md catalog table updated
- [ ] License is CC0 (or upstream cited)

## Out of scope

- Files larger than 25 MB committed directly (use generators or simplify upstream)
- Coordinate systems other than WGS84 (project to WGS84 before committing)
- Datasets covered by viral / restrictive licenses
