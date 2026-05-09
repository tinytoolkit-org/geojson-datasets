# GeoJSON Datasets

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](http://creativecommons.org/publicdomain/zero/1.0/)
[![Try it in geojsonkit.org](https://img.shields.io/badge/Try_it_in-geojsonkit.org-blue)](https://geojsonkit.org)
[![Spec: RFC 7946](https://img.shields.io/badge/Spec-RFC_7946-green)](https://datatracker.ietf.org/doc/html/rfc7946)

A collection of clean, open-source GeoJSON files for testing GIS pipelines, map visualizations, and format converters.

## Why this exists

Real-world GIS pipelines and map-based applications require reliable test data to ensure robust handling of spatial features. Finding properly-licensed GeoJSON datasets that vary in size and geometry type is often a friction point in development. This repository provides a curated set of files designed specifically for these testing scenarios.

The datasets range from tiny files containing just 6 features for quick parser checks to bulk files with 10,000 features for stress-testing simplification benchmarks and map rendering performance. Whether you are validating bounding box (bbox) logic, testing coordinate-order sensitivity, or building format converters, these files provide a consistent baseline.

All datasets are designed to work seamlessly with the suite of browser-only tools at [geojsonkit.org](https://geojsonkit.org). These tools process data entirely within your browser tab, ensuring that your spatial data never leaves your local machine during visualization, validation, or conversion.

## Folder structure

* `world/`: Real-world geographic points including countries, cities, capitals, and airports.
* `transit/`: Linear features including subway routes and simulated GPS tracks.
* `synthetic/`: Generated geometries for grid-based analysis and polygon stress tests.
* `broken/`: Malformed files specifically designed to test the resilience of GeoJSON validators.
* `generators/`: Scripts used to reproduce synthetic datasets.

## Catalog

| File | Features | Geometry | Size | What it is | Suggested tool |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `world/countries-6.geojson` | 6 | Polygon | 1.5 KB | Small country set | [`/geojson-bbox`](https://geojsonkit.org/geojson-bbox) |
| `world/airports-10.geojson` | 10 | Point | 2.0 KB | Sample airports | [`/geojson-viewer`](https://geojsonkit.org/geojson-viewer) |
| `world/airports-5k.geojson` | 5,000 | Point | 1.0 MB | Global airport list | [`/geojson-to-csv`](https://geojsonkit.org/geojson-to-csv) |
| `world/world-cities-10k.geojson` | 10,000 | Point | 1.7 MB | Large city dataset | [`/geojson-bbox`](https://geojsonkit.org/geojson-bbox) |
| `world/world-capitals-200.geojson` | 200 | Point | 34.3 KB | Global capital cities | [`/geojson-viewer`](https://geojsonkit.org/geojson-viewer) |
| `world/airports-with-elevation-1k.geojson` | 1,000 | Point (3D) | 179.2 KB | Points with altitude | [`/geojson-to-csv`](https://geojsonkit.org/geojson-to-csv) |
| `transit/nyc-subway-route.geojson` | 1 | LineString | 469 B | Single transit line | [`/geojson-viewer`](https://geojsonkit.org/geojson-viewer) |
| `transit/random-gps-tracks-100.geojson` | 100 | LineString | 1.1 MB | High-vertex tracks | [`/geojson-to-gpx`](https://geojsonkit.org/geojson-to-gpx) |
| `synthetic/random-polygons-1k.geojson` | 1,000 | Polygon | 202.2 KB | Generated polygons | [`/simplify-geojson`](https://geojsonkit.org/simplify-geojson) |
| `synthetic/grid-polygons-2500.geojson` | 2,500 | Polygon | 640.7 KB | 50x50 polygon grid | [`/simplify-geojson`](https://geojsonkit.org/simplify-geojson) |
| `broken/broken-features-4.geojson` | 4 | Mixed | 796 B | Malformed features | [`/geojson-validator`](https://geojsonkit.org/geojson-validator) |
| `broken/broken-features-500.geojson` | 500 | Mixed | 51.4 KB | ~20% malformed data | [`/geojson-validator`](https://geojsonkit.org/geojson-validator) |

## Open in geojsonkit.org

You can use these files immediately by dragging and dropping them into any of the following 100% in-browser tools:

* [Visualizer](/geojson-viewer)
* [Validator](/geojson-validator)
* [Formatter](/geojson-formatter)
* [BBox Calculator](/geojson-bbox)
* [Simplifier](/simplify-geojson)
* [Converter to CSV](/geojson-to-csv)
* [Converter to KML](/geojson-to-kml)
* [Converter to GPX](/geojson-to-gpx)
* [CSV to GeoJSON](/csv-to-geojson)
* [KML to GeoJSON](/kml-to-geojson)
* [GPX to GeoJSON](/gpx-to-geojson)

## What this is good for

* **Map demo data**: Populate web maps quickly with points, lines, or polygons.
* **GIS parser tests**: Validate that your implementation correctly handles various GeoJSON structures.
* **RFC 7946 spec coverage**: Test compliance with the modern GeoJSON standard.
* **Simplification benchmarks**: Use the 10k-feature and 1.1MB track files for realistic stress tests of simplification algorithms.
* **BBox computation tests**: Ensure bounding boxes are calculated correctly for global datasets.
* **Format-converter validation**: Check the accuracy of conversions between GeoJSON, KML, GPX, and CSV.
* **Choropleth tutorials**: The grid polygons provide a perfect base for testing heatmaps or choropleth logic.
* **GPS-track playback**: Use the transit tracks for simulating movement and path animations.

## Notable datasets

* `world-capitals-200.geojson`: A clean list of global capitals ideal for quick point-map visualizations.
* `world-cities-10k.geojson`: A high-density point dataset for testing clustering and spatial indexing.
* `airports-5k.geojson`: A comprehensive set of global airport locations for tabular extraction tests.
* `random-gps-tracks-100.geojson`: Complex LineStrings with varying point densities for testing path rendering.
* `grid-polygons-2500.geojson`: A perfectly aligned 50x50 grid for testing spatial intersection and tiling logic.

## Coordinate system

All files in this repository use the World Geodetic System 1984 (WGS84 / EPSG:4326) datum. Coordinates are represented in decimal degrees in `[longitude, latitude]` order, following the RFC 7946 §4 standard. No specific antimeridian-crossing logic has been applied; features that straddle the 180th meridian will result in world-spanning bounding boxes in standard implementations.

## Generators

The `generators/make_datasets.py` script can be used to recreate the files in the `synthetic/` directory. It uses a fixed seed to ensure that the generated geometries remain consistent across different runs.

## Sister repos

* [jsonl-datasets](https://github.com/tinytoolkit-org/jsonl-datasets) - Paired with [jsonlkit.com](https://jsonlkit.com)
* [csv-datasets](https://github.com/tinytoolkit-org/csv-datasets) - Paired with [csvkit.org](https://csvkit.org)
* [toml-datasets](https://github.com/tinytoolkit-org/toml-datasets) - Paired with [tomlkit.com](https://tomlkit.com)

## Contributing

Contributions are welcome. Please refer to [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to suggest new datasets or report issues with existing ones.

## License

This repository is licensed under CC0 1.0 Universal. The datasets contain no proprietary basemap data; all files consist of either synthetic geometries or coordinates that are considered public common knowledge.

---
Built alongside [geojsonkit.org](https://geojsonkit.org).
