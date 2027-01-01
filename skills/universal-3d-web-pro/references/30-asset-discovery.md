# Asset discovery and rights

Use an asset manifest before writing scene geometry. Do not download arbitrary artifacts or execute imported scripts.

## Technique selection and verification

### Search order
- Implementation: Inspect project and user assets first; research official, open-license and authorized commercial collections or create custom assets. Search by named subject, format, fidelity, scale, and rights.
- Acceptance: Record shortlisted sources, intended role and why each was accepted/rejected.

### License approval
- Implementation: Confirm actual asset terms for use, modification, redistribution, attribution, commercial use and hosting. A public preview is not a licensed download. Ask before purchases or restricted external services.
- Acceptance: Approved license and source identifier for every shipped external asset; unresolved assets block final release.

### Technical screening
- Implementation: Inspect file type, mesh count, textures, real dimensions, UVs, material maps, extensions, animation, file size and malware risk; never execute supplied code.
- Acceptance: Asset imports in chosen renderer without unsupported dependencies; inspect wireframe and textures.

### Asset substitution
- Implementation: Use equivalent authorized assets only if identity-critical features remain intact; place generic vegetation or props in supporting roles, not named landmark replacements.
- Acceptance: Asset manifest records role, source, provenance, method, and whether final or placeholder.

### Missing asset escalation
- Implementation: State specific missing views/model/license and consequences; propose source acquisition, Blender work, schematic or alternate media. Keep prototype status until target is met.
- Acceptance: No silent substitution of lower-quality hero asset.

## Delivery gate
- Apply the master fidelity target and evidence contract. Save review evidence and unresolved issues; do not claim a pass if a critical item is unverified.
