# Cross-platform rendering

Use for: All backends, device fallback.

## Technique selection and verification

### Capability detection
- Implementation: Check secure context and adapter for WebGPU; check WebGL2 on a separate canvas.
- Acceptance: Test missing APIs and initialization rejection.

### Backend strategy
- Implementation: Choose native renderer from installed version; fallback to equivalent WebGL2 or HTML, never assume API parity.
- Acceptance: Force backend failure.

### Device tiers
- Implementation: Start conservative based on measured warm-up, not user-agent or GPU brand.
- Acceptance: Test mobile and discrete GPU.

### DPR scaling
- Implementation: Cap effective pixel ratio and resize render targets on changes.
- Acceptance: Test high DPI and rotation.

### Context loss
- Implementation: Listen for context lost/restored where supported; recreate or show poster; never retry tight loop.
- Acceptance: Simulate context loss in test.

### Browser differences
- Implementation: Verify Safari, Chromium and Firefox on actual target hardware; label unsupported extensions.
- Acceptance: Record browser and version.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
