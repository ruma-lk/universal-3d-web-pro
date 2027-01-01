# Web experience design

Use for: Websites, framework integration.

## Technique selection and verification

### Progressive enhancement
- Implementation: Render meaningful DOM content/poster before 3D loads.
- Acceptance: Test JS disabled and renderer failure.

### Responsive camera
- Implementation: Fit bounding box to viewport and breakpoint intent; don't stretch render.
- Acceptance: Test portrait and ultrawide.

### Client-only mount
- Implementation: Avoid window/WebGL during SSR; dynamic import or client effect; preserve Laravel/Inertia routes.
- Acceptance: Test SSR hydration and navigation.

### Scroll storytelling
- Implementation: Keep normal scrolling and semantic section anchors; pause offscreen.
- Acceptance: Test scroll restoration.

### HTML overlays
- Implementation: Use DOM text/buttons; project anchor points only where needed.
- Acceptance: Verify tab order and focus.

### Framework adapters
- Implementation: Reuse existing React/Vue/Svelte lifecycle; avoid global singleton leaks.
- Acceptance: Test strict-mode remount and HMR.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
