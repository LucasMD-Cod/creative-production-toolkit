# Agent operating rules

These rules apply to agents working in this repository.

## Before acting

1. Read this file, then `CATALOG.md` and the relevant workflow document.
2. Inspect the current repository state before modifying files.
3. Confirm the requested deliverable and target environment.
4. Prefer official upstream documentation and release notes for installation details.
5. Distinguish verified facts from assumptions. Mark unknown license/version/compatibility data as **Needs verification**.

## Tool selection

- Motion principles and visual direction: LottieFiles Motion Design Skill.
- Motion reconstruction from an authorized reference: Reanimate workflow.
- React-based motion graphics and programmatic video: Remotion and its skills.
- Launch-film direction and motion systems: Cinetic; evaluate Motionmaxxing as an additional specialist workflow.
- 3D modeling, animation, and rendering: Blender and blender-skills.
- Mathematical/explanatory animation: Manim.
- WebGL post-processing: pmndrs/react-postprocessing.
- Particle systems: three.quarks.
- Audio feature extraction and analysis: librosa.
- Speech recognition and alignment: WhisperX.
- Encoding, transcoding, muxing, and media inspection: FFmpeg.
- Interactive parameter panels: Tweakpane.
- Public-domain / openly licensed media discovery: Openverse API; verify each asset's license and attribution individually.
- Compositing experiments: Effectcraft; verify current maturity and platform support before relying on it.

Do not select a tool merely because it appears in the catalog. Match the tool to the deliverable and the target runtime.

## Engineering standards

- Preserve editable source files and configuration alongside final renders.
- Use deterministic settings where possible: dimensions, frame rate, duration, color space, audio sample rate, and codec.
- Keep generated assets, caches, credentials, and large renders out of Git unless explicitly required.
- Never commit API keys, tokens, cookies, private client media, or personal data.
- Use relative paths and document external dependencies.
- Add a small validation step to every workflow.
- Record tool versions and exact commands for reproducibility.
- Prefer small, reviewable commits with descriptive messages.

## Visual QA checklist

- Composition, alignment, spacing, and typography.
- Motion timing, easing, continuity, and visual hierarchy.
- Frame-rate consistency and absence of dropped/duplicated frames.
- Audio sync, loudness, clipping, and clean transitions.
- Responsive behavior when output is intended for multiple aspect ratios.
- Correct credits and licenses for all external assets.
- Final render opens and plays correctly.

## Reverse-engineering boundary

Only analyze material the user owns, is licensed to use, or is otherwise authorized to inspect. Do not bypass access controls, extract secrets, or reproduce protected assets or distinctive branding without permission. Record observations and derive an original implementation from measurable behavior.
