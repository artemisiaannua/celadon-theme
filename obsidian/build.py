#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Celadon for Obsidian from the vendored Minimal 9.1.4 + celadon.css.

Usage:  python build.py
Input:  upstream/minimal-9.1.4.theme.css (verbatim, MIT, pinned by SHA-256)
        celadon.css (Celadon colour/typography overlay; font families come from
                      Obsidian Settings → Appearance → Font)
        manifest.json (name = Celadon, version = package version)
Output: theme.css (base + overlay, ready to copy into .obsidian/themes/Celadon/)
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
PKG_VERSION = "1.0.0"
UPSTREAM_VERSION = "9.1.4"
UPSTREAM_SHA256 = "B63EF8A162529A06A945B51A4DACF73333B1D273660BE26C86DEF455584996A8"
THEME_NAME = "Celadon"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def main() -> int:
    base_path = HERE / "upstream" / ("minimal-%s.theme.css" % UPSTREAM_VERSION)
    overlay_path = HERE / "celadon.css"
    manifest_path = HERE / "manifest.json"
    out_path = HERE / "theme.css"

    base = base_path.read_bytes()
    overlay = overlay_path.read_bytes().replace(b"\r\n", b"\n")
    actual = sha256(base)
    if actual != UPSTREAM_SHA256:
        raise SystemExit("upstream Minimal hash mismatch: %s != %s" % (actual, UPSTREAM_SHA256))

    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    if manifest.get("name") != THEME_NAME:
        raise SystemExit("manifest name must equal the theme folder/name: %s" % THEME_NAME)
    if manifest.get("version") != PKG_VERSION:
        raise SystemExit("manifest version %r != %r" % (manifest.get("version"), PKG_VERSION))

    out = base + b"\n\n" + overlay
    text = out.decode("utf-8")

    # 2026-12-25: the theme chooses no font families. Obsidian's own
    # Appearance → Font settings own Interface / Text / Monospace. Only the
    # Minimal --font-editor bugfix remains, as a pass-through to --font-text.
    for stale in ("Sarasa", "更纱"):
        if stale in text:
            raise SystemExit("stale font name found: %s" % stale)

    # Brace sanity for the overlay (comments stripped, strings kept simple).
    bare = re.sub(r"/\*.*?\*/", "", overlay.decode("utf-8"), flags=re.S)
    for banned in ("--font-text-theme", "--font-editor-theme", "--font-interface-theme", "--font-monospace-theme"):
        if banned in bare:
            raise SystemExit("overlay must not declare a theme font stack: %s" % banned)
    if "@font-face" in bare or re.search(r"\bfont-family\s*:", bare):
        raise SystemExit("overlay must not declare font faces or families")
    if "--font-editor: var(--font-text);" not in bare:
        raise SystemExit("missing --font-editor pass-through to --font-text")
    if bare.count("{") != bare.count("}"):
        raise SystemExit("overlay braces unbalanced: %d/%d" % (bare.count("{"), bare.count("}")))
    if "/*" in bare or "*/" in bare:
        raise SystemExit("overlay has an unterminated comment")

    out_path.write_bytes(out)
    print(json.dumps({
        "theme": THEME_NAME,
        "version": PKG_VERSION,
        "upstream": "Minimal %s" % UPSTREAM_VERSION,
        "upstream_sha256": actual,
        "overlay_bytes": len(overlay),
        "theme_bytes": len(out),
        "theme_sha256": sha256(out),
        "overlay_braces": [bare.count("{"), bare.count("}")],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
