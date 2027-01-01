# Accessibility

Use for: All builds.

## Technique selection and verification

### Semantic fallback
- Implementation: Provide essential content and actions outside canvas; poster alt text where meaningful.
- Acceptance: Test with screen reader and JS disabled.

### Keyboard
- Implementation: Provide focusable controls and visible focus, no canvas focus trap.
- Acceptance: Complete task keyboard-only.

### Reduced motion
- Implementation: Respect prefers-reduced-motion and explicit toggle; freeze nonessential motion.
- Acceptance: Test preference changed at runtime.

### Color/contrast
- Implementation: Keep essential text in HTML with sufficient contrast independent of scene.
- Acceptance: Test bright/dark backgrounds.

### Touch targets
- Implementation: Provide generous hit regions and allow page zoom/scroll.
- Acceptance: Test coarse pointer and pinch.

### Status and errors
- Implementation: Announce loading/failure politely, avoid flashing and excessive announcements.
- Acceptance: Test slow load, fallback and retry.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
