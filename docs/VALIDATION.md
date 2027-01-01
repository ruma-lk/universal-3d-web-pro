# Validation and release gates

## Required checks

1. Validate all module and preset references, frontmatter and paths.
2. Execute Python tests (installer including no-overwrite behavior; GLB structure inspection).
3. Execute Node tests (adaptive quality, frame metrics and mocked capability probe).
4. Install dependencies, lock versions and build all four starters.
5. Run browser smoke checks for initialization, controls, resize, fallback, context loss, console errors and route cleanup.
6. Verify visual quality and device performance on actual desktop and mobile GPUs, not just static builds.
7. Trigger and inspect the master skill in Claude Code, OpenCode and Codex with a realistic brief, then inspect chosen modules, preservation of existing code, and evidence.
8. For realistic deliverables, run visual evidence gate and verify actual reference-based captures, rights and reviewer observations; a structural pass does not prove fidelity. Verify CI and commit SHA. Tag/release only after the explicitly required gates pass. Record any deliberately excluded experimental modules, with rationale. Do not market guidance as verified implementation.

## Current scope and known limitations

The 37 reference modules are engineering instructions, not implementations of all 220 techniques. The presets are routing data. Templates are small original demo projects, not full production experiences. The GLSL snippets and WGSL compute shader are integration references, not standalone validated pipelines. Native GPU fallback is an experimental example. Complex shader effects, XR, browser and hardware compatibility, performance targets and actual runtime agent invocation require real target environments. The GLB inspector is a container preflight only; use Khronos glTF Validator for full conformance.

Official documentation confirms supported skill paths for Claude Code, OpenCode and Codex; installer tests confirm project-layout copying and collision avoidance. These are not live agent integration tests.

## Local validation record — 2027-01-01

- Structural validator passed: 25 modules, 160 techniques, 16 presets, 36 resource links.
- Python: 2 tests passed, including installation/collision refusal for all three project agent directories, and GLB valid/truncated samples.
- Node: 4 tests passed, including quality hysteresis, frame stats and mocked capability checks.
- Production builds: Three.js, React Three Fiber, Babylon.js and native GPU all passed, using local npm dependencies. R3F and Babylon emit bundle-size warnings; their starter examples are not proof of production site performance.
- Browser smoke: attempted, blocked because the local Chromium launcher cannot find the Chromium binary. No GPU-runtime pass claimed. A GitHub Actions browser-smoke job is included to test builds on CI.
- Real device, actual WebGPU, shader integration, actual agent invocation, Windows/macOS local execution, network throttling and deployment remain unverified. Cross-platform CI has not run in this workspace.
- Release remains a candidate; no stable release or tag is authorized by this evidence alone.

## Visual Fidelity Edition source validation — 2027-01-01
- Local structural validator: 37 sequential domain references, 220 implementation/acceptance techniques, 17 routed presets, 53 resource links; pass.
- Python: 15 tests passed (preserved installer and GLB tests; 13 evidence contract tests). Node: 4 existing quality/capability tests passed.
- Sigiriya regression fixture returned exit 2 with no structural error; changing overall status alone cannot make it ready.
- Independent agent forward test for a realistic Sigiriya explorer with no model assets preserved Laravel/Inertia/React/Vite and blocked realistic completion pending evidence-led geometry. Found evidence bypasses; added duplicate hash/view, distinct source, viewport, asset coverage, applicability and explicit style-agreement checks.
- Prior GitHub run 53094468675: all three OS structure/install jobs and all four template builds passed. Browser smoke failed before execution because Playwright 1.55.1 did not support the ubuntu-latest (26.04) runner. Pin browser-smoke to ubuntu-24.04 for the next CI run; do not claim browser success before results.
- Previous 25 references, four template implementations and renderer dependency locks unchanged. No actual realistic Sigiriya model, matched render capture, photogrammetry or Blender execution was produced; the case is a negative test plan, not a repaired visual artifact. Gate only checks evidence structure and recorded observations, not truth or artistic quality. Stable release tag remains separate from this source version.
