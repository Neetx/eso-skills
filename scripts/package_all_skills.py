#!/usr/bin/env python3
"""
Package all Aurbis skills into distributable ZIP files for Claude.ai upload.

Also copies monolithic skill files into the release directory for
copy/paste distribution and generates the INSTALL.md guide.

Usage:
    python3 scripts/package_all_skills.py

Output:
    release/zip/          - one .zip per skill, ready for Claude.ai upload
    release/monolithic/   - single-file .md skills for copy/paste tools

Exit codes:
    0  All skills packaged successfully
    1  One or more skills failed validation or packaging
"""

import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
MONOLITHIC_DIR = ROOT / "skills-monolithic"
RELEASE_DIR = ROOT / "release"
ZIP_DIR = RELEASE_DIR / "zip"
MONO_DIR = RELEASE_DIR / "monolithic"

# Files and directories to exclude from packages
EXCLUDE_DIRS = {".git", "__pycache__", ".DS_Store", "node_modules", ".venv", "venv"}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db"}

# Try to import the validator from skill-creator if available
VALIDATOR_AVAILABLE = False
try:
    sys.path.insert(0, str(Path.home() / ".agents" / "skills" / "skill-creator" / "scripts"))
    from quick_validate import validate_skill
    VALIDATOR_AVAILABLE = True
except ImportError:
    pass


def package_skill_as_zip(skill_dir: Path, output_dir: Path) -> bool:
    """Package a single skill directory as a .zip file."""
    skill_name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.exists():
        print(f"  [SKIP] {skill_name}: no SKILL.md")
        return True  # Not a failure, just not a skill

    # Validate if possible
    if VALIDATOR_AVAILABLE:
        valid, message = validate_skill(skill_dir)
        if not valid:
            print(f"  [FAIL] {skill_name}: {message}")
            return False
        if message.startswith("[WARNING]"):
            print(f"  [WARN] {skill_name}: {message}")
            return False

    # Build the zip
    zip_path = output_dir / f"{skill_name}.zip"
    try:
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for file in sorted(skill_dir.rglob("*")):
                if not file.is_file():
                    continue
                if any(part in EXCLUDE_DIRS for part in file.parts):
                    continue
                if file.name in EXCLUDE_FILES:
                    continue
                # Archive path: skill-name/SKILL.md, skill-name/references/...
                arcname = file.relative_to(skill_dir.parent)
                zf.write(file, arcname)
    except Exception as exc:
        print(f"  [FAIL] {skill_name}: {exc}")
        return False

    print(f"  [OK]   {skill_name}.zip")
    return True


def main() -> None:
    # Clean and create output directories
    if RELEASE_DIR.exists():
        shutil.rmtree(RELEASE_DIR)
    ZIP_DIR.mkdir(parents=True)
    MONO_DIR.mkdir(parents=True)

    if not VALIDATOR_AVAILABLE:
        print("[INFO] Validator not found; skipping validation (install skill-creator to enable).\n")

    # Package each skill as a ZIP
    print("Packaging skills as ZIP files...\n")
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    ok_count = 0
    fail_count = 0

    for skill_dir in skill_dirs:
        if package_skill_as_zip(skill_dir, ZIP_DIR):
            ok_count += 1
        else:
            fail_count += 1

    print(f"\n  {ok_count} packaged, {fail_count} failed\n")

    # Copy monolithic files
    print("Copying monolithic skill files...\n")
    mono_count = 0
    if MONOLITHIC_DIR.exists():
        for md_file in sorted(MONOLITHIC_DIR.glob("*.md")):
            shutil.copy2(md_file, MONO_DIR / md_file.name)
            mono_count += 1
    print(f"  {mono_count} monolithic files copied\n")

    # Summary
    print("=" * 50)
    print(f"Release directory: {RELEASE_DIR}")
    print(f"  ZIP files:       {ZIP_DIR}  ({ok_count} files)")
    print(f"  Monolithic:      {MONO_DIR}  ({mono_count} files)")
    print("=" * 50)

    if fail_count > 0:
        print(f"\n[ERROR] {fail_count} skill(s) failed. Fix errors and re-run.")
        sys.exit(1)

    print("\nDone. Upload the .zip files to Claude.ai at Customize > Skills.")


if __name__ == "__main__":
    main()
