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
        with self.assertRaises(ValueError):
            new_project.slugify(" !!! ")
    def test_creates_complete_project_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            template = Path(tmp) / "template.md"
            template.write_text("# Project name\n\n## Brief\n", encoding="utf-8")
            target = new_project.create_project("Demo Film", Path(tmp), template)
            self.assertEqual(target.name, "demo-film")
            self.assertIn("# Demo Film", (target / "README.md").read_text(encoding="utf-8"))
            for folder in new_project.FOLDERS:
                self.assertTrue((target / folder).is_dir())
    def test_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            template = root / "template.md"
            template.write_text("# Project name", encoding="utf-8")
            new_project.create_project("Demo", root, template)
            with self.assertRaises(FileExistsError):
                new_project.create_project("Demo", root, template)

if __name__ == "__main__": unittest.main()
