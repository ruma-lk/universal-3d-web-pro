# Visual fidelity contract

Apply to every new scene and every substantial visual revision. For recognizable real locations/products/architecture with no explicit style, default to level 3. For fictional scenes choose the level based on the brief; realistic still needs designed references. Never let budget silently lower the approved level.

| Level | Target | Permitted hero | Acceptance |
| --- | --- | --- | --- |
| 1 | Prototype/blockout | Primitives, rough proportions, placeholder maps | Explicit prototype label; interactions and spatial intent |
| 2 | Deliberately stylized | Authored stylized forms, intentional simplification | Recognizable subject for named locations; style board and coherent silhouette |
| 3 | Realistic | Licensed accurate assets, verified scans, reference-modelled or survey-derived geometry | Match canonical views, real proportions, contextual environment, plausible materials and lighting |
| 4 | Photorealistic target | High-quality source assets and camera-matched detailed geometry/materials | Level 3 plus close-up texture, optical/lighting and material realism review; achievable only with sufficient resources |

Levels are visual targets, not capability flags, numerical scores or promises. Level 3/4 identity-critical primitives or invented approximations are forbidden in accepted final output. Reference-driven procedural geometry is valid when based on actual evidence rather than generic noise. For levels 1/2 use an explicit agreed style/label; if the brief requests realism, deliver a labelled nonfinal prototype only when blocked, not a falsely accepted downgrade.

## Required steps (in this order)

1. Record subject, scope, phase, target level, intended cameras, device budget and critical distinguishing features. Set measurable tolerances with sources where available; never invent precise tolerances after rendering.
2. Collect a reference matrix: overview, at least three useful distinct canonical views for level 3/4 hero, material/detail images, terrain/site plan or measured product dimensions where appropriate, provenance and rights. Record the dates/phase and uncertainties. Verify sources independently where possible.
3. Inventory assets first. For each identity-critical model choose existing approved model, authorized scan, reference-modelled asset, or survey-derived mesh. Record source, rights, method, reference IDs, location, hash and status. If unavailable, report exactly what's missing; use a labelled placeholder only for blockout. Do not pretend a single photo yields an accurate scan.
4. Build accurate hero silhouette, site/relative geometry and camera framing before surface detail. Review neutral material/overhead views; only then add textures, environment, lights and effects. Preserve evidence-supported identity in all LODs.
5. Capture actual screenshots from a running build at desktop/mobile dimensions and at least three distinct canonical views (level 3/4). Use stable camera pose, target, FOV, time, seed, quality and viewport; record actual environment and compare matching source views, not unlike perspectives. Retain baseline and revised images; do not fabricate screenshots with image generation.
6. Review the captures with actual visual inspection. Hard criteria: identity, geometry/scale, layout, materials, environment, lighting/composition, provenance, technical behavior, and fallback. For level 4 require additional close-detail check. Use pass/fail/blocked/na (only layout/environment may be na, with rationale for inapplicability). Any failed or blocked item prevents ready status. Record evidence IDs and concrete observations; record reviewer/date; do not assert human approval if the agent alone reviewed.
7. Copy the [report template](report-template.json) to the project; replace all example values with evidence. Keep paths relative to project root and record SHA-256 for actual captures/assets (e.g. Python hashlib). Run `python <skill>/scripts/visual_gate.py <report.json> --root <project-root>`. Exit 0 means the recorded evidence meets structural rules, not that the script judged the visuals. Exit 1 means invalid report; exit 2 means blocked or failed. Keep original tests and performance checks separate. Never change target solely to make the gate pass.

## Gate use

The script verifies file containment, signatures and hashes for local image captures, evidence references, asset methods/rights, distinct views and reviewer-recorded criteria. It does not fetch links, validate rights externally, render, compare visual content, prove accurate geometry, or verify truth of an attestation. Actual visual review and provenance verification remain mandatory. Do not commit licensed images if redistribution is prohibited; use references/links plus permissible evidence in the local project. The supplied case is an intentionally blocked negative regression; it is not a generated or repaired Sigiriya model.

## Report field guide

Use schema_version 1. Reports with status blocked can retain empty evidence and blockers; ready reports require actual records. IDs are unique within each array. Each source locator must identify the actual view (e.g. distinct photo URL, archival image accession or local reference filename; the same archive homepage repeated is not three independent sources).

| Field | Required structure |
| --- | --- |
| subject, phase | Nonempty descriptions; describe current or historical phase |
| subject_kind, context | real/fictional/abstract; landmark/architecture/product/environment/other |
| target_level, style_agreement | Integer 1–4; for real level 1/2 record explicit user-approved style or prototype scope |
| status, blockers | blocked or ready; array of unresolved issue descriptions (empty for ready) |
| references | Records: id, source (specific photograph/plan/asset locator), view, rights (owned/licensed/permission/public-domain/reference-only/unknown) |
| assets | Records: id, role, source, method (approved_model/licensed_scan/reference_modelled/survey_generated/authored_original/generic_support/placeholder), identity_critical (boolean), rights, status (final/placeholder/missing), reference_ids (array), path and SHA-256 for final asset |
| captures | Records: id, view, device (desktop/mobile), camera (pose/target/FOV description), viewport (object with integer width and height), environment (actual browser/device), quality, time_seed, origin (actual-render), reference_ids, path and sha256 for PNG/JPEG/WebP |
| criteria | Object keyed by identity, geometry_scale, layout, materials, environment, lighting_composition, provenance, technical, fallback (plus close_detail at level 4); each contains result, observations, reference_ids, capture_ids; only layout/environment may be na for appropriate isolated subjects and rationale required |
| review | reviewer, date (YYYY-MM-DD), kind (agent/human/qualified-expert) |
| technical | result pass/blocked/fail, observations with measured or recorded test outcomes |

For level 3/4, each identity-critical asset must link at least three independent canonical source locators; group tiny related details into a documented hero asset collection if individual views are impractical. Require three distinct capture views AND file hashes, all with matching references. Fallback criterion cites both desktop and mobile captures; landmark, architecture and environmental projects cannot waive site layout or environment. Record an actual mobile viewport or emulation explicitly, never claim emulation proves mobile GPU performance.
