# geojson-datasets

GeoJSON sample files for parser tests, map demos, simplification benchmarks, and bbox / converter validation.

Pairs with **[geojsonkit.org](https://geojsonkit.org)** — drop any file from this repo into a tool there and it's processed in your browser tab. Nothing uploaded.

License: [CC0 1.0](LICENSE) — no rights reserved.

## Sister repos

- [jsonl-datasets](https://github.com/tinytoolkit-org/jsonl-datasets) → [jsonlkit.com](https://jsonlkit.com)
- [csv-datasets](https://github.com/tinytoolkit-org/csv-datasets) → [csvkit.org](https://csvkit.org)
- [toml-datasets](https://github.com/tinytoolkit-org/toml-datasets) → [tomlkit.org](https://tomlkit.org)

## What's in here

- **`world/`** — global reference data (countries, cities, capitals, airports)
- **`transit/`** — routes, tracks, and similar LineString data
- **`synthetic/`** — algorithmically generated geometries (grids, random polygons)
- **`broken/`** — deliberately malformed files for validator testing
- **`generators/`** — Python script that reproduces every synthetic file from a fixed seed

All coordinates are WGS84 (EPSG:4326), `[longitude, latitude]` order, decimal degrees, per RFC 7946.

## Catalog

| File | Features | Geometry | Size | What it is | Open in |
| --- | ---: | --- | ---: | --- | --- |
| `world/countries-6.geojson` | 6 | Polygon | 1.5 KB | Six simplified country outlines with ISO codes | [/geojson-viewer](https://geojsonkit.org/geojson-viewer) |
| `world/airports-10.geojson` | 10 | Point | 2.0 KB | Major aviation hubs with elevation and country codes | [/geojson-viewer](https://geojsonkit.org/geojson-viewer) |
| `world/world-capitals-200.geojson` | 200 | Point | 34.3 KB | ~200 capitals with population estimates and a top-level bbox | [/geojson-bbox](https://geojsonkit.org/geojson-bbox) |
| `world/airports-with-elevation-1k.geojson` | 1,000 | Point | 179 KB | 1k airport Points (name, IATA, country, elevation, runway count) | [/geojson-to-csv](https://geojsonkit.org/geojson-to-csv) |
| `world/airports-5k.geojson` | 5,000 | Point | 1.0 MB | 5k airports for parser stress-tests | [/geojson-to-csv](https://geojsonkit.org/geojson-to-csv) |
| `world/world-cities-10k.geojson` | 10,000 | Point | 1.7 MB | 10k cities — useful for bbox + simplifier benchmarks | [/geojson-bbox](https://geojsonkit.org/geojson-bbox) |
| `transit/nyc-subway-route.geojson` | 1 | LineString | 0.5 KB | One NYC subway segment with station IDs | [/geojson-to-gpx](https://geojsonkit.org/geojson-to-gpx) |
| `transit/random-gps-tracks-100.geojson` | 100 | LineString | 1.1 MB | 100 simulated GPS tracks (50–500 points each, modes: bike / run / walk) | [/geojson-to-gpx](https://geojsonkit.org/geojson-to-gpx) |
| `synthetic/random-polygons-1k.geojson` | 1,000 | Polygon | 202 KB | 1k random Polygons | [/simplify-geojson](https://geojsonkit.org/simplify-geojson) |
| `synthetic/grid-polygons-2500.geojson` | 2,500 | Polygon | 641 KB | 50×50 polygon grid with a deterministic value field | [/geojson-viewer](https://geojsonkit.org/geojson-viewer) |
| `broken/broken-features-4.geojson` | 4 | mixed | 0.8 KB | A handful of malformed features (coord mismatches, missing fields) | [/geojson-validator](https://geojsonkit.org/geojson-validator) |
| `broken/broken-features-500.geojson` | 500 | mixed | 51.4 KB | 500 features, ~20% malformed in different ways | [/geojson-validator](https://geojsonkit.org/geojson-validator) |

## Open in geojsonkit.org

Drop a file onto the relevant page:

- [/geojson-viewer](https://geojsonkit.org/geojson-viewer) — render features on a map
- [/geojson-validator](https://geojsonkit.org/geojson-validator) — RFC 7946 spec check
- [/geojson-formatter](https://geojsonkit.org/geojson-formatter) — pretty-print or minify
- [/geojson-bbox](https://geojsonkit.org/geojson-bbox) — compute the bounding box `[minLng, minLat, maxLng, maxLat]`
- [/simplify-geojson](https://geojsonkit.org/simplify-geojson) — Douglas-Peucker thinning for heavy polygon files
- [/geojson-to-csv](https://geojsonkit.org/geojson-to-csv) — flatten properties to a table with WKT geometry
- [/geojson-to-kml](https://geojsonkit.org/geojson-to-kml) — convert to KML 2.2 for Google Earth
- [/geojson-to-gpx](https://geojsonkit.org/geojson-to-gpx) — convert to GPX 1.1 for Garmin / Strava / Komoot
- [/csv-to-geojson](https://geojsonkit.org/csv-to-geojson), [/kml-to-geojson](https://geojsonkit.org/kml-to-geojson), [/gpx-to-geojson](https://geojsonkit.org/gpx-to-geojson) — round-trip back into GeoJSON

## Generators

```bash
python3 generators/make_datasets.py
```

Fixed seed (`20260509`). Re-running produces byte-identical files. Stdlib only.

## Coordinate system

WGS84 / EPSG:4326. Longitude first, then latitude. Decimal degrees. No antimeridian-crossing optimisation — features that straddle 180°/−180° will produce world-spanning bboxes (the conservative behaviour, matching most GIS libraries).

## Notable datasets

- **`world-capitals-200.geojson`** — hand-checked capital coordinates with a precomputed bbox.
- **`world-cities-10k.geojson`** — realistic stress test for the simplifier and bbox tools.
- **`random-gps-tracks-100.geojson`** — simulated bike / run / walk traces, suitable for converter testing.
- **`grid-polygons-2500.geojson`** — clean grid for choropleth demos with a deterministic per-cell value.

## What this is good for

- Testing GeoJSON parsers and writers
- RFC 7946 spec coverage
- Simplification benchmarks (the 5k-10k feature files are realistic stress tests)
- bbox computation tests
- Format-converter validation (KML / GPX round-trips)
- Choropleth tutorials (the synthetic grid)

## Contributing

Issues and PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: open an issue first, WGS84 only, polygons must be closed, CC0 or upstream-cited, files under 25 MB.

## License

CC0 1.0 Universal — see [LICENSE](LICENSE). No proprietary basemap data; coordinates are either synthetic or public common knowledge.

---

Built alongside [geojsonkit.org](https://geojsonkit.org).
