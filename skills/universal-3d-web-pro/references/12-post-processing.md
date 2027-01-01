# Post-processing

Use for: Cinematic image effects.

## Technique selection and verification

### Bloom
- Implementation: Threshold bright surfaces in linear space and render reduced resolution.
- Acceptance: Check readable labels and restrained glow.

### SSAO
- Implementation: Use depth/normal samples and radius scaled to scene, denoise.
- Acceptance: Check halos around silhouettes.

### Depth of field
- Implementation: Keep focal region readable; use depth-based blur only if needed.
- Acceptance: Inspect edges and transparent surfaces.

### Motion blur
- Implementation: Use velocity buffer or intentional approximation; disable for reduced motion.
- Acceptance: Test fast movement and UI clarity.

### Tone mapping
- Implementation: Keep one tone-map/output color transform; choose exposure before grading.
- Acceptance: Check black/white levels and highlights.

### Anti-aliasing
- Implementation: Choose MSAA for compatible targets or FXAA/TAA; consider jitter ghosting.
- Acceptance: Inspect edges and motion.

### Color grading
- Implementation: Apply subtle LUT or curves after linear lighting according to pipeline.
- Acceptance: Compare approved brand swatches.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
