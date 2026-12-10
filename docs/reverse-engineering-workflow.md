# Authorized motion reverse-engineering workflow

## Purpose

Reconstruct the *behavior* of a visual animation from a reference the user owns or is authorized to analyze. The goal is a clean, editable, original implementation—not extraction of protected source code or unauthorized copying of artwork, branding, or proprietary assets.

## Phase 1 — Intake and rights

Record:
- Reference file or URL and who supplied it.
- Confirmation that the user owns it or has permission to analyze it.
- Target output: web animation, Lottie, Remotion video, Blender scene, or another format.
- Target viewport / aspect ratio, duration, frame rate, and browser/device constraints.
- Which elements are behavior references and which visual assets must be replaced with original or licensed assets.

Do not bypass logins, paywalls, DRM, anti-bot protections, or other access controls. If a reference is inaccessible, ask for a supplied screen recording or exported file.

## Phase 2 — Capture

For browser references, use an authorized local capture:
- Record viewport dimensions, device scale factor, browser, and URL.
- Capture a screen recording and representative still frames.
- Record the page state and interaction that trigger the animation.
- Repeat the capture at the same dimensions to detect nondeterministic behavior.

For video/GIF references:
- Inspect frame rate, duration, dimensions, and keyframes.
- Extract representative frames with FFmpeg.
- Preserve the original reference unchanged.

## Phase 3 — Build a motion specification

Create a timeline table with:
- Element identifier and semantic role.
- Initial and final bounds (x, y, width, height).
- Start time, end time, delay, and overlap.
- Translation, scale, rotation, opacity, color, blur, and clipping changes.
- Easing curve or spring behavior.
- Stagger and parent/child relationships.
- Trigger condition and responsive behavior.

Separate observation from interpretation. Mark estimates and uncertainty explicitly. For easing, compare candidate curves against multiple frames rather than guessing from a single still.

## Phase 4 — Reconstruct

1. Choose the simplest runtime that satisfies the deliverable.
2. Create original assets or use assets with documented permission.
3. Implement layout and static states first.
4. Add motion in timeline order, using reusable tokens for duration, delay, and easing.
5. Add interaction and responsive rules.
6. Keep parameters editable and avoid hard-coded values when a shared token is appropriate.

Suggested targets:
- CSS / SVG for lightweight interface motion.
- Remotion for programmatic video and scene sequencing.
- Lottie for portable vector animation when the source format is appropriate.
- Three.js for interactive 3D and particles.
- Blender for authored 3D scenes and offline rendering.

## Phase 5 — Compare and iterate

- Capture the reconstruction at the same viewport and timing as the reference.
- Compare matching timestamps, not unrelated frames.
- Review overlays / side-by-side frames for position, scale, color, and timing drift.
- Measure bounding-box and timing differences where possible.
- Fix the largest perceptual errors first: composition, timing, easing, then micro-details.
- Repeat until the result meets the agreed acceptance criteria.

## Phase 6 — QA and handoff

Deliver:
- Editable source project.
- Rendered preview / final export.
- Motion specification and asset credits.
- Tool versions and reproducible commands.
- Known differences from the reference.
- Validation checklist: dimensions, frame rate, duration, playback, responsive states, audio sync, and licensing.

## Acceptance criteria template

| Check | Expected |
|---|---|
| Canvas / viewport | Matches agreed dimensions |
| Duration / frame rate | Matches target specification |
| Key states | All identified states represented |
| Timing / easing | No obvious drift in side-by-side review |
| Responsive behavior | Verified at agreed breakpoints |
| Assets | Original, user-owned, public-domain, or properly licensed |
| Reproducibility | Source and commands documented |

## Use of Reanimate

Reanimate may assist with browser capture, reference comparison, and iterative reconstruction. Treat its output as a starting point, not proof of pixel-perfect equivalence. Confirm its current dependencies, supported agent environment, and upstream license before installation.
