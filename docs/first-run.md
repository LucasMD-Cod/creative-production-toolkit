# First run

## Clone

    git clone https://github.com/LucasMD-Cod/creative-production-toolkit.git
    cd creative-production-toolkit

## Inspect the workstation

    python scripts/check-environment.py

Missing tools are not automatically failures. Install only what the chosen workflow requires. FFmpeg and ffprobe are the common baseline for video inspection and export.

## Optional agent-skill installation

Linux/macOS: `bash scripts/install-agent-skills.sh`

Windows PowerShell: `powershell -ExecutionPolicy Bypass -File .\\scripts\\install-agent-skills.ps1`

These scripts install upstream skill instructions only. They do not install Blender, FFmpeg, Chrome, Python packages, GPU drivers, or other system dependencies. Review upstream terms and confirm target-agent support first.

## Media inspection

    python tools/media_inspect.py probe path/to/reference.mp4
    python tools/media_inspect.py frames path/to/reference.mp4 --out work/reference-frames --fps 2
    python tools/media_inspect.py contact-sheet path/to/reference.mp4 --out work/contact-sheet.jpg --count 24
    python tools/media_inspect.py compare path/to/reference.mp4 path/to/reconstruction.mp4

The compare command uses FFmpeg SSIM and expects aligned videos with compatible dimensions and duration. SSIM is only one similarity signal, not an artistic or motion-quality score.

## Production

Copy templates/project/PROJECT_README.md into a new project folder. Complete the brief and rights table, create a storyboard, then follow docs/production-pipeline.md. Keep confidential footage out of external services unless explicitly authorized.


## Optional Windows workstation bootstrap

On Windows 10/11 with winget, run this from an elevated or permitted PowerShell session:

    powershell -ExecutionPolicy Bypass -File .\\scripts\\install-windows-workstation.ps1

It prompts before installing Git, Node.js LTS, Python 3.12, FFmpeg, Blender, Chrome, and Bun. Package IDs and availability can vary by source/region. Review the package list before accepting. Reopen PowerShell after installation and rerun the environment diagnostic.
