# Creative Production Toolkit

A modular, agent-oriented workspace for creative production: motion design, animation, 2D/3D visuals, audio, video post-production, and authorized visual reverse engineering.

**Owner:** LucasMD-Cod  
**Status:** Foundation / v0.1  
**Principle:** orchestrate specialist tools; do not pretend that a repository, skill, API, or desktop application is interchangeable with another.

## Goals

1. Turn creative briefs into repeatable production workflows.
2. Route each task to the most suitable tool or skill.
3. Reconstruct motion from references the user owns or is authorized to analyze.
4. Produce editable source projects where possible, plus reviewable renders.
5. Track dependencies, licenses, compatibility, and validation status.
6. Keep workflows portable across agent environments instead of assuming one specific assistant.

## Project map

- `AGENTS.md` — operating rules for coding agents.
- `CATALOG.md` — inventory and routing guide for the resources in scope.
- `docs/reverse-engineering-workflow.md` — measurement-led animation reconstruction process.
- `docs/production-pipeline.md` — end-to-end production workflow.
- `skills/creative-production/SKILL.md` — reusable entry-point skill.
- `scripts/install-agent-skills.sh` — optional installer for compatible Agent Skills; it does not install desktop applications.

## Quick start

1. Read `AGENTS.md` and `CATALOG.md`.
2. Identify the deliverable: source project, rendered video, animation asset, analysis, or a combination.
3. Check the tool's official documentation and license before installing or redistributing it.
4. Use the relevant workflow under `docs/`.
5. Record versions, commands, source assets, and validation results.

## Important boundaries

- This repository is an orchestration layer, not a bundle containing every upstream project.
- The installer only installs the explicitly listed Agent Skills through the upstream `skills` CLI. It does not install Blender, FFmpeg, Manim, WhisperX, or other system dependencies.
- Never copy upstream code or skill files into this repository without checking their license and attribution requirements.
- Reverse engineering is limited to user-owned material, public-domain material, or references for which the user has permission. Recreate general motion principles; do not reproduce protected branding, artwork, or proprietary source assets without authorization.
- Do not claim a tool is installed or tested unless that has actually been verified on the target machine.

## Initial milestones

- [x] Confirm GitHub repository access and write permissions.
- [x] Create the project foundation and tool-routing documentation.
- [ ] Validate upstream repositories, versions, licenses, and installation commands.
- [ ] Add platform-specific setup and environment checks.
- [ ] Build reusable project templates and QA automation.
- [ ] Run an end-to-end pilot using a user-authorized reference.

## Contributions

Keep changes modular. Every new integration should document: purpose, upstream URL, license, prerequisites, install method, supported environments, input/output, and a minimal validation procedure.
