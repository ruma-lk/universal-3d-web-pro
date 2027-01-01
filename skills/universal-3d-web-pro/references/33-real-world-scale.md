# Real-world scale engineering

Define scene units and scale evidence before building detailed assets.

## Technique selection and verification

### Unit contract
- Implementation: Use meters internally, explicit up axis, origin and documented conversion for imports. Keep world transform and metadata consistent.
- Acceptance: Verify imported bounding boxes and scene dimensions using the same unit system.

### Calibration anchors
- Implementation: Select known site width, elevation or human-scale objects only when measured or sourced; use more than one reference, represent uncertainty.
- Acceptance: Record source, datum and tolerance; independently check another dimension.

### Relative proportions
- Implementation: Check rock height versus footprint, garden dimensions versus paths and trees, structure height versus humans; prioritize ratios in matched views.
- Acceptance: Report measured ratios and target tolerances rather than vague realism claims.

### Camera scale
- Implementation: Set camera eye height, near/far planes, view distance and field of view intentionally; avoid forced perspective to hide bad geometry.
- Acceptance: Verify close and overview views for depth and correct framing.

### Tolerance handling
- Implementation: If sources disagree, distinguish measurement datum and choose a documented authoritative survey; never average incompatible values.
- Acceptance: Record selected datum and unresolved uncertainty; do not claim surveyed accuracy.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
