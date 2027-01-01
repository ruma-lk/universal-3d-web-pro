# Universal 3D Web Engineering Pro

A portable agent skill pack for building, improving and auditing real-time 3D web experiences. One master skill routes to 37 domain references, 220 techniques, 17 experience presets, original sample shaders, four code starters, validation scripts and adaptive-quality helpers. This is **not** a rendering engine, MCP server, AI model or guarantee that every advanced technique works on every device.

## Install

Clone or download the repository. Install Python 3.10+ and run from this repository:

| Agent | Project | User |
| --- | --- | --- |
| Claude Code | `.claude/skills/universal-3d-web-pro` | `~/.claude/skills/universal-3d-web-pro` |
| OpenCode | `.opencode/skills/universal-3d-web-pro` | `${XDG_CONFIG_HOME:-~/.config}/opencode/skills/universal-3d-web-pro` |
| Codex | `.agents/skills/universal-3d-web-pro` | `~/.agents/skills/universal-3d-web-pro` |

Project install, targeting a different project's root:
```sh
python scripts/install.py --agent codex --scope project --project /path/to/project
```
User install:
```sh
python scripts/install.py --agent claude --scope user
```
Linux/macOS: `sh scripts/install.sh --agent opencode --scope user`. Windows PowerShell: `.\scripts\install.ps1 --agent codex --scope user` (or `py -3 scripts/install.py ...`). Append `--dry-run` to inspect the destination. The installer refuses to overwrite any existing skill. To update, back up the installed directory and explicitly replace it with a verified new version. Do not install duplicate copies into multiple directories scanned by the same agent. No API keys are needed.

Manual installation: copy the complete `skills/universal-3d-web-pro` directory into the corresponding parent above. Restart or start a new agent session. Ask **“Use universal-3d-web-pro to create an interactive 3D product showcase. Preserve my existing stack, brand assets and functionality.”** Claude Code can also use `/universal-3d-web-pro`; OpenCode can mention `@universal-3d-web-pro`; Codex can select the skill from its available skills or mention its name.

Compatibility references: [Claude Code skills](https://code.claude.com/docs/en/skills), [OpenCode skills](https://opencode.ai/docs/skills/), [OpenAI skill installation](https://developers.openai.com/api/reference/cli). These folder conventions have been checked against published documentation; live agent invocation has not been tested.

## Visual Fidelity Edition (1.1.0)

The default target for named real subjects is realistic, not a blockout. The master routes to 12 new reference, reconstruction and visual QA modules, requires asset-first selection and prohibits generic identity-critical replacement geometry. Four quality levels distinguish prototype, intentionally stylized, realistic, and photorealistic targets. No guarantee of photorealism is implied.

Read the [fidelity contract](skills/universal-3d-web-pro/assets/fidelity/contract.md), the [Sigiriya negative regression](skills/universal-3d-web-pro/assets/fidelity/sigiriya-case.md), and copy the [report template](skills/universal-3d-web-pro/assets/fidelity/report-template.json) into each project. Capture actual render screenshots, match references, and record review observations. Run the structural gate:
```sh
python skills/universal-3d-web-pro/scripts/visual_gate.py /path/to/project/visual-report.json --root /path/to/project
```
Exit 0 means evidence contract passes, not that the script judges realism. Exit 1 is invalid evidence, exit 2 is blocked/failed. The provided negative regression should exit 2. Missing assets and runtime evidence block a final claim.

Existing projects: install into the same agent path after backing up the prior directory, replacing that one complete installation intentionally (the installer still refuses to overwrite). Restart the agent. Existing engine adapters, presets and path conventions are unchanged.

## Use and customize

The agent reads the concise master `SKILL.md`, then selects modules by need. Presets are routing hints, not prebuilt finished websites. Use the available engine/version; do not force migration. Each technique provides implementation/acceptance guidance. Experimental techniques (WebGPU, WGSL, advanced compute, XR, splats, ray marching, advanced GI and volumetrics) require specific hardware, APIs and runtime verification.

The 4 illustrative starters live in `skills/universal-3d-web-pro/assets/templates`:
- `threejs`: PBR-style studio, responsive render, controls and adaptive DPR.
- `r3f`: React scene, demand rendering, accessible rotate buttons and error fallback.
- `babylon`: static scene with explicit redraw and disposal.
- `native`: experimental raw WebGPU triangle with WebGL2 and HTML fallback.

Run an individual starter with Node 22+:
```sh
cd skills/universal-3d-web-pro/assets/templates/threejs
npm ci
npm run dev
npm run build
```
Keep the sibling `shared` source when adapting templates, or copy its modules into the target application; Vite starter configs support sibling imports. Dependencies and transitive versions are locked; use npm ci for reproducible installation. Inspect dependencies and current installed APIs before deployment. See [release validation](docs/VALIDATION.md).

## Tests and release

```sh
python scripts/validate.py
python -m unittest discover -s tests
node --test tests/quality.test.mjs
```

GitHub Actions runs the above on Linux, Windows and macOS, plus production builds for all starter projects. A local pass is not evidence of cloud CI, browser, hardware or actual agent invocation passes. See [quality gates](docs/VALIDATION.md).

## Ownership and licensing

Private/internal project intended for the repository owner's use. Original pack source is supplied to the owner; no public open-source license has been selected. Third-party dependency licenses remain applicable; audit dependency and external asset licenses before redistribution. No external product artwork, music or model assets are included.
