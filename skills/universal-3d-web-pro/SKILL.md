---
name: universal-3d-web-pro
description: Design, implement, audit and optimize interactive 3D web experiences, cinematic product showcases, real-time environments, WebGL/WebGPU rendering, Three.js, React Three Fiber, Babylon.js, shaders, asset-first visual fidelity, realistic landmark/product reconstruction, photographic references, 3D assets, animation, XR and responsive GPU performance. Use when creating or improving browser-based 3D scenes or integrating them into existing web apps.
---
# Universal 3D Web Engineering Pro

## Mission
Turn the user's creative brief into a visually coherent, accessible, measurable 3D experience. Enable only effects that serve the brief and target hardware. Do not migrate an existing framework or damage approved assets, branding, UI, site content or functionality. Never distort product geometry, labels or logos. No deployment or major dependency replacement without authorization.

## Visual fidelity is a hard gate
Read [visual fidelity contract](assets/fidelity/contract.md) before design. Default to **level 3 realistic** for named real-world landmarks, products and architecture unless explicitly asked for stylized or prototype. Level 1 = prototype; level 2 = intentional stylization; level 3 = realistic; level 4 = photorealistic target, not a guarantee. Never silently downgrade.
- For level 3/4, read module 26 (references), 29 (modeling), 30 (asset discovery), 33 (scale), 34 (visual validation) and 35 (refinement); add 27 (geography), 28 (scan), 31 (natural setting), 32 (architecture), 36 (Blender), 37 (heritage) where applicable.
- Collect traceable multi-view reference and measured scale/plan where relevant, audit existing assets and license, identify critical subject geometry, acquire or create accurate assets before building. Generic primitives/low-poly cylinders, spheres or noise-only shapes cannot be final identity-critical geometry for realistic subjects. Accurate reference-driven procedural generation is allowed.
- When reference coverage or accurate, rights-cleared assets are missing, state the gap and offer a labelled blockout or acquisition/modelling route. Do not claim a completed realistic reconstruction. Keep the target even if the prototype is lower fidelity.
- Before claiming visual completion, capture actual browser output (desktop/mobile and three canonical views for level 3/4). Compare with matched references on identity, geometry/scale, layout, materials, environment, lighting, provenance, technical behavior and fallback. Fix failures iteratively or report blocked. Build success, attractive effects and image generation are not evidence of a matching 3D reconstruction.
- Copy [report template](assets/fidelity/report-template.json) into the project and run [visual evidence gate](scripts/visual_gate.py) with project-root evidence files. Exit 0 only verifies report and evidence structure; actual visual judgement and asset rights still require review. Do not mark ready if any applicable criterion or test is unverified. Log reviewer and actual limitations.
- For a real landmark, use the [Sigiriya regression case](assets/fidelity/sigiriya-case.md) and [negative fixture](assets/fidelity/sigiriya-regression.json) as a guard against generic primitive substitution, not as an actual model.

## Workflow
1. Inspect repository instructions, package manifests, existing renderer/version, routes, design, assets/licenses, build/tests and baseline performance. Distinguish requested new work from existing code; decide whether 3D is even needed (video, static imagery or HTML may be better).
2. Establish the fidelity level and asset/reference contract above before choosing geometry. Set scope: purpose, visual references, main camera/interaction, asset availability, target browser/devices, reduced-motion fallback, performance budget, acceptance tests. Ask only about consequential ambiguities; otherwise state assumptions. Document a reversible change plan.
3. Select a preset from [presets.json](assets/presets/presets.json) and only relevant references below. Read scene architecture, performance, accessibility and QA on every implementation, deployment for release work. Use no more than the needed modules; do not load every file by default.
4. Choose the existing engine and use the installed version's official docs/types; check imports and APIs before writing. Prefer WebGL2 when broad support and predictability matter; use WebGPU only after feature checks and verified fallback. Prefer a static HTML/poster alternative if no supported renderer can initialize. Laravel/Inertia/Vite: keep server routes and SSR safe; mount client-only 3D in a component with teardown.
5. Art-direct before coding: one focal subject, physically plausible scale, purposeful palette, readable composition, lighting hierarchy, motion staging. Start with an explicitly nonfinal blockout if necessary, verify the identity-critical hero geometry and spatial layout, then add materials, lights and interaction. Integrate one expensive effect at a time, measure cost, and roll back regressions.
6. Implement lifecycle ownership, abort stale loads, handle resize, DPR, visibility, context loss and async errors, dispose only resources you own. One render loop. Provide semantic HTML navigation, keyboard alternatives, touch support, visible focus, reduced-motion and fallback states.
7. Validate: run existing build/tests, smoke-test routes and interactions, inspect console, shader compilation and GPU timing where available, capture representative desktop/mobile screenshots, compare against matched visual references and baseline, verify asset integrity and cleanup; execute the visual evidence gate for realistic delivery. Record actual test environment/results; distinguish estimated targets from measured results. If GPU/browser unavailable, mark runtime tests unverified.
8. Deliver a concise change summary, files changed, techniques selected and rejected, budgets and measurements, known limitations plus rollback steps. Do not claim a feature works or tests passed unless verified.

## Routing index
Read the modules below when the output requires their domain. Each includes implementation procedure, tradeoffs, validation and failure handling. Advanced techniques are design guidance, not automatically installed renderers.

- [Scene architecture](references/01-scene-architecture.md) — All builds.
- [Environment generation](references/02-environment.md) — Landscapes, cities, forests.
- [Geometry engineering](references/03-geometry.md) — Many meshes, terrain, optimization.
- [Material engineering](references/04-materials.md) — PBR, product and character surfaces.
- [Texture engineering](references/05-textures.md) — Asset maps, UVs, memory.
- [Lighting engineering](references/06-lighting.md) — Realistic or stylized lighting.
- [Shadow engineering](references/07-shadows.md) — Contact and dynamic shadows.
- [Reflection engineering](references/08-reflections.md) — Water, mirrors, product surfaces.
- [Atmosphere engineering](references/09-atmosphere.md) — Fog, skies, clouds.
- [Particle systems](references/10-particles.md) — Fire, smoke, rain, VFX.
- [Shader engineering](references/11-shaders.md) — Custom GPU effects.
- [Post-processing](references/12-post-processing.md) — Cinematic image effects.
- [Animation engineering](references/13-animation.md) — Animated objects and actors.
- [Cinematic engineering](references/14-cinematic.md) — Camera storytelling, visual direction.
- [Physics simulation](references/15-physics.md) — Object motion and collisions.
- [Interaction engineering](references/16-interaction.md) — Controls, picking, gestures.
- [Audio engineering](references/17-audio.md) — Spatial ambience and reactive visuals.
- [Web experience design](references/18-web-experience.md) — Websites, framework integration.
- [Asset pipeline](references/19-asset-pipeline.md) — Blender exports, models, textures.
- [Performance engineering](references/20-performance.md) — All builds.
- [Cross-platform rendering](references/21-cross-platform.md) — All backends, device fallback.
- [XR engineering](references/22-xr.md) — AR, VR and immersive sessions.
- [Accessibility](references/23-accessibility.md) — All builds.
- [Testing and debugging](references/24-qa.md) — All builds.
- [Production deployment](references/25-deployment.md) — Release, CDN and operations.

- [Visual reference intelligence](references/26-reference-intelligence.md) — Real or realistic subject research.
- [Geographic reconstruction](references/27-geographic-reconstruction.md) — Real-world site/terrain.
- [Photogrammetry and scan reconstruction](references/28-photogrammetry.md) — Captured or scanned geometry.
- [Advanced asset modelling](references/29-advanced-modelling.md) — Identity-critical mesh construction.
- [Asset discovery and rights](references/30-asset-discovery.md) — Asset acquisition and rights.
- [Natural environment fidelity](references/31-natural-environments.md) — Realistic natural setting.
- [Architectural and archaeological reconstruction](references/32-architectural-reconstruction.md) — Buildings, heritage, archaeology.
- [Real-world scale engineering](references/33-real-world-scale.md) — Measured scale and proportion.
- [Screenshot-based visual validation](references/34-visual-validation.md) — Visual release gate.
- [Iterative visual refinement](references/35-automated-refinement.md) — Screenshot-driven iteration.
- [Blender asset production pipeline](references/36-blender-pipeline.md) — Offline modelling and asset export.
- [Historical and cultural accuracy](references/37-historical-accuracy.md) — Heritage and historical phases.

## Reusable implementation assets
- [Quality controller and frame metrics](assets/templates/shared/quality.mjs) — pure JS helpers; [capability probe](assets/templates/shared/capabilities.mjs) — browser-only.
- [Three.js starter](assets/templates/threejs/index.html), [React Three Fiber starter](assets/templates/r3f/src/App.jsx), [Babylon.js starter](assets/templates/babylon/index.html): adapt to existing stack, never replace it automatically.
- [GLSL water surface](assets/shaders/water.glsl), [GLSL value noise](assets/shaders/noise.glsl), [WGSL particle compute](assets/shaders/particles.wgsl): reference snippets requiring engine integration and GPU verification; experimental until compiled.
- [Asset inspection](scripts/inspect_glb.py) — checks GLB container structure, not full glTF conformance.
- [Native GPU fallback starter](assets/templates/native/main.js) — experimental WebGPU triangle, WebGL2 fallback and HTML fallback; verify on target browsers before adopting.
