# Spatial workflows

## Remote sensing

- Select a sensor, product level, time of day, season, resolution and acquisition geometry suited to the question. Record product IDs, tile footprints, license, dates and processing baseline. Inspect cloud, shadow, snow, saturation, sensor gaps, terrain and mixed pixels. Report eligible and valid areas. Compare like seasons and overpass times.
- For optical analysis apply product-specific scaling and offsets **before** computing indices. NDVI uses (NIR − red)/(NIR + red). State which NDWI variant you use. Guard zero denominators. Calibrate classification thresholds locally and test sensitivity to shadows and turbid water. Check index values against raw bands.
- For Landsat 8/9 Collection 2 Level-2 data see [USGS scaling](https://www.usgs.gov/faqs/how-do-i-use-a-scale-factor-landsat-level-2-science-products) and [QA flags](https://www.usgs.gov/landsat-missions/landsat-collection-2-quality-assessment-bands). Run python scripts/pixels.py sample.csv on sampled digital numbers. Confirm ST_B10 exists and inspect ST_QA and emissivity gaps separately. Surface temperature cannot establish pedestrian air temperature or heat stress on its own.
- For radar check orbit, polarization, noise, radiometric calibration, incidence angle, speckle handling and terrain correction. Mask layover and radar shadow. Distinguish power from decibels before averaging. For LiDAR verify point density, classification, vertical units, ground model and height normalization. Distinguish surfaces from bare terrain.
- For hydrology inspect drainage conditioning, stream thresholds, outlets and catchment boundaries. Avoid filling real depressions indiscriminately. For change compare co-registered grids, sensor continuity, valid common support, classification error and minimum detectable area.
- For GeoAI hold out spatial blocks and later periods. Separate overlapping tiles, buffer train-test edges, compare to a simple rule and assess independent validation samples. Report confusion matrix, per-class omission and commission, uncertainty and domain shift.

## Spatial data and maps

In QGIS, ArcGIS, GeoPandas, GDAL or PostGIS preserve an operation log with equivalent commands or model steps. For large joins index geometries in a common CRS, filter candidates, then apply exact predicates. An example using prepared data in PostGIS follows.

```sql
SELECT p.id, COUNT(z.id) AS matches
FROM samples AS p
LEFT JOIN zones AS z ON ST_Covers(z.geom, p.geom)
GROUP BY p.id;
```

Require unique non-null IDs. Inspect zero matches and boundary points assigned to multiple zones before aggregation. Confirm that a clipped area cannot exceed its source apart from tolerance. Report sensitivity to buffer distance and resolution.

For [GeoJSON](https://www.rfc-editor.org/rfc/rfc7946) export longitude then latitude in WGS 84. For tiles check zoom rules, simplification, missing tiles, bounds, attribution, legend filters, keyboard operation and low-bandwidth fallback. Protect sensitive points. Supply analysis layers separately from simplified display data.
