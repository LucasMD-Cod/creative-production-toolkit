# Creative Production Toolkit

[![Validate toolkit](https://github.com/LucasMD-Cod/creative-production-toolkit/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasMD-Cod/creative-production-toolkit/actions/workflows/validate.yml) [![Security checks](https://github.com/LucasMD-Cod/creative-production-toolkit/actions/workflows/security.yml/badge.svg)](https://github.com/LucasMD-Cod/creative-production-toolkit/actions/workflows/security.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/LucasMD-Cod/creative-production-toolkit/badge)](https://scorecard.dev/viewer/?uri=github.com/LucasMD-Cod/creative-production-toolkit)

A modular, agent-oriented workspace for creative production: motion design, animation, 2D/3D visuals, audio, video post-production, and authorized visual reverse engineering.

**Owner:** LucasMD-Cod  
**Status:** Foundation + first automation / v0.2  
**Principle:** orchestrate specialist tools; do not pretend a repository, skill, API, or desktop application is interchangeable with another.

## What is included

- Agent operating rules and a reusable creative-production skill.
- Catalog and routing guide for all upstream resources in scope.
- Measurement-led animation reconstruction workflow.
- Cross-platform agent-skill installers (Bash and PowerShell).
- Workstation diagnostic script.
- FFmpeg-backed media inspection, frame extraction, contact-sheet, and SSIM comparison CLI.
- Optional OpenCV optical-flow analyzer with motion samples and candidate scene-change detection.
- Editable Remotion sample composition.
- Responsive Portuguese service website with an automated GitHub Pages deployment workflow and a privacy-conscious briefing form.
- Project brief template, security policy, and GitHub Actions validation, including CodeQL, OpenSSF Scorecard, Gitleaks, zizmor, and SkillSpector.
- Official OpenAI / Claude agent integration references and Dependabot updates.

## Project map

- `AGENTS.md` — operating rules for coding agents.
- `.agents/skills/creative-production/SKILL.md` — repository-discoverable skill.
- `CATALOG.md` — inventory and routing guide.
- `docs/` — production, reverse engineering, first-run, installation, and rights documentation.
- `tools/media_inspect.py` — FFmpeg-backed media QA helper.
- `tools/motion_analyze.py` — optional optical-flow motion report; see `docs/motion-analysis.md`.
- `scripts/` — installers and environment diagnostics.
- `examples/remotion-motion-demo/` — editable 8-second Remotion sample.
- `templates/project/` — reusable production brief.
- `business/` and `templates/*-pt-br.md` — first-revenue playbook, client briefing, and proposal templates.
- `tools/client_pipeline.py` — private local lead tracker and quote calculator; records stay in ignored `.local/` data.
- `site/` — public-facing service page and initial client briefing; see `docs/site-and-deployment.md`.

## Quick start

Clone the repository, then inspect the workstation:

```bash
git clone https://github.com/LucasMD-Cod/creative-production-toolkit.git
cd creative-production-toolkit
python scripts/check-environment.py
```

Install agent skills only if your target agent supports the Skills CLI and you have reviewed upstream terms:

```bash
bash scripts/install-agent-skills.sh
```

Windows PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\install-agent-skills.ps1
```

Create a new production workspace:

```bash
python tools/new_project.py "My First Film" --root ./projects
```

Inspect media:

```bash
python tools/media_inspect.py probe reference.mp4
python tools/media_inspect.py frames reference.mp4 --out work/frames --fps 2
python tools/media_inspect.py contact-sheet reference.mp4 --out work/contact-sheet.jpg --count 24
python tools/media_inspect.py compare reference.mp4 reconstruction.mp4

# Compare motion timing and per-segment motion after generating both JSON reports
python tools/compare_motion.py work/reference.json work/reconstruction.json --out work/comparison.json

# Track leads privately and calculate service price floors
python tools/client_pipeline.py lead add --business "Studio Exemplo" --service "Vídeo vertical" --channel "Instagram"
python tools/client_pipeline.py lead list
python tools/client_pipeline.py quote --hours 4 --hourly-rate 60 --costs 25 --fees-percent 5 --contingency-percent 10

# Optional: install OpenCV and estimate motion / candidate cuts
python -m pip install opencv-python-headless
python tools/motion_analyze.py reference.mp4 --sample-every 2 --out work/motion-report.json
```

Run the Remotion example:

```bash
cd examples/remotion-motion-demo
npm install
npm run preview
npm run render
```

Read `docs/first-run.md` for the complete setup. The service page source is in `site/`; deployment and contact activation requirements are documented in `docs/site-and-deployment.md`. See `docs/agent-integrations.md` for official OpenAI/Claude sources and the security pipeline.

## Commercial validation

The first monetization route is a productized short-video / motion-design service. The commercial playbook defines a 14-day demand test, pricing floor formula, delivery workflow, and metrics. Start with `business/monetization-playbook-pt-br.md`; use the client intake and proposal templates. No revenue is assumed until a real client pays and accepts a delivery.

## Tool routing

- Motion principles: LottieFiles Motion Design Skill.
- Authorized motion analysis: Reanimate.
- Cinematic direction: Cinetic and Motionmaxxing.
- Programmatic video: Remotion.
- Art-driven motion: Huashu Art Motion.
- 3D authoring: Blender + Blender Skills.
- Mathematical explainers: Manim.
- Web 3D and effects: React Postprocessing + Three Quarks + Tweakpane.
- Audio: librosa + WhisperX.
- Media processing: FFmpeg.
- Openly licensed asset discovery: Openverse (verify each asset's license).

See `CATALOG.md` and `docs/tool-installation-matrix.md` for details.

## Important boundaries

- This repository is an orchestration layer, not a bundle containing every upstream project.
- Installers add upstream Agent Skills only. They do not install Blender, FFmpeg, Python, browsers, GPU drivers, or desktop applications.
- Do not copy upstream code or skill files into this repository without checking license and attribution requirements.
- Reverse engineering is limited to user-owned material, public-domain material, or references for which the user has permission. Recreate general motion principles; do not reproduce protected branding, artwork, or proprietary source assets without authorization.
- Do not claim a tool is installed or tested unless verified on the target machine.
- Keep secrets, private media, caches, and large renders out of Git.

## Milestones

- [x] Confirm GitHub write permissions.
- [x] Create project foundation and routing documentation.
- [x] Add Bash and PowerShell skill installers.
- [x] Add environment diagnostics, media-inspection, and project-scaffolding automation.
- [x] Add a Remotion sample project and verify a cloud render.
- [x] Add CI validation for Python and shell scripts.
- [ ] Validate every upstream license, release, and compatibility in detail.
- [ ] Install the local toolchain on the user's workstation (script prepared; local execution requires the user's device).
- [ ] Pilot reverse engineering with an authorized reference supplied by the user.
- [x] Add optional optical-flow motion metrics, candidate scene-change detection, tests, and usage documentation.
- [x] Add OpenSSF Scorecard, CodeQL, Gitleaks, zizmor, SkillSpector, and Dependabot automation.
- [x] Document official OpenAI and Anthropic agent integration sources and their limitations.
- [x] Add reference-vs-reconstruction temporal alignment and per-segment motion comparison.
- [x] Build the public-facing service website and automated GitHub Pages workflow.
- [ ] Enable GitHub Pages in repository settings and configure a monitored business contact address.

## Contributions

Every new integration must document canonical upstream URL, version/date checked, license, prerequisites, install/update method, supported environments, inputs/outputs, security implications, and a minimal smoke test.
