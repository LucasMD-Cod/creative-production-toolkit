#!/usr/bin/env bash
set -euo pipefail

# Installs only the compatible upstream Agent Skills selected below.
# This does NOT install Blender, FFmpeg, Manim, WhisperX, or system packages.
# Review upstream licenses and requirements before running.

if ! command -v npx >/dev/null 2>&1; then
  echo "Node.js/npm (with npx) is required. Install it from the official Node.js site first." >&2
  exit 1
fi

echo "This installer adds upstream agent skills to the current agent environment."
echo "Review the upstream repositories and their licenses before proceeding."
read -r -p "Continue? [y/N] " answer
case "$answer" in
  y|Y|yes|YES) ;;
  *) echo "Cancelled."; exit 0 ;;
esac

npx --yes skills add LottieFiles/motion-design-skill
npx --yes skills add remotion-dev/skills
npx --yes skills add NiazMorshed2007/reanimate

echo
echo "Requested skill installation commands completed."
echo "Verify the skills are visible in your target agent, then install any required system dependencies separately."
echo "Cinetic, Motionmaxxing, Blender skills, and other resources are intentionally not auto-installed here."
