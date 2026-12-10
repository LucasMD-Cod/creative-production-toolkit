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
python tools/motion_analyze.py reference.mp4 --sample-every 2 --width 640 --out work/reference.json
python tools/motion_analyze.py reconstruction.mp4 --sample-every 2 --width 640 --out work/reconstruction.json
python tools/compare_motion.py work/reference.json work/reconstruction.json --max-offset 3 --segment-seconds 2 --out work/comparison.json
```

Use `--sample-every 1` for denser sampling, and tune `--scene-threshold`
between 0 and 1 for cut sensitivity. A higher threshold is more conservative.

## Temporal alignment and segment comparison

`tools/compare_motion.py` searches a bounded timing offset by correlating the
reference and reconstruction's motion-magnitude curves. It then reports the
estimated offset, curve correlation, mean absolute error (MAE), root mean square
error (RMSE), and per-segment median motion values. The offset convention is
explicit: compare reference time `t` with reconstruction time `t + offset`.

Use this as a diagnostic to locate timing drift and motion sections that need
attention. The tool interpolates between sampled points, so use comparable
sampling rates and analyze videos with the same general framing and scale.

## Interpretation limits

Optical flow measures apparent image-plane movement, not semantic object tracks.
Camera motion, parallax, cuts, blur, occlusion, and compression can distort it.
The analyzer does not infer original keyframes, easing functions, layer hierarchy,
or design intent. The comparison uses a global motion signal and cannot prove
visual or semantic equivalence. Treat the reports as evidence for a
human-reviewed motion specification, not as an automatic claim of pixel-perfect
reconstruction.

For numerical render comparison, use the existing FFmpeg SSIM command after
aligning duration, frame rate, and frame dimensions. SSIM is sensitive to
alignment and does not replace visual review.
