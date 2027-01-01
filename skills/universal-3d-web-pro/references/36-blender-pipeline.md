# Blender asset production pipeline

Use Blender or equivalent offline modeling if available; verify installation and actual version. These are workflow instructions, not a bundled Blender engine.

## Technique selection and verification

### Safe setup
- Implementation: Work on copies in project asset workspace. Set meter units, apply transforms deliberately, avoid running downloaded scripts or add-ons. Record source and Blender version.
- Acceptance: Original assets remain unchanged; inspect scene scale and import logs.

### Reference modelling
- Implementation: Use matched reference planes, sculpt or poly-model silhouette and landmarks, add geometry detail only as needed, and keep editable source.
- Acceptance: Render neutral multi-angle previews and compare against references before texturing.

### Retopo and baking
- Implementation: Duplicate high-poly source, build low-poly version with silhouette retained; unwrap, bake maps and inspect cage errors.
- Acceptance: High/low comparison passes; no normal inversion or label distortions.

### GLB export
- Implementation: Export selected mesh and required materials, apply intended axis conversion, use supported glTF extensions; validate externally and inspect with existing GLB preflight.
- Acceptance: Check file opens in target renderer, meter bounding box, textures, UVs and animation.

### Automation limits
- Implementation: Automate deterministic operations via reviewed Python scripts only after verifying bpy APIs in installed version; capture actual execution and outputs. Blender/generator unavailability is a blocker, not successful modeling.
- Acceptance: Record command, version, output and validation; no fabricated artifacts or unsupported scans.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
