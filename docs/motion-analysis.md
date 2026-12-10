# Motion analysis and reconstruction metrics

## What the analyzer does

`tools/motion_analyze.py` samples a video and uses OpenCV Farneback optical flow
to estimate apparent pixel movement between sampled frames. It also compares
normalized grayscale histograms to flag likely scene changes. The JSON report
contains source metadata, sample timestamps, per-interval flow estimates,
dominant direction, and candidate cut points.

Install the optional dependency:

```bash
python -m pip install opencv-python-headless
python tools/motion_analyze.py reference.mp4 --sample-every 2 --width 640 --out work/motion-report.json
```

Use `--sample-every 1` for denser sampling, and tune `--scene-threshold`
between 0 and 1 for cut sensitivity. A higher threshold is more conservative.

## How to use the report

1. Confirm the reported source dimensions, frame rate, and duration.
2. Review candidate scene changes against the contact sheet; histogram changes
   can also be caused by flashes, large color changes, or rapid movement.
3. Plot `median_flow_px` over time to find motion bursts, pauses, and likely
   transition boundaries.
4. Compare reference and reconstruction at matching timestamps and dimensions.
5. Adjust timing and easing based on the actual sequence, then render again.

## Interpretation limits

Optical flow measures apparent image-plane movement, not semantic object tracks.
Camera motion, parallax, cuts, blur, occlusion, and compression can distort it.
The analyzer does not infer original keyframes, easing functions, layer hierarchy,
or design intent. Treat its output as evidence for a human-reviewed motion
specification, not as an automatic claim of pixel-perfect reconstruction.

For numerical render comparison, continue to use the existing FFmpeg SSIM
command after aligning duration, frame rate, and frame dimensions. SSIM is
sensitive to alignment and does not replace visual review.
