#!/usr/bin/env python3
"""Small FFmpeg-backed helper for reproducible creative QA.

Commands:
  probe INPUT
  frames INPUT --out DIR [--fps 2] [--width 960]
  contact-sheet INPUT --out FILE [--count 24] [--width 320]
  compare REFERENCE CANDIDATE

Requires ffmpeg and ffprobe on PATH. Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def require(binary: str) -> str:
    found = shutil.which(binary)
    if not found:
        raise SystemExit(f"Required executable not found on PATH: {binary}")
    return found


def run(args: list[str]) -> str:
    proc = subprocess.run(args, check=False, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE)
    if proc.returncode:
        raise SystemExit(proc.stderr.strip() or f"Command failed: {' '.join(args)}")
    return proc.stdout


def probe(path: Path) -> dict:
    require("ffprobe")
    raw = run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
               "-of", "json", str(path)])
    data = json.loads(raw)
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams if s.get("codec_type") == "audio"), {})
    return {
        "file": str(path.resolve()),
        "format": fmt.get("format_name"),
        "duration_seconds": float(fmt["duration"]) if fmt.get("duration") else None,
        "size_bytes": int(fmt["size"]) if fmt.get("size") else path.stat().st_size,
        "video": {k: video.get(k) for k in
                  ("codec_name", "width", "height", "r_frame_rate", "avg_frame_rate", "pix_fmt")},
        "audio": {k: audio.get(k) for k in
                  ("codec_name", "sample_rate", "channels", "channel_layout")},
    }


def extract_frames(args: argparse.Namespace) -> None:
    require("ffmpeg")
    args.out.mkdir(parents=True, exist_ok=True)
    pattern = args.out / "frame_%06d.png"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(args.input),
         "-vf", f"fps={args.fps},scale='min({args.width},iw)':-2",
         "-vsync", "0", str(pattern)])
    count = len(list(args.out.glob("frame_*.png")))
    print(json.dumps({"output": str(args.out.resolve()), "frames": count}, indent=2))


def contact_sheet(args: argparse.Namespace) -> None:
    require("ffmpeg")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    # Sample evenly across the clip and tile the sampled frames.
    duration = probe(args.input)["duration_seconds"]
    if not duration or duration <= 0:
        raise SystemExit("Could not determine media duration.")
    fps = args.count / duration
    cols = min(6, args.count)
    rows = (args.count + cols - 1) // cols
    vf = (f"fps={fps},scale={args.width}:-2,"
          f"tile={cols}x{rows}:padding=12:margin=12")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(args.input),
         "-vf", vf, "-frames:v", "1", str(args.out)])
    print(str(args.out.resolve()))


def compare(args: argparse.Namespace) -> None:
    require("ffmpeg")
    # SSIM is a useful signal, not a complete perceptual or motion-quality score.
    output = run(["ffmpeg", "-hide_banner", "-i", str(args.reference),
                  "-i", str(args.candidate), "-lavfi", "ssim", "-f", "null", "-"])
    lines = [line.strip() for line in output.splitlines() if "SSIM" in line]
    print("\n".join(lines) if lines else output[-2000:])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("probe", help="Print technical media metadata as JSON")
    p.add_argument("input", type=Path)
    p.set_defaults(func=lambda a: print(json.dumps(probe(a.input), indent=2)))

    p = sub.add_parser("frames", help="Extract sampled PNG frames")
    p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--fps", type=float, default=2.0)
    p.add_argument("--width", type=int, default=960)
    p.set_defaults(func=extract_frames)

    p = sub.add_parser("contact-sheet", help="Create a contact sheet")
    p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--count", type=int, default=24)
    p.add_argument("--width", type=int, default=320)
    p.set_defaults(func=contact_sheet)

    p = sub.add_parser("compare", help="Compare two aligned videos with FFmpeg SSIM")
    p.add_argument("reference", type=Path)
    p.add_argument("candidate", type=Path)
    p.set_defaults(func=compare)

    args = parser.parse_args()
    if hasattr(args, "input") and not args.input.is_file():
        raise SystemExit(f"Input file does not exist: {args.input}")
    if getattr(args, "command", "") == "compare":
        if not args.reference.is_file() or not args.candidate.is_file():
            raise SystemExit("Both reference and candidate files must exist.")
    if getattr(args, "command", "") == "frames" and (args.fps <= 0 or args.width <= 0):
        raise SystemExit("--fps and --width must be positive.")
    if getattr(args, "command", "") == "contact-sheet" and (args.count <= 0 or args.width <= 0):
        raise SystemExit("--count and --width must be positive.")
    args.func(args)


if __name__ == "__main__":
    main()
