# Tool installation and environment matrix

This matrix distinguishes agent skills from actual runtime dependencies. Exact install steps change; follow the linked official documentation before installing.

| Component | Category | Prerequisites / notes | Installation reference |
|---|---|---|---|
| Skills CLI | Agent-skill manager | Node.js/npm; verify target agent support | https://github.com/vercel-labs/skills |
| Remotion | Node framework | Node.js; Chromium/headless browser for rendering; licensing review | https://www.remotion.dev/docs |
| Reanimate | Agent skill/workflow | README indicates Bun, Playwright Chromium, FFmpeg; verify agent runtime | https://github.com/NiazMorshed2007/reanimate |
| Cinetic | Agent skill + Remotion kit | Node 22+, FFmpeg 6+ with ffprobe; Remotion downloads browser shell | https://github.com/Leonxlnx/cinetic |
| Motionmaxxing | Agent skill | Node 22+, Chrome and FFmpeg; early release | https://github.com/Tejashmakwana/motionmaxxing |
| Blender | Desktop 3D application | Install official build for OS; hardware affects rendering | https://www.blender.org/download/ |
| Blender Skills | Agent skills | Requires a compatible agent and Blender environment; upstream README indicates Blender 5.2 LTS+ | https://github.com/EL4CTEO/blender-skills |
| FFmpeg | CLI/media framework | Install a trusted build; verify `ffmpeg` and `ffprobe` on PATH | https://ffmpeg.org/download.html |
| Manim Community | Python package | Python environment plus OS-level dependencies (LaTeX/system libraries may be needed) | https://docs.manim.community/en/stable/installation.html |
| librosa | Python package | Python scientific stack; optional audio backends | https://librosa.org/doc/latest/install.html |
| WhisperX | Python / ML tool | PyTorch, model downloads, and substantial compute; GPU optional but helpful | https://github.com/m-bain/whisperX |
| React Postprocessing | JavaScript library | Compatible React, Three.js, and React Three Fiber versions | https://github.com/pmndrs/react-postprocessing |
| Three Quarks | JavaScript library | Three.js version compatibility must be checked | https://github.com/Alchemist0823/three.quarks |
| Tweakpane | JavaScript library | Browser / JavaScript application | https://github.com/cocopon/tweakpane |
| Openverse API | Web API | Network access; respect API policy and per-asset licenses | https://api.openverse.org/v1/ |
| Effectcraft | Desktop/web application | Check current release, platform support, and maturity | https://github.com/storytold/effectcraft |

## Verify a workstation

Run:

```bash
python --version
node --version
npm --version
npx --version
ffmpeg -version
ffprobe -version
blender --version
```

Not every workflow requires every dependency. Install only the tools needed for the selected deliverable.
