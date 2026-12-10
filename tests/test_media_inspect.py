import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "media_inspect.py"
spec = importlib.util.spec_from_file_location("media_inspect", MODULE_PATH)
media_inspect = importlib.util.module_from_spec(spec)
spec.loader.exec_module(media_inspect)


class MediaInspectTests(unittest.TestCase):
    def test_probe_requires_media_file(self):
        with self.assertRaises(FileNotFoundError):
            media_inspect.probe(Path("this-file-should-not-exist.mp4"))

    def test_require_reports_missing_binary(self):
        original = media_inspect.shutil.which
        try:
            media_inspect.shutil.which = lambda _: None
            with self.assertRaises(SystemExit):
                media_inspect.require("ffmpeg")
        finally:
            media_inspect.shutil.which = original


if __name__ == "__main__":
    unittest.main()
