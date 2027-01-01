# Interaction engineering

Use for: Controls, picking, gestures.

## Technique selection and verification

### Raycasting
- Implementation: Convert pointer from canvas bounds to normalized coordinates; query picking layer.
- Acceptance: Test CSS scaling and resize.

### Orbit controls
- Implementation: Bound distance/polar angle, damping and touch; allow HTML navigation.
- Acceptance: Test keyboard and touch alternative.

### Object dragging
- Implementation: Drag on explicit plane/constraint; use pointer capture and cancel.
- Acceptance: Test release outside canvas.

### Hover/select
- Implementation: Keep stable IDs and separate visual selection from source state.
- Acceptance: Test touch selection without hover.

### Gestures
- Implementation: Avoid trapping page scroll; support pinch only within intentionally active canvas.
- Acceptance: Test multi-touch and scroll.

### Scroll animation
- Implementation: Map normalized progress to deterministic state; use document scroll not wheel capture.
- Acceptance: Test refresh mid-page and reduced motion.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
