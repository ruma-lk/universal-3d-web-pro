# Texture engineering

Use for: Asset maps, UVs, memory.

## Technique selection and verification

### UV mapping
- Implementation: Check seam placement, texel density and orientation including imported flip conventions.
- Acceptance: Inspect checker texture and text labels.

### Texture atlases
- Implementation: Pack compatible assets with padding and mip bleed protection.
- Acceptance: Inspect distant edges and texture sampling.

### Normal mapping
- Implementation: Use tangent-space normal map with correct handedness and linear data.
- Acceptance: Check moving light across seams.

### Height/displacement
- Implementation: Use real geometry only when silhouette requires it; use parallax cautiously.
- Acceptance: Inspect side view and grazing angles.

### Triplanar mapping
- Implementation: Blend world/local axis samples using normal weights; avoid swimming on moving actors.
- Acceptance: Inspect seams and movement.

### KTX2/Basis
- Implementation: Transcode supported formats after testing alpha, normal quality and decoder paths.
- Acceptance: Measure download and GPU memory.

### Mipmaps/anisotropy
- Implementation: Keep mipmaps for minification and bound anisotropy by device.
- Acceptance: Check shimmering at oblique angles.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
