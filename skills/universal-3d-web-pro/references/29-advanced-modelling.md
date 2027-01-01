# Advanced asset modelling

Prefer correct geometry at the intended viewpoints. Primitive geometry is acceptable for background repetition or explicit blockouts, not identity-critical realistic subjects.

## Technique selection and verification

### Hero mesh strategy
- Implementation: Try approved/scanned/licensed mesh first, then reference-driven manual Blender modelling. Model outline and negative spaces before surface noise. Use subdivision/sculpting only where evidence supports it.
- Acceptance: Compare silhouettes from at least three canonical views; generic proxy visibly fails if shape identity is lost.

### Mesh construction
- Implementation: Build multi-view cross-sections or sculpt against reference planes; maintain scale and asymmetry. Avoid random radial variation as a substitute for subject structure.
- Acceptance: Profile landmarks, ridge positions, overhangs, openings and summit align with reference.

### Surface breakup
- Implementation: Separate large forms, medium cracks and small mineral/erosion texture into geometry, baked normals and albedo. Avoid tessellating noise or excessive displacement.
- Acceptance: Inspect close and distant render for faceting, tiling, fake seams and material continuity.

### UV and baking
- Implementation: Use high-to-low baking with padded islands, correct normal tangent basis, and consistent texel density; preserve identity-critical edges.
- Acceptance: Render neutral diagnostic material and PBR version; inspect normal map seams and stretching.

### Simplification
- Implementation: Generate LODs from the approved hero using silhouette-aware reduction; use screen error rather than arbitrary triangle cuts.
- Acceptance: LOD transition keeps identity-defining contours; test mobile and desktop.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
