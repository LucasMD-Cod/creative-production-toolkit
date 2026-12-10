#!/usr/bin/env python3
"""Create a structured creative production project from the repository template."""
import argparse
import re
from pathlib import Path

FOLDERS = (
    "storyboard", "source", "assets/original", "assets/licensed",
    "audio", "renders/previews", "renders/final", "credits",
)

def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not slug:
        raise ValueError("Project name must contain letters or numbers.")
    return slug

def create_project(name: str, root: Path, template: Path) -> Path:
    if not template.is_file():
        raise FileNotFoundError(f"Template not found: {template}")
    target = root.resolve() / slugify(name)
    if target.exists():
        raise FileExistsError(f"Target already exists; refusing to overwrite: {target}")
    target.mkdir(parents=True)
    for folder in FOLDERS:
        (target / folder).mkdir(parents=True, exist_ok=True)
    readme = template.read_text(encoding="utf-8").replace("# Project name", "# " + name)
    (target / "README.md").write_text(readme, encoding="utf-8")
    return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Human-readable project name")
    parser.add_argument("--root", type=Path, default=Path.cwd(),
                        help="Parent directory for the new project (default: current directory)")
    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    template = repo_root / "templates" / "project" / "PROJECT_README.md"
    try:
        print(create_project(args.name, args.root, template))
    except (ValueError, FileExistsError, FileNotFoundError) as exc:
        raise SystemExit(str(exc))

if __name__ == "__main__":
    main()
