# Reflection engineering

Use for: Water, mirrors, product surfaces.

## Technique selection and verification

### Environment reflection
- Implementation: Use prefiltered environment for glossy PBR objects.
- Acceptance: Inspect roughness response.

### Planar reflections
- Implementation: Render reflected camera for flat water/mirror; clip below plane and cap update frequency.
- Acceptance: Check mirrored text and clipping.

### Cube probes
- Implementation: Update local cubemap occasionally; exclude self and cap resolution.
- Acceptance: Measure six-face cost and seams.

### Screen-space reflections
- Implementation: Use depth/normal buffer and temporal resolve; offscreen data is unavailable.
- Acceptance: Check disappearing screen-edge objects.

### Refraction
- Implementation: Use transmission or scene-color sampling with depth, fallback to tint.
- Acceptance: Check disocclusion and overlapping transparent objects.

### Water waves
- Implementation: Combine Gerstner or layered normal waves, Fresnel reflection, foam and shoreline mask.
- Acceptance: Test horizon, scale, animation and mobile cost.

### Caustics
- Implementation: Use projected procedural approximation only where motivated; true caustics expensive.
- Acceptance: Check placement beneath refractive water.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
