#!/usr/bin/env python3
"""Sample video motion with optional OpenCV optical flow.

This estimates image-plane movement; it does not identify semantic objects or
recover an original animation's keyframes. Install opencv-python-headless to use.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from statistics import median


def percentile(values: list[float], fraction: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = (len(ordered) - 1) * fraction
    low = math.floor(index)
    high = math.ceil(index)
    if low == high:
        return ordered[low]
    return ordered[low] * (high - index) + ordered[high] * (index - low)


def describe_flow(magnitudes: list[float], angles: list[float]) -> dict:
    if not magnitudes:
        return {"median_px_per_sample": 0.0, "p95_px_per_sample": 0.0,
                "dominant_direction_degrees": None}
    # Circular mean avoids the 359°/1° wraparound problem.
    radians = [math.radians(a) for a in angles]
    x = sum(math.cos(a) for a in radians)
    y = sum(math.sin(a) for a in radians)
    direction = math.degrees(math.atan2(y, x)) % 360 if angles else None
    return {
        "median_px_per_sample": round(median(magnitudes), 4),
        "p95_px_per_sample": round(percentile(magnitudes, .95) or 0, 4),
        "dominant_direction_degrees": round(direction, 2) if direction is not None else None,
    }


def analyze_video(path: Path, sample_every: int = 2, resize_width: int = 640,
                  scene_threshold: float = 0.45) -> dict:
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        raise SystemExit(
            "Motion analysis requires optional dependencies. Install with: "
            "python -m pip install opencv-python-headless"
        ) from exc

    if not path.is_file():
        raise SystemExit(f"Input file does not exist: {path}")
    if sample_every < 1 or resize_width < 32:
        raise SystemExit("--sample-every must be >= 1 and --width must be >= 32")
    if not 0 <= scene_threshold <= 1:
        raise SystemExit("--scene-threshold must be between 0 and 1")

    capture = cv2.VideoCapture(str(path))
    if not capture.isOpened():
        raise SystemExit(f"Could not open video: {path}")
    fps = capture.get(cv2.CAP_PROP_FPS) or 0.0
    frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    duration = frame_count / fps if fps > 0 and frame_count else None

    previous = None
    previous_hist = None
    magnitudes: list[float] = []
    angles: list[float] = []
    samples = []
    cuts = []
    frame_index = 0
    sampled_index = 0
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            if frame_index % sample_every:
                frame_index += 1
                continue
            scale = min(1.0, resize_width / max(1, frame.shape[1]))
            if scale < 1:
                frame = cv2.resize(frame, (int(frame.shape[1] * scale),
                                           int(frame.shape[0] * scale)))
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            hist = cv2.calcHist([gray], [0], None, [32], [0, 256])
            cv2.normalize(hist, hist)
            timestamp = frame_index / fps if fps > 0 else None
            sample = {"frame": frame_index, "time_seconds": round(timestamp, 4)
                      if timestamp is not None else None}
            if previous is not None:
                flow = cv2.calcOpticalFlowFarneback(
                    previous, gray, None, .5, 3, 15, 3, 5, 1.2, 0
                )
                mag, ang = cv2.cartToPolar(flow[..., 0], flow[..., 1], angleInDegrees=True)
                # Ignore the lowest 10% of magnitudes to reduce codec/noise jitter.
                threshold = float(np.percentile(mag, 10))
                active = mag[mag > threshold]
                mean_mag = float(np.median(active)) if active.size else 0.0
                radians = np.deg2rad(ang[mag > threshold]) if active.size else np.array([])
                if radians.size:
                    direction = math.degrees(math.atan2(float(np.sin(radians).mean()),
                                                         float(np.cos(radians).mean()))) % 360
                    magnitudes.append(mean_mag)
                    angles.append(direction)
                similarity = float(cv2.compareHist(previous_hist, hist, cv2.HISTCMP_CORREL))
                change = max(0.0, min(1.0, 1.0 - similarity))
                sample.update({"median_flow_px": round(mean_mag, 4),
                               "histogram_change": round(change, 4)})
                if change >= scene_threshold:
                    cuts.append({"frame": frame_index, "time_seconds": sample["time_seconds"],
                                 "change_score": round(change, 4)})
            samples.append(sample)
            previous, previous_hist = gray, hist
            sampled_index += 1
            frame_index += 1
    finally:
        capture.release()

    if not samples:
        raise SystemExit("No video frames could be decoded.")
    return {
        "file": str(path.resolve()),
        "video": {"width": width, "height": height, "fps": fps or None,
                  "frame_count": frame_count or None, "duration_seconds": duration},
        "sampling": {"every_n_frames": sample_every, "sample_count": sampled_index,
                     "analysis_width": resize_width},
        "motion": describe_flow(magnitudes, angles),
        "scene_changes": cuts,
        "samples": samples,
        "limitations": [
            "Optical flow estimates apparent image-plane movement, not object identity.",
            "Camera movement, cuts, motion blur, and compression can affect the measurements.",
            "Results are descriptive estimates, not recovered source keyframes or easing curves."
        ]
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, help="Write JSON report to this path; default is stdout.")
    parser.add_argument("--sample-every", type=int, default=2)
    parser.add_argument("--width", type=int, default=640)
    parser.add_argument("--scene-threshold", type=float, default=.45)
    args = parser.parse_args()
    report = analyze_video(args.input, args.sample_every, args.width, args.scene_threshold)
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered + "\n", encoding="utf-8")
        print(f"Motion report written to {args.out.resolve()}")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
