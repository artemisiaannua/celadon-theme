#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild every Celadon artefact from the sources in this repository.

Usage:
    python build.py     # rebuild all artefacts
    python verify.py    # validate the result

Steps (standard library only, no third-party packages):
    1. vscode/build.py      -> vscode/themes/celadon-{light,dark}.json
    2. vscode/build_vsix.py -> vscode/dist/Celadon-<version>.vsix
    3. obsidian/build.py    -> obsidian/theme.css
    4. edge/build.py        -> edge/dist/Celadon-{Day,Night}-<version>.zip
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = [
    ("VS Code themes", ROOT / "vscode" / "build.py"),
    ("VS Code VSIX", ROOT / "vscode" / "build_vsix.py"),
    ("Obsidian theme", ROOT / "obsidian" / "build.py"),
    ("Edge packages", ROOT / "edge" / "build.py"),
]


def main():
    for label, script in STEPS:
        print("== %s: %s" % (label, script.relative_to(ROOT)))
        proc = subprocess.run([sys.executable, "-B", str(script)], cwd=str(script.parent))
        if proc.returncode != 0:
            print("FAILED: %s (exit %d)" % (label, proc.returncode), file=sys.stderr)
            return proc.returncode
    print("All artefacts rebuilt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
