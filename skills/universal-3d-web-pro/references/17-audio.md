# Audio engineering

Use for: Spatial ambience and reactive visuals.

## Technique selection and verification

### Web Audio lifecycle
- Implementation: Create/resume context on explicit user interaction; close owned context.
- Acceptance: Test autoplay blocked and unmount.

### Spatial audio
- Implementation: Use listener relative positioning and bounded source distance.
- Acceptance: Check attenuation and orientation.

### Audio mixing
- Implementation: Provide master mute and gain controls; avoid clipping.
- Acceptance: Inspect peak levels.

### Environmental ambience
- Implementation: Use licensed or user-provided sound, fade looping boundaries.
- Acceptance: Check loop continuity and provenance.

### Audio-reactive visuals
- Implementation: Compute analyser bands with smoothing and limited update frequency.
- Acceptance: Test silence and unavailable audio.

### Accessibility
- Implementation: Default nonessential audio off, offer captions/text and non-audio feedback.
- Acceptance: Test without sound.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
