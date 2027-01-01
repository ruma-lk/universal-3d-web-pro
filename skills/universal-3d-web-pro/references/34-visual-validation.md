# Screenshot-based visual validation

Run the visual acceptance gate; build success alone is never visual success. The script checks evidence completeness and integrity, not artistic perception.

## Technique selection and verification

### Capture protocol
- Implementation: Capture actual browser output for desktop/mobile and canonical identity-critical angles at stable camera, viewport, lighting, seed, time and quality tier. Save screenshots, not mockups or generated reference images.
- Acceptance: Files exist, have image signatures and recorded SHA-256; camera and device settings are documented.

### Reference matching
- Implementation: Pair each capture with a reference image or documented evidence. Normalize camera where possible; compare outline, site layout, proportions, materials and composition individually.
- Acceptance: Reviewer records observations, relevant references, capture IDs and criteria results.

### Hard acceptance criteria
- Implementation: Require identity, geometry/scale, layout, materials, environment, lighting, provenance, technical integrity and fallback as applicable; explicit n/a requires rationale and cannot waive core identity or visual integrity.
- Acceptance: Critical failure or unverified evidence prevents final acceptance.

### Human visual review
- Implementation: A reviewer actually inspects images; metrics such as SSIM or silhouette overlap are supporting tools for aligned views, not false accuracy scores. A script cannot guarantee visual fidelity.
- Acceptance: Record reviewer, capture observations, pass/fail, and remaining issues. Never label automated structure check as visual pass.

### Release classification
- Implementation: Run the visual gate for a realistic target; retain failed baseline and revised screenshots; if browser, references or assets unavailable mark blocked.
- Acceptance: Gate exits nonzero for incomplete or failed report; disclose limitations in handoff.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
