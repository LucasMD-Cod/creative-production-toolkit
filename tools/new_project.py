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
        raise SystemExit("Project name must contain letters or numbers.")
    return slug

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Human-readable project name")
    parser.add_argument("--root", type=Path, default=Path.cwd(),
                        help="Parent directory for the new project (default: current directory)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    template = repo_root / "templates" / "project" / "PROJECT_README.md"
    if not template.is_file():
        raise SystemExit(f"Template not found: {template}")

    target = args.root.resolve() / slugify(args.name)
    if target.exists():
        raise SystemExit(f"Target already exists; refusing to overwrite: {target}")

    target.mkdir(parents=True)
    for folder in FOLDERS:
        (target / folder).mkdir(parents=True, exist_ok=True)

    readme = template.read_text(encoding="utf-8").replace("# Project name", "# " + args.name)
    (target / "README.md").write_text(readme, encoding="utf-8")
    print(target)

if __name__ == "__main__":
    main()
