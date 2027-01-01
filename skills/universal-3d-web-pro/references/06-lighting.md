# Lighting engineering

Use for: Realistic or stylized lighting.

## Technique selection and verification

### HDRI IBL
- Implementation: Use licensed linear HDR environment and prefiltered maps; separate background intensity.
- Acceptance: Check neutral reference material.

### Key/fill/rim
- Implementation: Establish key direction, subdued fill and silhouette rim; avoid flat lighting.
- Acceptance: Compare focal point contrast.

### Area light
- Implementation: Use native supported area-light approximation or emissive card/reflection; know shadow limitations.
- Acceptance: Check highlight shape.

### Directional sun
- Implementation: Align sunlight, sky and shadow direction; use measured scene scale.
- Acceptance: Inspect ground/actor consistency.

### Light baking
- Implementation: Bake static indirect lighting with padded UV2 and linear data; dynamic actors need separate lights.
- Acceptance: Check seams and color space.

### Global illumination
- Implementation: Choose bake, probes or engine-specific real-time approximation; not default in browsers.
- Acceptance: Compare indirect lighting against reference and budget.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
