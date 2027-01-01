# Performance engineering

Use for: All builds.

## Technique selection and verification

### Frame budget
- Implementation: Target 16.7ms desktop or 33.3ms mobile for 60/30 FPS; measure p95 frame time and GPU when supported.
- Acceptance: Capture fixed interaction after warm-up.

### Adaptive quality
- Implementation: Use hysteresis and cooldown; degrade DPR/reflections/shadow/particles stepwise; cap device DPR.
- Acceptance: Test thresholds and stable recovery.

### Draw-call optimization
- Implementation: Measure render info; instance repeated meshes and reduce material permutations.
- Acceptance: Compare visible complexity at same camera.

### Memory budgeting
- Implementation: Track estimated uncompressed textures, buffers and render targets, not just download bytes.
- Acceptance: Repeat load/unload and observe trends.

### Lazy loading
- Implementation: Load poster and essential scene first; stream optional assets with abort and error paths.
- Acceptance: Test throttled network and cancellations.

### Visibility scheduling
- Implementation: Pause hidden/background and static scenes; resume with bounded delta.
- Acceptance: Measure CPU when hidden.

### Core Web Vitals
- Implementation: Measure LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at p75 where possible; lab proxies aren't field proof.
- Acceptance: Record lab and field evidence separately.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
