# Physics simulation

Use for: Object motion and collisions.

## Technique selection and verification

### Rigid bodies
- Implementation: Use supported engine fixed step with units, gravity and sleep.
- Acceptance: Verify collision and rest stability.

### Collider proxies
- Implementation: Prefer simple hulls for dynamic shapes; static triangle mesh only when appropriate.
- Acceptance: Inspect collision visualizations.

### Fixed timestep
- Implementation: Accumulate bounded delta and cap substeps to avoid spiral of death.
- Acceptance: Test low FPS stability.

### Constraints
- Implementation: Set joint limits and damping for hinges/ropes; prevent explosive overlap.
- Acceptance: Test extremes.

### Cloth/soft bodies
- Implementation: Use approximate low-resolution proxy or authored animation on mobile.
- Acceptance: Check penetration and cost.

### Continuous collision
- Implementation: Enable CCD only on fast small bodies needing it.
- Acceptance: Test tunneling without excessive CPU.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
