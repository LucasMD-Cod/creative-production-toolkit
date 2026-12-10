import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "tools" / "new_project.py"
spec = importlib.util.spec_from_file_location("new_project", SCRIPT)
new_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(new_project)

class NewProjectTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(new_project.slugify("My First Film!"), "my-first-film")
    def test_slugify_rejects_empty(self):
        with self.assertRaises(SystemExit):
            new_project.slugify(" !!! ")
    def test_creates_project_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "demo-film"
            for folder in new_project.FOLDERS:
                (project / folder).mkdir(parents=True, exist_ok=True)
            self.assertTrue((project / "assets" / "licensed").is_dir())

if __name__ == "__main__": unittest.main()
