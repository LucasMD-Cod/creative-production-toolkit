#!/usr/bin/env python3
"""Align two optical-flow reports and compare motion over time.

The estimated offset means: compare reference time t with reconstruction time
t + offset_seconds. This is a descriptive signal alignment, not object tracking.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from statistics import median


def load_motion(path: Path) -> tuple[list[tuple[float, float]], dict]:
    report = json.loads(path.read_text(encoding="utf-8"))
    points = [
        (float(item["time_seconds"]), float(item["median_flow_px"]))
        for item in report.get("samples", [])
        if item.get("time_seconds") is not None and item.get("median_flow_px") is not None
    ]
    points.sort()
    if len(points) < 2:
        raise ValueError(f"{path}: report must contain at least two motion samples")
    if any(b[0] <= a[0] for a, b in zip(points, points[1:])):
        raise ValueError(f"{path}: sample timestamps must be strictly increasing")
    return points, report.get("video", {})


def interpolate(points: list[tuple[float, float]], timestamp: float) -> float | None:
    if timestamp < points[0][0] or timestamp > points[-1][0]:
        return None
    lo, hi = 0, len(points) - 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if points[mid][0] <= timestamp:
            lo = mid
        else:
            hi = mid
    t0, v0 = points[lo]
    t1, v1 = points[hi]
    if timestamp == t0 or t1 == t0:
        return v0
    ratio = (timestamp - t0) / (t1 - t0)
    return v0 + (v1 - v0) * ratio


def correlation(pairs: list[tuple[float, float]]) -> float | None:
    if len(pairs) < 3:
        return None
    xs = [p[0] for p in pairs]
    ys = [p[1] for p in pairs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    dx = [x - mx for x in xs]
    dy = [y - my for y in ys]
    denom = math.sqrt(sum(x*x for x in dx) * sum(y*y for y in dy))
    return sum(x*y for x, y in zip(dx, dy)) / denom if denom else None


def compare_pairs(pairs: list[tuple[float, float]]) -> dict:
    if not pairs:
        return {"samples": 0, "mae_px": None, "rmse_px": None,
                "reference_median_px": None, "reconstruction_median_px": None}
    errors = [b - a for a, b in pairs]
    return {
        "samples": len(pairs),
        "mae_px": round(sum(abs(x) for x in errors) / len(errors), 4),
        "rmse_px": round(math.sqrt(sum(x*x for x in errors) / len(errors)), 4),
        "reference_median_px": round(median(a for a, _ in pairs), 4),
        "reconstruction_median_px": round(median(b for _, b in pairs), 4),
    }


def align_and_compare(reference: list[tuple[float, float]],
                      reconstruction: list[tuple[float, float]],
                      max_offset: float = 3.0,
                      segment_seconds: float = 2.0) -> dict:
    if max_offset < 0 or segment_seconds <= 0:
        raise ValueError("max_offset must be >= 0 and segment_seconds must be > 0")
    step = median([b[0] - a[0] for a, b in zip(reference, reference[1:])])
    if step <= 0:
        raise ValueError("reference timestamps must increase")
    steps = int(max_offset / step)
    candidates = []
    for shift in range(-steps, steps + 1):
        offset = shift * step
        pairs = []
        for timestamp, value in reference:
            other = interpolate(reconstruction, timestamp + offset)
            if other is not None:
                pairs.append((value, other))
        score = correlation(pairs)
        if score is not None:
            candidates.append((score, -abs(offset), offset, pairs))
    if candidates:
        score, _, offset, pairs = max(candidates, key=lambda item: (item[0], item[1]))
    else:
        offset = 0.0
        pairs = [(value, other) for timestamp, value in reference
                 if (other := interpolate(reconstruction, timestamp)) is not None]
        score = correlation(pairs)
    metrics = compare_pairs(pairs)
    first_time = reference[0][0]
    buckets: dict[int, list[tuple[float, float]]] = {}
    for timestamp, value in reference:
        other = interpolate(reconstruction, timestamp + offset)
        if other is not None:
            index = int((timestamp - first_time) // segment_seconds)
            buckets.setdefault(index, []).append((value, other))
    segments = []
    for index, values in sorted(buckets.items()):
        start = first_time + index * segment_seconds
        segments.append({
            "start_seconds": round(start, 3),
            "end_seconds": round(start + segment_seconds, 3),
            **compare_pairs(values),
        })
    return {
        "alignment": {
            "reconstruction_offset_seconds": round(offset, 4),
            "motion_curve_correlation": round(score, 4) if score is not None else None,
            "reference_sample_interval_seconds": round(step, 4),
        },
        "overall": metrics,
        "segments": segments,
        "interpretation": (
            "Lower MAE/RMSE indicates closer motion-magnitude curves after alignment. "
            "Correlation measures shape similarity, not visual or semantic equivalence."
        ),
        "limitations": [
            "Uses global median optical-flow magnitude; it does not track individual objects.",
            "Camera movement, cuts, cropping, resolution, and sampling can change the signal.",
            "The offset is an estimate; verify alignment with frames and visual review."
        ]
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="Reference motion-analysis JSON")
    parser.add_argument("reconstruction", type=Path, help="Reconstruction motion-analysis JSON")
    parser.add_argument("--max-offset", type=float, default=3.0,
                        help="Maximum absolute timing offset to search, in seconds")
    parser.add_argument("--segment-seconds", type=float, default=2.0)
    parser.add_argument("--out", type=Path, help="Write comparison JSON to this path")
    args = parser.parse_args()
    reference, _ = load_motion(args.reference)
    reconstruction, _ = load_motion(args.reconstruction)
    result = align_and_compare(reference, reconstruction, args.max_offset, args.segment_seconds)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered + "\n", encoding="utf-8")
        print(f"Motion comparison written to {args.out.resolve()}")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
