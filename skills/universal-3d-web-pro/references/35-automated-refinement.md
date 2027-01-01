# Iterative visual refinement

Prioritize identity and spatial fidelity before expensive cinematic effects. Use a bounded improvement loop with regression checks.

## Technique selection and verification

### Triage
- Implementation: Inspect actual screenshots beside matched references; list discrepancies by severity: identity, site layout, scale, surface, lighting, composition, performance.
- Acceptance: Rank identity/scale/layout ahead of bloom/fog; identify root causes rather than masking them.

### Controlled change
- Implementation: Fix one coherent group per iteration; retain previous version and camera settings. Do not replace approved asset artwork or entire framework.
- Acceptance: Compare like-for-like baseline and revised views; record changes and outcome.

### Regression proof
- Implementation: Recheck every critical view after asset changes, all target device tiers and interaction flows. Run original tests.
- Acceptance: No accepted improvement with new identity, accessibility or performance regression.

### Budget-aware refinement
- Implementation: Allocate geometry and texture detail to hero; reduce background detail, reflection frequency and render scale before sacrificing recognizable geometry.
- Acceptance: Measure frame metrics and maintain approved identity across quality tiers.

### Stop and escalate
- Implementation: After bounded attempts, unresolved identity or rights issues require report and user decision; do not loop indefinitely or claim success.
- Acceptance: Final report states actual quality level, blocked criteria and next concrete acquisition/model step.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
