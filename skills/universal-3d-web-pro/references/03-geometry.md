# Geometry engineering

Use for: Many meshes, terrain, optimization.

## Technique selection and verification

### GPU instancing
- Implementation: Group identical geometry and material; upload per-instance transforms once unless moving.
- Acceptance: Compare draw calls with non-instanced baseline.

### Batching
- Implementation: Merge compatible static meshes only when culling remains useful; preserve materials.
- Acceptance: Compare draw calls and visible triangle count.

### Mesh simplification
- Implementation: Create artist-reviewed variants preserving silhouette, UVs and important labels.
- Acceptance: Compare close and distant screenshots.

### LOD
- Implementation: Choose screen-size thresholds with hysteresis; avoid visible popping.
- Acceptance: Move camera through all thresholds.

### Frustum culling
- Implementation: Keep bounds correct after deformation and split enormous batches by spatial tile.
- Acceptance: Verify no missing edge objects.

### Occlusion culling
- Implementation: Use conservative visibility or supported queries only when benefit exceeds cost.
- Acceptance: Check false negatives and timing.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.

## Emerging representations

### Gaussian splatting
- Implementation: Use a licensed captured scene, an engine-compatible splat renderer, spatial sorting and constrained size; provide conventional geometry or a poster on devices lacking support.
- Acceptance: Check moving viewpoint artifacts, transparency ordering, GPU memory and download size.

### Point clouds
- Implementation: Use spatial tiles, projected-point size and LOD; consider quantized positions and octree streaming for large scans.
- Acceptance: Verify scan coordinate accuracy, density, missing tiles and bounds.
