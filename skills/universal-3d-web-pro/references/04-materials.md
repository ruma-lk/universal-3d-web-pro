# Material engineering

Use for: PBR, product and character surfaces.

## Technique selection and verification

### PBR metallic roughness
- Implementation: Use base color in sRGB, data maps linear, realistic roughness and metalness.
- Acceptance: Check under neutral HDRI and key light.

### Transmission
- Implementation: Prefer physical transmission for glass with thickness and IOR; use opaque fallback.
- Acceptance: Check sorting, background refraction and cost.

### Subsurface scattering
- Implementation: Approximate with thickness/backlight when native support absent; true SSS needs specialized shader.
- Acceptance: Compare skin/leaves under backlight.

### Clearcoat
- Implementation: Add separate coat roughness for lacquer and coated paint.
- Acceptance: Check highlights do not obscure labels.

### Anisotropy
- Implementation: Set tangent direction for brushed metal/hair where supported.
- Acceptance: Rotate light and inspect directional highlight.

### Iridescence
- Implementation: Use thickness/IOR parameters sparingly; avoid excessive rainbow colors.
- Acceptance: Check stable angle-dependent appearance.

### Emissive surfaces
- Implementation: Use emissive color for glow, optional bloom; add actual light only when needed.
- Acceptance: Verify surrounding illumination separately.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
