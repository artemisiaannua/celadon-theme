#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the Celadon repository: versions, palette, artefacts and hygiene.

Usage:
    python verify.py

Exit code 0 when every check passes, 1 otherwise. Standard library only.
"""
import base64
import hashlib
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent
RESULTS = []

MINIMAL_SHA256 = "B63EF8A162529A06A945B51A4DACF73333B1D273660BE26C86DEF455584996A8"


def check(cond, msg):
    RESULTS.append((bool(cond), msg))
    return bool(cond)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest().upper()


def palette_sets(pal):
    out = {}
    for mode in ("light", "dark"):
        vals = set()
        for v in pal[mode].values():
            if isinstance(v, str):
                vals.add(v.upper())
            elif isinstance(v, list):
                vals.update(x.upper() for x in v)
        out[mode] = vals
    return out


def png_size(path):
    data = Path(path).read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG: %s" % path)
    return struct.unpack(">II", data[16:24])


def ext_id_from_key(key_b64):
    hx = hashlib.sha256(base64.b64decode(key_b64)).hexdigest()[:32]
    return "".join(chr(ord("a") + int(c, 16)) for c in hx)


def _der_len(b, i):
    first = b[i]
    if first < 0x80:
        return first, i + 1
    n = first & 0x7F
    return int.from_bytes(b[i + 1:i + 1 + n], "big"), i + 1 + n


def _tlv(b, i):
    tag = b[i]
    length, j = _der_len(b, i + 1)
    return tag, b[j:j + length], j + length


def _ints(der):
    tag, body, _ = _tlv(der, 0)
    assert tag == 0x30
    out, i = [], 0
    while i < len(body):
        t, val, i = _tlv(body, i)
        assert t == 0x02
        out.append(int.from_bytes(val, "big"))
    return out


def _spki_ints(spki):
    _, body, _ = _tlv(spki, 0)
    i = 0
    _, _, i = _tlv(body, i)
    t, bitstr, i = _tlv(body, i)
    assert t == 0x03 and bitstr[0] == 0
    return _ints(bitstr[1:])


def _varint(b, i):
    shift, val = 0, 0
    while True:
        byte = b[i]
        i += 1
        val |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return val, i
        shift += 7


def _proto(b):
    fields, i = {}, 0
    while i < len(b):
        tag, i = _varint(b, i)
        num, wire = tag >> 3, tag & 7
        if wire == 2:
            ln, i = _varint(b, i)
            fields.setdefault(num, []).append(b[i:i + ln])
            i += ln
        else:
            val, i = _varint(b, i)
            fields.setdefault(num, []).append(val)
    return fields


def verify_crx(data, manifest, zip_bytes):
    """CRX3: Cr24 | version=3 | header | zip. Returns dict on success, None on failure."""
    try:
        if data[:4] != b"Cr24":
            return None
        ver, hlen = struct.unpack("<II", data[4:12])
        if ver != 3:
            return None
        header, payload_zip = data[12:12 + hlen], data[12 + hlen:]
        hf = _proto(header)
        proof = _proto(hf[2][0])
        spki, sig, shd = proof[1][0], proof[2][0], hf[10000][0]
        if payload_zip != zip_bytes:
            return None
        if spki != base64.b64decode(manifest["key"]):
            return None
        n, e = _spki_ints(spki)
        k = (n.bit_length() + 7) // 8
        em = pow(int.from_bytes(sig, "big"), e, n).to_bytes(k, "big")
        tail = bytes.fromhex("3031300d060960864801650304020105000420") + hashlib.sha256(
            b"CRX3 SignedData\x00" + struct.pack("<I", len(shd)) + shd + payload_zip).digest()
        pad = k - 3 - len(tail)
        if pad < 8 or em != b"\x00\x01" + b"\xff" * pad + b"\x00" + tail:
            return None
        crx_id = hashlib.sha256(spki).digest()[:16]
        if _proto(shd).get(1, [None])[0] != crx_id:
            return None
        return {"crx_id_hex": crx_id.hex()}
    except Exception:
        return None


def main():
    # ------------------------------------------------------------ files
    all_files = sorted(p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)
    rel = [str(p.relative_to(ROOT)).replace("\\", "/") for p in all_files]
    check(not any("__pycache__" in r or r.endswith(".pyc") for r in rel), "no __pycache__ / .pyc in repository")
    check(not any(r.endswith((".tmp", ".bak", ".orig")) or r.split("/")[-1] in (".DS_Store", "Thumbs.db") for r in rel),
          "no temp / OS junk files")

    for name in ("README.md", "README.en.md", "CHANGELOG.md", "LICENSE", "THIRD_PARTY_NOTICES.md",
                 "PALETTE.md", "palette.json", "build.py", "verify.py", ".gitignore", ".gitattributes"):
        check((ROOT / name).is_file(), "file exists: %s" % name)

    # ------------------------------------------------------------ json
    json_ok = True
    for p in all_files:
        if p.suffix.lower() == ".json":
            try:
                json.loads(p.read_text(encoding="utf-8-sig"))
            except Exception as exc:
                json_ok = False
                check(False, "invalid JSON: %s (%s)" % (p.relative_to(ROOT), exc))
    check(json_ok, "all JSON files parse")

    # ------------------------------------------------------------ sensitive data
    patterns = {
        "drive path": re.compile(r"\bD:\\"),
        "user folder": re.compile(r"\\Users\\|AppData"),
        "workspace": re.compile(r"workspace\\|record\\|backup\\|edge-keys"),
        "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    }
    leaks = []
    for p in all_files:
        if p.suffix.lower() in (".png", ".zip", ".vsix", ".crx"):
            continue
        if p == ROOT / "verify.py":
            continue  # the scanner's own pattern table
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        for label, rx in patterns.items():
            if rx.search(text):
                leaks.append("%s: %s" % (p.relative_to(ROOT), label))
    check(not leaks, "no local paths / personal data / repo links in text files%s" % ("" if not leaks else " -> " + "; ".join(leaks[:5])))

    # ------------------------------------------------------------ palette
    pal = json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))
    pal_sets = palette_sets(pal)
    check(len(pal.get("light", {})) == 34 and len(pal.get("dark", {})) == 34, "palette.json: 34 entries per mode")
    for mode in ("light", "dark"):
        vals = [v for v in pal[mode].values() if isinstance(v, str)]
        check(len(vals) == 32 and all(re.fullmatch(r"#[0-9A-Fa-f]{6}", v) for v in vals),
              "palette.json: %s has 32 colour tokens" % mode)
    for key in ("bg", "surface", "surfaceAlt", "text", "textMuted", "line", "lineControl", "accent", "link", "error"):
        check(key in pal["light"] and key in pal["dark"], "palette.json: token %s in both modes" % key)
    check(len((pal.get("light") or {}).get("ansi16", [])) == 16 and len((pal.get("dark") or {}).get("ansi16", [])) == 16,
          "palette.json: ansi16 has 16 colours per mode")
    check(len((pal.get("light") or {}).get("branches", [])) == 10 and len((pal.get("dark") or {}).get("branches", [])) == 10,
          "palette.json: branches has 10 colours per mode")
    mp = pal.get("mapping") or {}
    check(len(mp.get("light", {})) == 14 and len(mp.get("dark", {})) == 13, "palette.json: VS Code UI mapping 14 + 13 keys")
    ty = pal.get("typography") or {}
    check(all(k in ty for k in ("sans", "serif", "mono", "baseSizePx", "lineHeight", "strongWeight", "radiusPx",
                                "minContrastBody", "minContrastDecorative", "obsidianReading")),
          "palette.json: typography section complete")

    # ------------------------------------------------------------ vscode
    pkg = json.loads((ROOT / "vscode" / "package.json").read_text(encoding="utf-8-sig"))
    version = pkg["version"]
    check(pkg.get("name") == "celadon-theme" and pkg.get("publisher") == "artemisiaannua", "vscode/package.json identity")
    check(pkg.get("license") == "MIT", "vscode/package.json license MIT")
    check((ROOT / "vscode" / pkg.get("icon", "")).is_file(), "vscode/package.json icon file exists")
    defaults = pkg.get("contributes", {}).get("configurationDefaults", {})
    check(defaults == {"editor.lineHeight": 1.78}, "vscode configurationDefaults only sets editor.lineHeight (no fonts)")
    themes_decl = pkg.get("contributes", {}).get("themes", [])
    check(len(themes_decl) == 2 and all((ROOT / "vscode" / t["path"].lstrip("./")).is_file() for t in themes_decl),
          "vscode package.json declares 2 existing themes")

    base_dir = ROOT / "vscode" / "upstream" / "theme-defaults"
    sums = {}
    for line in (base_dir / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, n = line.split()
            sums[n] = h.upper()
    check(len(sums) == 6, "vendored VS Code base: 6 files pinned")
    check(all((base_dir / n).is_file() and sha256(base_dir / n) == h for n, h in sums.items()),
          "vendored VS Code base themes match SHA-256 pins")
    check((base_dir / "LICENSE.txt").is_file(), "vendored VS Code base carries its MIT license")

    for fname, mode, expect_keys, expect_type in (
        ("celadon-light.json", "light", 440, "light"),
        ("celadon-dark.json", "dark", 435, "dark"),
    ):
        d = json.loads((ROOT / "vscode" / "themes" / fname).read_text(encoding="utf-8"))
        cols = d.get("colors", {})
        check(len(cols) == expect_keys, "vscode themes/%s: %d colour keys" % (fname, expect_keys))
        check(d.get("type") == expect_type and d.get("semanticHighlighting") is True, "vscode themes/%s: type/semanticHighlighting" % fname)
        bad = []
        for k, v in cols.items():
            if not (isinstance(v, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?", v)):
                bad.append(k)
                continue
            if v.upper() == "#00000000":
                continue
            base = "#" + v[1:7].upper()
            if base not in pal_sets[mode]:
                bad.append("%s=%s" % (k, v))
        check(not bad, "vscode themes/%s: every colour comes from palette.json%s" % (fname, "" if not bad else " -> %s" % bad[:3]))
        check(len(d.get("tokenColors", [])) == 26, "vscode themes/%s: 26 tokenColors rules" % fname)
        check(len(d.get("semanticTokenColors", {})) == 24, "vscode themes/%s: 24 semantic tokens" % fname)

    vsix_dir = ROOT / "vscode" / "dist"
    vsix_files = sorted(p.name for p in vsix_dir.glob("*.vsix"))
    check(vsix_files == ["Celadon-%s.vsix" % version], "vscode/dist holds only Celadon-%s.vsix" % version)
    vsix = vsix_dir / ("Celadon-%s.vsix" % version)
    if vsix.is_file():
        with zipfile.ZipFile(vsix) as z:
            names = z.namelist()
            expect = ["extension.vsixmanifest", "[Content_Types].xml", "extension/package.json", "extension/settings.json",
                      "extension/themes/celadon-dark.json", "extension/themes/celadon-light.json",
                      "extension/README.md", "extension/LICENSE", "extension/icon.png"]
            check(names == expect, "vsix entries match expected layout")
            check(z.testzip() is None, "vsix zip integrity")
            inner = json.loads(z.read("extension/package.json").decode("utf-8"))
            check(inner.get("version") == version, "vsix inner package version == %s" % version)
            check(z.read("extension/themes/celadon-light.json") == (ROOT / "vscode" / "themes" / "celadon-light.json").read_bytes()
                  and z.read("extension/themes/celadon-dark.json") == (ROOT / "vscode" / "themes" / "celadon-dark.json").read_bytes(),
                  "vsix themes equal vscode/themes on disk")
            same_payload = all(z.read("extension/" + n) == (ROOT / "vscode" / n).read_bytes() for n in ("package.json", "settings.json", "README.md", "LICENSE", "icon.png"))
            check(same_payload, "vsix payload files equal vscode/ on disk (package/settings/README/LICENSE/icon)")
            vm = z.read("extension.vsixmanifest").decode("utf-8")
            check(('Version="%s"' % version) in vm and "Publisher=\"artemisiaannua\"" in vm, "vsix manifest identity")

    # ------------------------------------------------------------ obsidian
    ob = ROOT / "obsidian"
    om = json.loads((ob / "manifest.json").read_text(encoding="utf-8-sig"))
    check(om.get("name") == "Celadon", "obsidian manifest name == Celadon")
    check(om.get("version") == version, "obsidian manifest version == %s" % version)
    check(bool(om.get("minAppVersion")) and om.get("author") == "artemisiaannua", "obsidian manifest minAppVersion/author")
    upstream = (ob / "upstream" / "minimal-9.1.4.theme.css").read_bytes()
    overlay = (ob / "celadon.css").read_bytes()
    theme = (ob / "theme.css").read_bytes()
    check(sha256(ob / "upstream" / "minimal-9.1.4.theme.css") == MINIMAL_SHA256, "obsidian upstream Minimal 9.1.4 SHA-256 pinned")
    check(theme == upstream + b"\n\n" + overlay.replace(b"\r\n", b"\n"), "obsidian theme.css == upstream + celadon overlay")
    bare = re.sub(r"/\*.*?\*/", "", overlay.decode("utf-8-sig"), flags=re.S)
    check(not re.search(r"\bfont-family\s*:", bare) and "@font-face" not in bare, "obsidian overlay declares no font families / @font-face")
    check(all(x not in bare for x in ("--font-text-theme", "--font-editor-theme", "--font-interface-theme", "--font-monospace-theme")),
          "obsidian overlay declares no theme font stacks")
    check("--font-editor: var(--font-text);" in bare, "obsidian --font-editor pass-through present")
    check(bare.count("{") == bare.count("}") and bare.count("{") > 0, "obsidian overlay braces balanced")
    check(not re.search(r"https?://", overlay.decode("utf-8-sig")), "obsidian overlay has no remote URLs")
    check((ob / "NOTICE.md").is_file(), "obsidian NOTICE.md present (MIT attribution)")
    check((ob / "README.md").is_file(), "obsidian/README.md present (explains Minimal 9.1.4 recolour)")

    # ------------------------------------------------------------ edge
    edge = ROOT / "edge"
    for name, mode in (("light", "light"), ("night", "dark")):
        m = json.loads((edge / name / "manifest.json").read_text(encoding="utf-8"))
        check(m.get("manifest_version") == 3 and m.get("version") == version, "edge/%s manifest version == %s" % (name, version))
        check("update_url" not in m and "images" not in m.get("theme", {}), "edge/%s: no update_url / theme.images" % name)
        key = m.get("key", "")
        try:
            spki_ok = len(base64.b64decode(key)) > 200
        except Exception:
            spki_ok = False
        check(isinstance(key, str) and spki_ok, "edge/%s: public key present (stable extension ID)" % name)
        cols = m.get("theme", {}).get("colors", {})
        check(sorted(x.name for x in (edge / name).iterdir()) == ["manifest.json"], "edge/%s: folder holds only manifest.json (no cache files)" % name)
        check(len(cols) == 22, "edge/%s: 22 colours" % name)
        bad = []
        for k, v in cols.items():
            if isinstance(v, list) and len(v) == 3:
                hx = "#%02X%02X%02X" % tuple(v)
                if hx not in pal_sets[mode]:
                    bad.append(k)
            else:
                bad.append(k)
        check(not bad, "edge/%s: every colour comes from palette.json%s" % (name, "" if not bad else " -> %s" % bad[:3]))
        ext_id = ext_id_from_key(key)
        check(ext_id in (edge / "README.md").read_text(encoding="utf-8") and ext_id in (edge / "release" / "README.md").read_text(encoding="utf-8"),
              "edge/%s: extension ID %s documented" % (name, ext_id))

    dist_names = sorted(["Celadon-Day-%s.crx" % version, "Celadon-Day-%s.zip" % version,
                         "Celadon-Night-%s.crx" % version, "Celadon-Night-%s.zip" % version])
    check(sorted(x.name for x in (edge / "dist").glob("*")) == dist_names, "edge/dist holds exactly the 4 CRX/ZIP packages")

    for name, zipname, crxname in (
        ("light", "Celadon-Day-%s.zip" % version, "Celadon-Day-%s.crx" % version),
        ("night", "Celadon-Night-%s.zip" % version, "Celadon-Night-%s.crx" % version),
    ):
        manifest = json.loads((edge / name / "manifest.json").read_text(encoding="utf-8"))
        zp = edge / "dist" / zipname
        cp = edge / "dist" / crxname
        if not zp.is_file() or not cp.is_file():
            check(False, "edge dist missing: %s / %s" % (zipname, crxname))
            continue
        with zipfile.ZipFile(zp) as z:
            check(z.namelist() == ["manifest.json"] and z.testzip() is None, "edge %s: single valid manifest.json entry" % zipname)
            raw = z.read("manifest.json")
        check(raw == (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
              "edge %s: zip manifest equals edge/%s/manifest.json" % (zipname, name))
        crx_info = verify_crx(cp.read_bytes(), manifest, zp.read_bytes())
        check(crx_info is not None, "edge %s: CRX3 signature valid, key matches manifest, payload == ZIP" % crxname)
        if crx_info:
            check(crx_info["crx_id_hex"] == hashlib.sha256(base64.b64decode(manifest["key"])).hexdigest()[:32],
                  "edge %s: CRX id matches manifest key" % crxname)

    rel_dir = edge / "release"
    rel_files = sorted(x.name for x in rel_dir.glob("*") if x.is_file())
    check(rel_files == sorted(["README.md", "SETTINGS.md", "SHA256SUMS.txt"] + dist_names),
          "edge/release holds exactly README.md, SETTINGS.md, SHA256SUMS.txt and the 4 packages")
    check((rel_dir / "SETTINGS.md").is_file() and (rel_dir / "SETTINGS.md").read_bytes() == (edge / "SETTINGS.md").read_bytes(),
          "edge/release/SETTINGS.md equals edge/SETTINGS.md")
    ok_copy = True
    for n in dist_names:
        if not (rel_dir / n).is_file() or (rel_dir / n).read_bytes() != (edge / "dist" / n).read_bytes():
            ok_copy = False
    check(ok_copy, "edge/release packages equal edge/dist packages byte for byte")
    sums = {}
    for line in (rel_dir / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, n = line.split()
            sums[n] = h.lower()
    check(sorted(sums) == dist_names and all(sums[n] == hashlib.sha256((rel_dir / n).read_bytes()).hexdigest() for n in dist_names),
          "edge/release/SHA256SUMS.txt matches the 4 packages")
    check(b"PRIVATE KEY" not in b"".join(x.read_bytes() for x in rel_dir.glob("*") if x.suffix in (".md", ".txt")),
          "edge/release text files contain no private keys")

    check(png_size(edge / "assets" / "logo-300.png") == (300, 300), "edge/assets/logo-300.png is 300x300")
    check(png_size(ROOT / "assets" / "screenshot-day-1280x800.png") == (1280, 800), "assets/screenshot-day-1280x800.png is 1280x800")
    check(png_size(ROOT / "assets" / "screenshot-night-1280x800.png") == (1280, 800), "assets/screenshot-night-1280x800.png is 1280x800")
    check(png_size(ROOT / "vscode" / "icon.png") == (128, 128), "vscode/icon.png is 128x128")
    check((edge / "README.md").is_file() and (edge / "build.py").is_file(), "edge README.md and build.py present")
    for cmd in (edge / "open-install.cmd", edge / "switch-theme.cmd"):
        b = cmd.read_bytes()
        check(all(c < 128 for c in b) and b"\r\n" in b and b.count(b"\n") == b.count(b"\r\n") and b[:3] != b"\xef\xbb\xbf",
              "%s: ASCII + CRLF without BOM" % cmd.name)

    # ------------------------------------------------------------ sumatrapdf (fourth platform example)
    sp = ROOT / "sumatrapdf"
    sp_expected = ["README.md", "SETTINGS.md", "switch-celadon-theme.ps1", "native-shortcuts.txt",
                   "celadon-day.cmd", "celadon-night.cmd", "celadon-default.cmd",
                   "celadon-pagecolors-on.cmd", "celadon-pagecolors-off.cmd",
                   "themes/sumatrapdf-celadon-themes.txt"]
    sp_files = sorted(str(x.relative_to(sp)).replace("\\", "/") for x in sp.rglob("*") if x.is_file())
    check(sp_files == sorted(sp_expected), "sumatrapdf/ holds exactly the expected files")
    theme_txt = (sp / "themes" / "sumatrapdf-celadon-themes.txt").read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    blocks = re.findall(r"(?ms)^\t\[\n\t\tName = ([^\n]+)\n(.*?)^\t\]", theme_txt)
    check([b[0].strip() for b in blocks] == ["Celadon Day", "Celadon Night"], "sumatrapdf themes define Celadon Day and Celadon Night")
    req_fields = ["TextColor", "BackgroundColor", "ControlBackgroundColor", "TabBarBackgroundColor", "ActiveTabBackgroundColor",
                  "ActiveTabTextColor", "InactiveTabBackgroundColor", "LinkColor", "DisabledTextColor", "DarkerTextColor",
                  "HotBackgroundColor", "EdgeColor", "HotEdgeColor", "DisabledEdgeColor", "NotificationBackgroundColor",
                  "NotificationHighlightColor", "NotificationHighlightTextColor", "ColorizeControls"]
    okf = len(blocks) == 2
    badcol = []
    pal_union = pal_sets["light"] | pal_sets["dark"]
    for name, body in blocks:
        for fld in req_fields:
            if not re.search(r"(?m)^\s*%s\s*=" % fld, body):
                okf = False
        for hx in re.findall(r"#[0-9A-Fa-f]{6}", body):
            if hx.upper() not in pal_union:
                badcol.append(hx)
    check(okf, "sumatrapdf themes carry all 18 fields per theme (3.7 schema, ErrorBackgroundColor omitted)")
    check(not badcol, "sumatrapdf theme colours all come from palette.json%s" % ("" if not badcol else " -> %s" % badcol[:4]))
    ps1 = (sp / "switch-celadon-theme.ps1").read_bytes()
    check(ps1[:3] == b"\xef\xbb\xbf", "sumatrapdf switch script is UTF-8 with BOM")
    ps1t = ps1.decode("utf-8-sig")
    check(all(x in ps1t for x in ("ValidateSet('Day', 'Night', 'Default', 'Keep')", "-PageColors", "DocumentColorsFollowTheme = off", "InvertColors = false")),
          "sumatrapdf switch script exposes Day/Night/Default/Keep + PageColors on/off")
    for cmd in ("celadon-day.cmd", "celadon-night.cmd", "celadon-default.cmd", "celadon-pagecolors-on.cmd", "celadon-pagecolors-off.cmd"):
        b = (sp / cmd).read_bytes()
        check(all(c < 128 for c in b) and b"\r\n" in b and b.count(b"\n") == b.count(b"\r\n") and b[:3] != b"\xef\xbb\xbf",
              "sumatrapdf/%s: ASCII + CRLF without BOM" % cmd)
    ns = (sp / "native-shortcuts.txt").read_text(encoding="utf-8-sig")
    check(all(x in ns for x in ("LastLightTheme = Celadon Day", "LastDarkTheme = Celadon Night", "CmdToggleLightDarkTheme", "CmdSetDocumentColorsFollowTheme toggle")),
          "sumatrapdf/native-shortcuts.txt carries LastLight/LastDark + both toggle commands")
    check("SumatraPDF 3.7" in (sp / "README.md").read_text(encoding="utf-8"), "sumatrapdf/README.md present and describes the themes")

    # ------------------------------------------------------------ version strings in build scripts / docs
    ob_build = (ob / "build.py").read_text(encoding="utf-8")
    check(('PKG_VERSION = "%s"' % version) in ob_build, "obsidian/build.py PKG_VERSION == %s" % version)
    edge_build = (edge / "build.py").read_text(encoding="utf-8")
    check(('VERSION = "%s"' % version) in edge_build, "edge/build.py VERSION == %s" % version)
    readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").is_file() else ""
    check(version in readme, "README.md mentions version %s" % version)
    readme_en = (ROOT / "README.en.md").read_text(encoding="utf-8") if (ROOT / "README.en.md").is_file() else ""
    check(version in readme_en, "README.en.md mentions version %s" % version)
    check("Minimal 9.1.4" in readme and "Minimal 9.1.4" in readme_en, "READMEs state the Obsidian theme is a Minimal 9.1.4 recolour")
    check((ROOT / "obsidian" / "README.md").is_file() and "Minimal 9.1.4" in (ROOT / "obsidian" / "README.md").read_text(encoding="utf-8"), "obsidian/README.md states Minimal 9.1.4 recolour")
    check(all((ROOT / d / "SETTINGS.md").is_file() for d in ("vscode", "obsidian", "edge", "sumatrapdf")),
          "each of the four examples ships SETTINGS.md (recommended settings)")
    check("致谢" in readme and "acknowledgements" in readme_en.lower(), "READMEs credit the upstream bases (acknowledgements)")
    check("github.com/artemisiaannua/celadon-theme" in ((pkg.get("repository") or {}).get("url", ""))
          and "github.com/artemisiaannua/celadon-theme" in readme and "github.com/artemisiaannua/celadon-theme" in readme_en,
          "repository links present (vscode/package.json repository + READMEs)")
    preview = ROOT / "assets" / "palette-preview.png"
    check(preview.is_file() and png_size(preview) == (1600, 1000), "assets/palette-preview.png is 1600x1000")
    check("assets/palette-preview.png" in readme and "assets/palette-preview.png" in readme_en, "READMEs embed assets/palette-preview.png")
    check(("Celadon-%s.vsix" % version) in (ROOT / "vscode" / "README.md").read_text(encoding="utf-8"), "vscode/README.md names the current VSIX")
    check(("Celadon-Day-%s.zip" % version) in (edge / "README.md").read_text(encoding="utf-8"), "edge/README.md names the current packages")

    # ------------------------------------------------------------ report
    failed = [m for ok, m in RESULTS if not ok]
    for ok, msg in RESULTS:
        print(("PASS  " if ok else "FAIL  ") + msg)
    print("-" * 60)
    print("version: %s | files: %d | checks: %d | failures: %d" % (version, len(rel), len(RESULTS), len(failed)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
