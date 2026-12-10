#!/usr/bin/env bash
set -euo pipefail
if ! command -v npx >/dev/null 2>&1; then
  echo "Install Node.js 22+ (npm/npx) first." >&2; exit 1
fi
echo "Installs Agent Skills only; it does not install system applications."
read -r -p "Install all listed upstream skills? [y/N] " answer
case "$answer" in y|Y|yes|YES) ;; *) echo "Cancelled."; exit 0 ;; esac
repos=("LottieFiles/motion-design-skill" "remotion-dev/skills" "NiazMorshed2007/reanimate" "Leonxlnx/cinetic" "Tejashmakwana/motionmaxxing" "EL4CTEO/blender-skills" "alchaincyf/huashu-art-motion")
for repo in "${repos[@]}"; do
  echo "==> $repo"; npx --yes skills add "$repo"
done
echo "Done. Verify skills in the target agent; install FFmpeg, Blender, Chrome, etc. separately."
