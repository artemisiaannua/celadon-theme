#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Celadon VS Code theme VSIX (plain zip, no vsce / npm needed).

Usage:
    python build_vsix.py [--src <vscode dir>] [--out <output .vsix>]

Defaults: src = this script's directory, out = <src>/dist/Celadon-<version>.vsix.
The version is read from <src>/package.json.

The archive is deterministic: fixed entry order, fixed timestamps and fixed
permissions, so the same inputs always produce byte-identical output.
"""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ZIP_TIMESTAMP = (2027, 1, 1, 12, 0, 0)

CONTENT_TYPES = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json" />
  <Default Extension=".vsixmanifest" ContentType="text/xml" />
  <Default Extension=".md" ContentType="text/markdown" />
  <Default Extension=".png" ContentType="image/png" />
</Types>
"""

MANIFEST_TEMPLATE = """<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}" />
    <DisplayName>{display}</DisplayName>
    <Description xml:space="preserve">{description}</Description>
    <Tags>theme,color-theme</Tags>
    <Categories>Themes</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{engine}" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui" />
    </Properties>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" />
  </Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/icon.png" Addressable="true" />
  </Assets>
</PackageManifest>
"""


def _add(z: zipfile.ZipFile, name: str, data: bytes) -> None:
    zi = zipfile.ZipInfo(name, date_time=ZIP_TIMESTAMP)
    zi.compress_type = zipfile.ZIP_DEFLATED
    zi.create_system = 0
    zi.external_attr = 0o600 << 16
    z.writestr(zi, data)


def build(src: Path, out: Path):
    pkg_path = src / "package.json"
    pkg = json.loads(pkg_path.read_text(encoding="utf-8-sig"))
    version = pkg["version"]
    themes = sorted((src / "themes").glob("*.json"))
    if not themes:
        raise SystemExit("no theme json under %s" % (src / "themes"))
    if pkg.get("icon") and not (src / pkg["icon"]).is_file():
        raise SystemExit("package.json icon missing on disk: %s" % pkg["icon"])
    extra = [n for n in ("README.md", "LICENSE", "icon.png") if (src / n).is_file()]
    for required in ("README.md", "LICENSE", "icon.png"):
        if required not in extra:
            raise SystemExit("missing required file in %s: %s" % (src, required))

    xml = MANIFEST_TEMPLATE.format(
        name=escape(pkg["name"]), version=escape(version), publisher=escape(pkg["publisher"]),
        display=escape(pkg["displayName"]), description=escape(pkg["description"]),
        engine=escape(pkg["engines"]["vscode"]),
    ).encode("utf-8")

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        _add(z, "extension.vsixmanifest", xml)
        _add(z, "[Content_Types].xml", CONTENT_TYPES.encode("utf-8"))
        _add(z, "extension/package.json", pkg_path.read_bytes())
        if (src / "settings.json").is_file():
            _add(z, "extension/settings.json", (src / "settings.json").read_bytes())
        for t in themes:
            _add(z, "extension/themes/" + t.name, t.read_bytes())
        for n in extra:
            _add(z, "extension/" + n, (src / n).read_bytes())

    # Read-back validation.
    with zipfile.ZipFile(out) as z:
        names = z.namelist()
        bad = z.testzip()
        if bad:
            raise SystemExit("corrupt zip member: %s" % bad)
        ip = json.loads(z.read("extension/package.json").decode("utf-8"))
        if ip["version"] != version:
            raise SystemExit("inner package version mismatch")
        for t in themes:
            if z.read("extension/themes/" + t.name) != t.read_bytes():
                raise SystemExit("theme bytes differ: %s" % t.name)
        for n in extra:
            if z.read("extension/" + n) != (src / n).read_bytes():
                raise SystemExit("extra file bytes differ: %s" % n)
        if "extension.vsixmanifest" not in names or "[Content_Types].xml" not in names:
            raise SystemExit("missing VSIX metadata")
        vm = z.read("extension.vsixmanifest").decode("utf-8")
        if ('Version="%s"' % version) not in vm:
            raise SystemExit("vsixmanifest version missing")
        if ("extension/" + pkg["icon"]) not in names:
            raise SystemExit("icon missing inside vsix")
    return {
        "file": str(out), "bytes": out.stat().st_size, "version": version,
        "sha256": hashlib.sha256(out.read_bytes()).hexdigest().upper(),
        "entries": names,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--src", type=Path, default=HERE)
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args()
    version = json.loads((a.src / "package.json").read_text(encoding="utf-8-sig"))["version"]
    out = a.out or (a.src / "dist" / ("Celadon-%s.vsix" % version))
    print(json.dumps(build(a.src, out), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
