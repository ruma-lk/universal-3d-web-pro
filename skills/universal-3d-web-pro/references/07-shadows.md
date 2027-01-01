# Shadow engineering

Use for: Contact and dynamic shadows.

## Technique selection and verification

### Shadow maps
- Implementation: Fit light camera tightly and select minimal resolution.
- Acceptance: Inspect texel aliasing and clipped casters.

### PCF soft shadows
- Implementation: Choose supported filtered maps and tune radius/resolution.
- Acceptance: Inspect acne and edges across depth.

### Bias/normal bias
- Implementation: Tune at actual scale without detaching contact points.
- Acceptance: Check coplanar surfaces and feet.

### Contact shadows
- Implementation: Use low-resolution localized pass or baked plane for product.
- Acceptance: Check no double-darkening.

### Cascaded shadow maps
- Implementation: Use only supported implementation; split ranges and blend transitions.
- Acceptance: Walk across splits and inspect seams.

### Baked shadows
- Implementation: Bake static receivers; avoid remapping when objects move.
- Acceptance: Verify dynamic objects still have appropriate contact.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
