import importlib.util
import math
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "motion_analyze.py"
spec = importlib.util.spec_from_file_location("motion_analyze", MODULE_PATH)
motion_analyze = importlib.util.module_from_spec(spec)
spec.loader.exec_module(motion_analyze)


class MotionAnalyzeTests(unittest.TestCase):
    def test_empty_flow_has_safe_defaults(self):
        result = motion_analyze.describe_flow([], [])
        self.assertEqual(result["median_px_per_sample"], 0.0)
        self.assertIsNone(result["dominant_direction_degrees"])

    def test_percentile_interpolates(self):
        self.assertEqual(motion_analyze.percentile([0.0, 10.0], .5), 5.0)

    def test_circular_direction_mean_handles_wraparound(self):
        result = motion_analyze.describe_flow([1.0, 1.0], [359.0, 1.0])
        direction = result["dominant_direction_degrees"]
        self.assertTrue(direction < 1.1 or direction > 358.9)

    def test_missing_file_rejected_before_optional_dependency_check(self):
        with self.assertRaises(SystemExit):
            motion_analyze.analyze_video(Path("missing-reference.mp4"))


if __name__ == "__main__":
    unittest.main()
