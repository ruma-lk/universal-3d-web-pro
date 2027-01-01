# Animation engineering

Use for: Animated objects and actors.

## Technique selection and verification

### Skeletal animation
- Implementation: Use imported clips and mixer; preserve joints and retarget deliberately.
- Acceptance: Check bind pose and foot sliding.

### Morph targets
- Implementation: Animate bounded weights with mesh-specific blending.
- Acceptance: Inspect normals and extreme poses.

### Inverse kinematics
- Implementation: Use constrained chains and stable poles; fallback to authored animation.
- Acceptance: Check joint limits and reach.

### Animation blending
- Implementation: Crossfade locomotion and state transitions; keep time units consistent.
- Acceptance: Test interruptions/reset.

### Procedural motion
- Implementation: Use delta seconds and bounded sin/noise or spring dynamics.
- Acceptance: Compare across refresh rates.

### Keyframe timelines
- Implementation: Use one clock and cancel tweens on teardown; avoid layout thrash.
- Acceptance: Test replay and seek.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
