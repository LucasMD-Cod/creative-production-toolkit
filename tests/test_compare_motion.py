import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "compare_motion.py"
import importlib.util
spec = importlib.util.spec_from_file_location("compare_motion", MODULE_PATH)
compare_motion = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compare_motion)


class CompareMotionTests(unittest.TestCase):
    def test_recovers_known_timing_offset(self):
        reference = [(float(i), float((i % 5) * 3 + (i // 5))) for i in range(20)]
        # Reconstruction is delayed by one sample: ref(t) matches recon(t + 1).
        reconstruction = [(float(i), reference[max(0, i - 1)][1]) for i in range(20)]
        result = compare_motion.align_and_compare(reference, reconstruction,
                                                  max_offset=2, segment_seconds=5)
        self.assertAlmostEqual(result["alignment"]["reconstruction_offset_seconds"], 1.0)
        self.assertGreaterEqual(result["overall"]["samples"], 10)

    def test_segments_and_error_metrics_are_returned(self):
        points = [(float(i), float(i)) for i in range(10)]
        result = compare_motion.align_and_compare(points, points, max_offset=0,
                                                  segment_seconds=3)
        self.assertEqual(result["overall"]["mae_px"], 0.0)
        self.assertGreaterEqual(len(result["segments"]), 3)

    def test_load_motion_rejects_too_few_samples(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            path.write_text(json.dumps({"samples": [{"time_seconds": 0,
                                                       "median_flow_px": 1}]}))
            with self.assertRaises(ValueError):
                compare_motion.load_motion(path)

    def test_interpolation_outside_range_returns_none(self):
        points = [(0.0, 1.0), (1.0, 3.0)]
        self.assertIsNone(compare_motion.interpolate(points, 2.0))
        self.assertEqual(compare_motion.interpolate(points, 0.5), 2.0)


if __name__ == "__main__":
    unittest.main()
