# Scene architecture

Use for: All builds.

## Technique selection and verification

### Coordinate space
- Implementation: Choose right-handed/engine conventions, meters and a single up axis; convert imports at boundaries.
- Acceptance: Check a labeled axis and known-sized reference.

### Scene graph
- Implementation: Separate static world, animated actors, camera rig and UI; keep local transforms meaningful.
- Acceptance: Inspect hierarchy and world transforms.

### Camera projection
- Implementation: Use perspective for depth; orthographic for technical views; choose near/far tightly.
- Acceptance: Check framing across aspect ratios and depth precision.

### Render lifecycle
- Implementation: Mount renderer once, resize with its container, stop RAF on unmount.
- Acceptance: Navigate away/back and count loops.

### Resource ownership
- Implementation: Track shared versus owned meshes, materials and textures; dispose owned resources only.
- Acceptance: Repeat mount/unmount and compare memory trends.

### Floating origin
- Implementation: For huge worlds, shift local origin around viewer while retaining high-precision world coordinates.
- Acceptance: Test far-away positions for jitter.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
