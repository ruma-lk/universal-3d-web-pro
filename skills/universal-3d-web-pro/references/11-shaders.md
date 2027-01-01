# Shader engineering

Use for: Custom GPU effects.

## Technique selection and verification

### GLSL
- Implementation: Use renderer's correct version and conventions; declare precision and uniforms; compile both stages.
- Acceptance: Inspect compile logs on real GPU.

### WGSL
- Implementation: Use explicit types, alignment and resource bindings; validate pipeline layout.
- Acceptance: Check backend validation errors.

### Three TSL
- Implementation: Use installed node material APIs; check WebGPU/WebGL backend coverage.
- Acceptance: Build and render on selected backend.

### Noise
- Implementation: Use bounded seeded value/simplex noise; limit octaves and avoid harsh aliasing.
- Acceptance: Inspect static and animated sampling.

### SDF/ray marching
- Implementation: Use conservative step sizes, max steps, epsilon and bounding volumes.
- Acceptance: Test grazing angles and cost.

### Shader variants
- Implementation: Compile only feature combinations needed; cache programs and avoid per-frame defines.
- Acceptance: Check program count and first-frame hitch.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
