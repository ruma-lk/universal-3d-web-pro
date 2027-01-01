# Sigiriya regression: reject approximate realism

Input: the user's screenshot of the interactive Sigiriya explorer (January 1, 2027). This is a visual observation only, not a source-code audit or a surveyed model. The supplied image is not redistributed in this pack; the negative fixture records its visible failure case.

Visible issues: central rock resembles a faceted cylindrical tower; sparse identical ball-like trees; flat landscape; simplified paths/pools and gardens; solid floating cloud shapes; uniformly tan rock; minimal summit geometry. The screenshot does show a navigable-looking scene and landmark controls, but does not prove they work. A deliberate low-poly interpretation could be acceptable at level 2 if commissioned, never as a level 3 final.

## Evidence to acquire
- [UNESCO Ancient City of Sigiriya](https://whc.unesco.org/en/list/202) establishes heritage context, steep rock and summit ruins; [Sri Lanka Central Cultural Fund](https://ccf.gov.lk/heritage-sites/sigiriya-rock-fortress/) provides local context for gardens/precincts. These are source leads, not a license for imagery, meshes, or measurement-grade reconstruction.
- Obtain authorized photographs from multiple sides, summit, ground, garden axis and close rock details; obtain survey/elevation/topographic plan and rights. Check discrepancies in quoted heights/datum rather than treating one unsourced dimension as exact.
- Decide current ruins versus a historically interpreted phase. Do not invent a completed ancient palace or exact lion form; label hypotheses separately.

## Remediation order and acceptance
1. Replace generic rock with licensed accurate GLB or reference-modelled/scan-derived mesh. Match outline, asymmetry, summit plateau and slopes at front, profile and opposite side.
2. Align terrain and paths, garden/pool footprints and stairs to actual referenced layout. Calibrate scale from sourced dimensions; record tolerance and uncertainty.
3. Model ruins from current reference; separate any historical interpretation. Add regional vegetation layers using masks, varied canopy assets and documented clearings. Use weathered rock UVs/materials, plausible water, sky and reference lighting; preserve local scale.
4. Capture actual desktop/mobile browser views, three canonical angles and close details. Compare with matched views and documented sources before visual acceptance. Verify original landmark navigation, loading/fallback and performance.
5. If accurate geometry or rights are unavailable, label existing representation as a schematic prototype and provide concrete missing-asset list. Do not publish as a realistic reconstruction.

The negative JSON fixture must return exit 2, including if an agent changes only the overall status to ready. A positive synthetic test validates report shape, not Sigiriya reconstruction.
