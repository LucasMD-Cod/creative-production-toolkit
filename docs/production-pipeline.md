# Reusable creative production pipeline

## 1. Brief

Define audience, platform, message, duration, aspect ratio, language, visual references, brand rules, CTA, deadline, and final file formats. Identify what must be editable.

## 2. Creative direction

Produce:
- One-sentence concept.
- Script / narrative beats.
- Mood and visual language.
- Storyboard or scene list.
- Motion rules: timing, easing, transitions, typography, and color.
- Asset list with ownership/license status.

Do not begin expensive rendering before the direction is approved.

## 3. Tool routing

| Need | Preferred route |
|---|---|
| Motion language / timing | LottieFiles Motion Design Skill |
| Launch-film creative direction | Cinetic; compare Motionmaxxing |
| Programmatic scenes and video | Remotion |
| Reference motion analysis | Reanimate workflow |
| 3D assets and animation | Blender |
| Web 3D / particles | Three.js + Three Quarks |
| WebGL effects | React Postprocessing |
| Mathematical explainers | Manim |
| Speech transcription / alignment | WhisperX |
| Audio feature analysis | librosa |
| Media processing / delivery | FFmpeg |
| Creative parameter UI | Tweakpane |
| Licensed media discovery | Openverse |

## 4. Build

Work in short stages:
1. Static composition.
2. Main movement.
3. Secondary movement and transitions.
4. Typography and captions.
5. Sound design and music.
6. Responsive / format variants.
7. Final polish.

Use proxy assets and low-resolution previews during iteration. Render final quality only after timing and composition are stable.

## 5. Review

Review at normal speed and frame-by-frame. Check visual hierarchy, legibility, continuity, audio, compression artifacts, and platform specifications. Obtain user approval at meaningful creative checkpoints.

## 6. Export and archive

Keep source project, assets, credits, render settings, and final export organized. Use descriptive filenames and avoid committing large renders or licensed media to Git unless necessary.

Suggested project layout:

```text
project-name/
  brief.md
  storyboard/
  source/
  assets/
    original/
    licensed/
  audio/
  renders/
    previews/
    final/
  credits/
  README.md
```

Record exact versions and commands in the project README.
