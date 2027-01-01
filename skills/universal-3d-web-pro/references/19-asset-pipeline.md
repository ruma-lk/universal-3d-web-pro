# Asset pipeline

Use for: Blender exports, models, textures.

## Technique selection and verification

### GLB/glTF
- Implementation: Export selected objects, applied transforms, PBR maps and clips; inspect extensions.
- Acceptance: Use validator and compare render.

### FBX/OBJ conversion
- Implementation: Convert offline to glTF; check units, axes and material loss.
- Acceptance: Check dimensions and UVs.

### Meshopt/Draco
- Implementation: Compare decode CPU vs byte savings; supply compatible loader/decoder versions.
- Acceptance: Test slow devices and missing decoder.

### Texture compression
- Implementation: Choose KTX2 targets for color/data/alpha; inspect artifacts.
- Acceptance: Check fallback and texture upload.

### Asset provenance
- Implementation: Keep source, license, creator and permitted use; never scrape protected assets.
- Acceptance: Review license inventory.

### Brand fidelity
- Implementation: Keep original artwork, geometry, proportions and labels unaltered; ask for assets if absent.
- Acceptance: Compare approved source side by side.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.

### Photogrammetry
- Implementation: Obtain authorized images, reconstruct offline with calibrated scale, simplify/retopologize, bake UV textures and remove scan artifacts.
- Acceptance: Compare dimensions and texture details against source; verify provenance and inspect mesh integrity.
