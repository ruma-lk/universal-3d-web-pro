# Photogrammetry and scan reconstruction

Treat a scan as an external asset pipeline. Do not claim photogrammetry without a reconstruction from suitable imagery and validation.

## Technique selection and verification

### Image acquisition
- Implementation: Use authorized captures with overlap, consistent exposure and multiple viewpoints. Avoid moving subjects, uncontrolled shadows and inaccessible restricted zones; follow applicable capture and drone permissions.
- Acceptance: Coverage map identifies missing sides, scale marker and image rights.

### Reconstruction
- Implementation: Select an available SfM/MVS tool such as COLMAP or a licensed service; verify its version and commands. Align cameras, inspect sparse cloud, densify and mesh or splat only when supported.
- Acceptance: Record reconstruction report, aligned camera coverage and visible errors; a single image is not a verified scan.

### Scale and alignment
- Implementation: Use measured baselines or control points; estimate scale and orientation, record residuals and transfer to local coordinates.
- Acceptance: Independent known distance and multiple views agree within project tolerance.

### Cleanup and retopology
- Implementation: Remove floating artifacts, fill only justified holes, preserve recognizable surface contours, retopologize and bake textures/normal maps. Keep untouched source scan.
- Acceptance: Compare before/after silhouette and reference details; disclose invented fill.

### Deployment choice
- Implementation: Compare mesh versus splat quality, visibility coverage, transparency ordering, transfer size, browser support and memory. Provide mobile geometry or image fallback.
- Acceptance: Load actual output, assess camera orbit, missing surfaces, artifacting and performance.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
