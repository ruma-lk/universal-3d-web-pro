# Natural environment fidelity

Reconstruct the ecological and terrain context from actual references; procedural distribution supports rather than replaces observed patterns.

## Technique selection and verification

### Vegetation layers
- Implementation: Identify canopy, midstory, shrubs, ground cover and clearings from locale-specific reference. Use compatible licensed meshes/atlases for diversity, scale and silhouette.
- Acceptance: Dense canopy and open areas correspond to references; avoid toy-like repeated spheres for realistic targets.

### Spatial scattering
- Implementation: Map masks for terrain slope, elevation, water, paths, preservation zones and canopy density; use seeded clusters and variable orientation/scale.
- Acceptance: Validate no trees in pools, paths, structures or steep bare rock unless evidenced.

### Ground materials
- Implementation: Blend soil, grass, leaf litter, exposed rock using terrain masks, scale-aware UVs and texture variation; keep paths distinct.
- Acceptance: Check camera-height texture size, contact and visible repetition.

### Atmosphere and light
- Implementation: Use sky/HDRI with physically plausible exposure and sun direction; fog based on scale, distant perspective and selected weather. Clouds as sky layers or justified volumetrics.
- Acceptance: Compare horizon, shadow direction and visibility; no artificial floating solid blobs or overexposed fog plane.

### Water and performance
- Implementation: Set actual water boundary, depth cues, roughness, environment reflection and subtle ripples. Use layered LOD/instancing for foliage, not indiscriminate effects.
- Acceptance: Water matches plan and photographs; compare desktop/mobile screenshots, frame metrics and visible identity.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
