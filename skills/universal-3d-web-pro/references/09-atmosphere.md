# Atmosphere engineering

Use for: Fog, skies, clouds.

## Technique selection and verification

### Distance fog
- Implementation: Use linear/exponential fog matched to background color.
- Acceptance: Inspect far horizon blend.

### Height fog
- Implementation: Integrate density with elevation; avoid double fog on transparent surfaces.
- Acceptance: Test from ground and elevated camera.

### Volumetric light
- Implementation: Raymarch low-resolution density/shadow sampling with jitter and temporal resolve.
- Acceptance: Inspect banding and GPU time.

### God rays
- Implementation: Use occlusion mask radial blur approximation when source is screen-visible.
- Acceptance: Test offscreen source and UI separation.

### Atmospheric scattering
- Implementation: Use sky LUT or scene-compatible analytic model with sun elevation.
- Acceptance: Check twilight exposure and horizon.

### Clouds/day-night
- Implementation: Use sky dome layers or bounded volumetrics; animate parameters rather than rebuilding.
- Acceptance: Check continuity and time-of-day shadow agreement.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
