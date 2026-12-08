#!/usr/bin/env python3
"""Package a skill folder into a <name>.skill file (a zip archive).
Zero dependencies (Python stdlib only).

Usage:
    python3 package_skill.py <path-to-skill-folder> [output-dir]

Creates <output-dir>/<folder-name>.skill containing the skill folder
(SKILL.md at <folder-name>/SKILL.md inside the archive), so it can be
shared or uploaded to surfaces that accept .skill files.
Skips caches and VCS files (.git, __pycache__, .DS_Store, *.pyc).
"""
import sys
import zipfile
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", ".DS_Store", "node_modules"}
SKIP_SUFFIXES = {".pyc", ".pyo"}


def main(argv):
    if len(argv) not in (2, 3):
        print("Usage: python3 package_skill.py <path-to-skill-folder> [output-dir]")
        return 2
    folder = Path(argv[1]).expanduser().resolve()
    if not (folder / "SKILL.md").is_file():
        print(f"Error: {folder} does not contain SKILL.md — not a skill folder.")
        return 1
    out_dir = Path(argv[2]).expanduser().resolve() if len(argv) == 3 else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{folder.name}.skill"

    count = 0
    with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(folder.rglob("*")):
            if path.is_dir():
                continue
            rel = path.relative_to(folder)
            if any(part in SKIP_DIRS for part in rel.parts):
                continue
            if path.suffix in SKIP_SUFFIXES:
                continue
            zf.write(path, arcname=str(Path(folder.name) / rel))
            count += 1

    size_kb = out_file.stat().st_size / 1024
    print(f"Packaged {count} files -> {out_file} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
