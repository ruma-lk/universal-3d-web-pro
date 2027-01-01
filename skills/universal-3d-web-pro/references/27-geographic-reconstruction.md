# Geographic reconstruction

For a real location, use authoritative spatial data, not a generic flat plane. Choose meaningful bounds, scale and detail.

## Technique selection and verification

### Coordinate reference
- Implementation: Record longitude/latitude datum and dataset CRS; transform into a metric local frame using documented projection, local ENU or GIS tools. Keep mapping metadata and axis convention.
- Acceptance: Known control points align with acceptable documented error; no degree-to-meter shortcuts for large areas.

### Elevation mesh
- Implementation: Acquire licensed DEM or surveyed height points. Choose extent, resolution, interpolation and no-data strategy; construct tiles and align elevation datum. Separate terrain from buildings and cliffs.
- Acceptance: Check hill profile, elevation extrema, missing cells, tile seams and reference landmarks.

### Landmark terrain
- Implementation: A coarse DEM often cannot resolve vertical faces, overhangs or small ruins. Use a licensed scan or multi-view reconstruction for the hero mesh; blend base into terrain without duplicate geometry.
- Acceptance: Canonical views match recognizable outline; mesh footprint and base remain registered.

### Site layout
- Implementation: Georeference maps and surveyed paths, water, gardens and structures; digitize or import polygons with attribution, not decorative random placement.
- Acceptance: Compare overhead screenshot to control points and plan orientation; preserve actual relative positions.

### Terrain LOD and context
- Implementation: Choose detail rings by viewing distance, blend edges and keep the hero stable at all quality tiers. Do not exaggerate elevation without an explicit visualization label.
- Acceptance: Inspect near and distant views, mobile detail reduction and geographic consistency.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
