#!/usr/bin/env python3
"""Build a minimal ZIP upload for the Be-Humanizer Claude skill."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "be-humanizer"
OUT = ROOT / "dist" / "be-humanizer.zip"
REQUIRED = [SKILL_DIR / "SKILL.md", SKILL_DIR / "references" / "wikipedia_patterns.md"]

for path in REQUIRED:
    if not path.is_file():
        raise SystemExit(f"Required skill file is missing: {path.relative_to(ROOT)}")

OUT.parent.mkdir(parents=True, exist_ok=True)
with ZipFile(OUT, "w", ZIP_DEFLATED) as archive:
    for path in SKILL_DIR.rglob("*"):
        if path.is_file():
            archive.write(path, path.relative_to(SKILL_DIR.parent))

with ZipFile(OUT) as archive:
    names = set(archive.namelist())
    if "be-humanizer/SKILL.md" not in names:
        raise SystemExit("Invalid ZIP: be-humanizer/SKILL.md is not at the expected path")
    if "be-humanizer/references/wikipedia_patterns.md" not in names:
        raise SystemExit("Invalid ZIP: reference catalog is missing")

print(f"Created {OUT.relative_to(ROOT)}")
