# Creative tools catalog

This is a routing and due-diligence inventory, not a claim that every tool is installed. Upstream licenses, releases, and compatibility must be rechecked before adoption.

Status key:
- **Reviewed:** repository purpose was inspected at a high level.
- **Verify before use:** check current release, license, platform, and install instructions.
- **Integration type:** skill, application, library, API, or command-line tool.

| Resource | Type | Best use | Integration notes |
|---|---|---|---|
| [Reanimate](https://github.com/NiazMorshed2007/reanimate) | Agent skill / workflow | Reverse-engineering motion from authorized visual references | Uses browser capture and comparison workflows; upstream describes Bun, Playwright Chromium, and FFmpeg prerequisites. Verify supported agent runtime. |
| [Remotion Skills](https://github.com/remotion-dev/skills) | Agent skills | Create, edit, and render programmatic videos with Remotion | Use the official Remotion skill installer/docs; check Remotion licensing for the intended use. |
| [LottieFiles Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | Agent skill | Timing, easing, choreography, and motion-design principles | Reusable guidance; pair with a rendering tool. |
| [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Agent skill / workflow | Launch films, promos, and brand stings | Early-stage project; README indicates Node 22+, Chrome, and FFmpeg. Validate before production use. |
| [Cinetic](https://github.com/Leonxlnx/cinetic) | Agent skill / toolkit | Cinematic launch films and motion systems | Treat as a creative workflow and asset library; verify license and compatibility before reuse. |
| [MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15) | Examples / source collection | Explore motion-graphics styles and implementation patterns | Inspect each example and its asset/license terms before adapting. |
| [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) | Project / workflow | Artistic motion and visual experimentation | **Verify before use:** inspect README, license, and dependencies. |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Agent skills | Blender modeling, UVs, materials, rigging, animation, rendering, QA | README indicates Blender 5.2 LTS+; verify exact skill/runtime support. |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | CLI / media framework | Encode, decode, transcode, mux, inspect, and process media | System dependency; build/package licensing depends on configuration. Use official FFmpeg documentation. |
| [Manim Community](https://github.com/ManimCommunity/manim) | Python library / CLI | Mathematical, educational, and explanatory animation | Install in an isolated Python environment; check system dependencies and project license. |
| [AniDoodle](https://github.com/alexgreensh/anidoodle) | Code-based illustration workflow | Procedural illustration, drawing styles, and visual sequences | **Verify before use:** inspect dependencies and license. |
| [React Postprocessing](https://github.com/pmndrs/react-postprocessing) | React / Three.js library | WebGL post-processing effects | Requires a compatible React Three Fiber / Three.js stack. |
| [Three Quarks](https://github.com/Alchemist0823/three.quarks) | Three.js library | Real-time 3D particle systems | Check current Three.js compatibility and license. |
| [Librosa](https://github.com/librosa/librosa) | Python library | Audio analysis, features, tempo, and signal processing | Useful for beat/energy analysis; not a substitute for editorial judgment. |
| [WhisperX](https://github.com/m-bain/whisperX) | Speech / alignment tool | Speech transcription, word-level timestamps, and alignment | Hardware and model dependencies can be substantial; verify current setup and model terms. |
| [Openverse API](https://api.openverse.org/v1/) | API / media discovery | Discover openly licensed images and audio | API discovery is not blanket permission: verify the license and attribution of each asset. |
| [Effectcraft](https://github.com/storytold/effectcraft) | Compositor application | Layered compositing, keyframes, effects, and 3D scenes | Project maturity/platform support must be checked before production dependency. |
| [Tweakpane](https://github.com/cocopon/tweakpane) | JavaScript library | Interactive controls and parameter tuning | Useful for creative tooling and live previews. |

## Recommended routing

### Short-form and cinematic videos
Start with a brief and storyboard, use Cinetic or Motionmaxxing for direction, Remotion for code-driven scenes, and FFmpeg for final media processing. Add Blender when the visual requires 3D.

### Motion reconstruction
Use Reanimate's measurement-led workflow, then implement the result in the most suitable runtime (often CSS/SVG/Canvas/Remotion/Three.js). See `docs/reverse-engineering-workflow.md`.

### 3D and particles
Use Blender for authoring and rendering; use Three.js with Three Quarks and React Postprocessing for browser-based interactive scenes.

### Educational / technical animation
Use Manim for mathematical and diagrammatic animation. Use Remotion when the result needs broader editorial structure, captions, and multi-scene composition.

### Audio-led editing
Use librosa to inspect tempo and energy; WhisperX for transcription/alignment; FFmpeg for extraction, synchronization, and encoding.

### Asset sourcing
Use Openverse to discover candidates, then retain the asset URL, creator, license URL, attribution text, and retrieval date in the project.

## Due-diligence fields for every new integration

- Canonical upstream URL and maintainer.
- Current release / commit and date checked.
- License and attribution obligations.
- Runtime and operating-system requirements.
- Installation command and removal/update method.
- Inputs, outputs, and expected resource usage.
- Security/privacy implications.
- Minimal smoke test and known limitations.


## Agent platform and security integrations

| Resource | Type | Best use | Integration notes |
|---|---|---|---|
| [Anthropic Skills](https://github.com/anthropics/skills) | Official agent skills | Claude skill examples and production patterns | Reference upstream; scan individual skills before installing. |
| [OpenAI Plugins](https://github.com/openai/plugins) | Official OpenAI plugin examples | OpenAI ecosystem extensions | Verify each plugin's permissions, data access, and current docs. |
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Open standard | Portable skill structure across agents | Use for metadata and interoperability. |
| [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) | Security scanner | Static review of skills, prompt injection, exfiltration, MCP permissions | CI uses v2.13.9 with LLM analysis disabled. |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | Supply-chain security | Assess repository security posture | CI publishes results for this public repository. |
| [zizmor](https://github.com/zizmorcore/zizmor) | Workflow static analyzer | Detect unsafe GitHub Actions patterns | CI audits workflow definitions. |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Secret scanner | Detect tokens and credentials in Git history | CI scans history on pushes and pull requests. |
| [CodeQL](https://github.com/github/codeql) | Static application security analysis | Analyze Python and TypeScript/JavaScript code | CI uploads code-scanning results. |

See [docs/agent-integrations.md](docs/agent-integrations.md) for versions, scope, and operational notes.


## First-party operational tools

| Tool | Purpose | Inputs / outputs |
|---|---|---|
| `tools/compare_motion.py` | Estimate temporal offset and compare reference/reconstruction motion curves by segment. | Two motion-analysis JSON reports → alignment, correlation, MAE/RMSE, segment metrics. |
| `tools/client_pipeline.py` | Private local lead tracking and service quote calculation. | Lead CRUD and pricing assumptions → local JSON records and quote breakdown. |

Client records default to `.local/client-pipeline.json`, which is excluded from Git. Do not move private client data into public issues or committed files.


## Client acquisition and public presence

The `site/` directory contains the responsive Portuguese service page and client
briefing form. `.github/workflows/pages.yml` validates and publishes it through
GitHub Pages. The repository owner must enable GitHub Pages with GitHub Actions
as the build source in repository settings. A monitored business email must be
configured in `site/config.js` before the briefing form can send a request.
See `docs/site-and-deployment.md`.
