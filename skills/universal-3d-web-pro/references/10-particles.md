# Particle systems

Use for: Fire, smoke, rain, VFX.

## Technique selection and verification

### CPU particles
- Implementation: Use fixed pool, typed arrays and delta-time updates; avoid frame allocations.
- Acceptance: Measure GC spikes.

### GPU particles
- Implementation: Use supported compute/storage or ping-pong textures; fallback to reduced CPU pool.
- Acceptance: Check feature support and memory.

### Billboards
- Implementation: Face camera using shader or instanced quads; use sprites with appropriate alpha.
- Acceptance: Inspect overlap and perspective.

### Rain/snow
- Implementation: Use camera-relative bounded volumes, gravity/wind and deterministic respawn.
- Acceptance: Check discontinuities during movement.

### Smoke/fire
- Implementation: Use layered flipbooks or procedural opacity, premultiplied blending where appropriate.
- Acceptance: Inspect sorting and overdraw.

### Trails/sparks
- Implementation: Use bounded ribbon buffers and lifetime fade; avoid unbounded history.
- Acceptance: Check frame-time stability.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.

### Flocking
- Implementation: Use a uniform spatial grid for local neighbor searches, bounded steering and seeded initial state; cap velocities.
- Acceptance: Check separation, cohesion and predictable cost as population grows.

### Fluid approximation
- Implementation: Choose flow-map textures, height field or low-resolution solver according to visible requirements; avoid promising physically exact fluid behavior.
- Acceptance: Compare boundaries, stability and GPU time at target resolution.
