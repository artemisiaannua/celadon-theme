#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Celadon Edge theme packages: ZIP + CRX3 + release folder.

Usage:
    python build.py [--key-dir DIR]

Reads light/manifest.json and night/manifest.json, validates them against
../palette.json and writes deterministic packages (fixed timestamps):

    dist/Celadon-Day-<version>.zip      dist/Celadon-Night-<version>.zip
    dist/Celadon-Day-<version>.crx      dist/Celadon-Night-<version>.crx   (signed)
    release/                            self-contained install folder:
        README.md, SETTINGS.md, the four packages, SHA256SUMS.txt

ZIP: single manifest.json with the public "key" (pins the extension ID).
CRX: CRX3 wrapping the same ZIP bytes, signed with the matching RSA private
     key. Private keys are NEVER part of this repository: pass the folder
     holding light.pem / night.pem via --key-dir or CELADON_EDGE_KEYS.
     Without keys the ZIPs and release folder are still rebuilt, and any
     existing signed CRX in dist/ is kept after signature verification.
"""
import argparse
import base64
import hashlib
import io
import json
import os
import shutil
import struct
import sys
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
VERSION = "1.0.0"
ZIP_TIMESTAMP = (2027, 1, 1, 12, 0, 0)
EXPECTED_COLORS = 22

THEMES = {
    "light": {"zip": "Celadon-Day-1.0.0.zip", "crx": "Celadon-Day-1.0.0.crx", "key": "light", "palette": "light"},
    "night": {"zip": "Celadon-Night-1.0.0.zip", "crx": "Celadon-Night-1.0.0.crx", "key": "night", "palette": "dark"},
}

# ---------------------------------------------------------------- palette / zip


def palette_sets():
    pal = json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))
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


def rgb_hex(v):
    if isinstance(v, list) and len(v) == 3 and all(isinstance(x, int) and 0 <= x <= 255 for x in v):
        return "#%02X%02X%02X" % tuple(v)
    raise SystemExit("bad colour value in manifest: %r" % (v,))


def manifest_bytes(manifest):
    return (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def zip_bytes(manifest):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        zi = zipfile.ZipInfo("manifest.json", date_time=ZIP_TIMESTAMP)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.create_system = 0
        zi.external_attr = 0o600 << 16
        zf.writestr(zi, manifest_bytes(manifest))
    return buf.getvalue()


def verify_zip(path_or_bytes, expected):
    src = io.BytesIO(path_or_bytes) if isinstance(path_or_bytes, (bytes, bytearray)) else path_or_bytes
    with zipfile.ZipFile(src) as zf:
        names = zf.namelist()
        assert names == ["manifest.json"], names
        assert zf.testzip() is None, "corrupt zip: %s" % path_or_bytes
        raw = zf.read("manifest.json")
    assert raw == manifest_bytes(expected), "zip manifest differs from source"
    m = json.loads(raw.decode("utf-8"))
    assert m["version"] == VERSION, m["version"]
    assert len(m["theme"]["colors"]) == EXPECTED_COLORS
    return len(raw)


# ---------------------------------------------------------------- CRX3 (pure Python)


def der_len(b, i):
    first = b[i]
    if first < 0x80:
        return first, i + 1
    n = first & 0x7F
    return int.from_bytes(b[i + 1:i + 1 + n], "big"), i + 1 + n


def tlv(b, i):
    tag = b[i]
    length, j = der_len(b, i + 1)
    return tag, b[j:j + length], j + length


def parse_ints(der):
    tag, body, _ = tlv(der, 0)
    assert tag == 0x30
    out, i = [], 0
    while i < len(body):
        t, val, i = tlv(body, i)
        assert t == 0x02
        out.append(int.from_bytes(val, "big"))
    return out


def load_private_key(pem_path):
    """Load an RSA private key in PKCS#1 (BEGIN RSA PRIVATE KEY) or PKCS#8 PEM."""
    text = Path(pem_path).read_text(encoding="utf-8")
    b64 = "".join(l.strip() for l in text.splitlines() if "-----" not in l)
    der = base64.b64decode(b64)
    if "BEGIN RSA PRIVATE KEY" in text:
        vals = parse_ints(der)
    else:  # PKCS#8: SEQUENCE { version, AlgorithmIdentifier, OCTET STRING(PKCS#1) }
        _, body, _ = tlv(der, 0)
        i = 0
        _, _, i = tlv(body, i)
        _, _, i = tlv(body, i)
        t, octets, i = tlv(body, i)
        assert t == 0x04
        vals = parse_ints(octets)
    return {"n": vals[1], "e": vals[2], "d": vals[3]}


def parse_spki(spki):
    _, body, _ = tlv(spki, 0)
    i = 0
    _, _, i = tlv(body, i)
    t, bitstr, i = tlv(body, i)
    assert t == 0x03 and bitstr[0] == 0
    return parse_ints(bitstr[1:])


def sign(key, message):
    n, d = key["n"], key["d"]
    k = (n.bit_length() + 7) // 8
    t = bytes.fromhex("3031300d060960864801650304020105000420") + hashlib.sha256(message).digest()
    em = b"\x00\x01" + b"\xff" * (k - 3 - len(t)) + b"\x00" + t
    return pow(int.from_bytes(em, "big"), d, n).to_bytes(k, "big")


def vint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | 0x80 if n else b)
        if not n:
            return bytes(out)


def fbytes(num, data):
    return vint((num << 3) | 2) + vint(len(data)) + data


def build_crx(zip_b, key_b64, key):
    spki = base64.b64decode(key_b64)
    n, e = parse_spki(spki)
    assert (n, e) == (key["n"], key["e"]), "manifest key != private key"
    crx_id = hashlib.sha256(spki).digest()[:16]
    shd = fbytes(1, crx_id)
    payload = b"CRX3 SignedData\x00" + struct.pack("<I", len(shd)) + shd + zip_b
    sig = sign(key, payload)
    header = fbytes(2, fbytes(1, spki) + fbytes(2, sig)) + fbytes(10000, shd)
    return b"Cr24" + struct.pack("<II", 3, len(header)) + header + zip_b, crx_id


def read_varint(b, i):
    shift, val = 0, 0
    while True:
        byte = b[i]
        i += 1
        val |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return val, i
        shift += 7


def parse_proto(b):
    fields, i = {}, 0
    while i < len(b):
        tag, i = read_varint(b, i)
        num, wire = tag >> 3, tag & 7
        if wire == 2:
            ln, i = read_varint(b, i)
            fields.setdefault(num, []).append(b[i:i + ln])
            i += ln
        else:
            val, i = read_varint(b, i)
            fields.setdefault(num, []).append(val)
    return fields


def extension_id(hex_id):
    return "".join(chr(ord("a") + int(c, 16)) for c in hex_id)


def verify_crx(crx_path, expected_zip, manifest):
    d = Path(crx_path).read_bytes()
    assert d[:4] == b"Cr24", "not a CRX"
    ver, hlen = struct.unpack("<II", d[4:12])
    assert ver == 3, "CRX version %r" % ver
    header, zip_b = d[12:12 + hlen], d[12 + hlen:]
    hf = parse_proto(header)
    proof = parse_proto(hf[2][0])
    spki, sig, shd = proof[1][0], proof[2][0], hf[10000][0]
    payload = b"CRX3 SignedData\x00" + struct.pack("<I", len(shd)) + shd + zip_b
    n, e = parse_spki(spki)
    k = (n.bit_length() + 7) // 8
    em = pow(int.from_bytes(sig, "big"), e, n).to_bytes(k, "big")
    tail = bytes.fromhex("3031300d060960864801650304020105000420") + hashlib.sha256(payload).digest()
    pad = k - 3 - len(tail)
    assert pad >= 8, "signature block too short"
    assert em == b"\x00\x01" + b"\xff" * pad + b"\x00" + tail, "CRX signature invalid"
    crx_id = hashlib.sha256(spki).digest()[:16]
    assert parse_proto(shd).get(1, [None])[0] == crx_id, "signed_header_data crx_id mismatch"
    assert base64.b64decode(manifest["key"]) == spki, "manifest key != CRX public key"
    assert zip_b == expected_zip, "CRX payload differs from the ZIP"
    return {"crx_id_hex": crx_id.hex(), "crx_id": extension_id(crx_id.hex()), "signature_ok": True,
            "crx_bytes": len(d)}


# ---------------------------------------------------------------- release folder


def sync_release(dist, artifacts):
    rel = HERE / "release"
    rel.mkdir(exist_ok=True)
    for p in rel.iterdir():
        if p.is_file() and p.name.startswith("Celadon-"):
            p.unlink()
    for p in artifacts:
        shutil.copyfile(p, rel / p.name)
    shutil.copyfile(HERE / "SETTINGS.md", rel / "SETTINGS.md")
    if not (rel / "README.md").is_file():
        raise SystemExit("release/README.md is missing (authored install guide)")
    lines = []
    for p in sorted(artifacts, key=lambda x: x.name):
        lines.append("%s  %s" % (hashlib.sha256(p.read_bytes()).hexdigest(), p.name))
    (rel / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return rel


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--key-dir", type=Path, default=None,
                    help="folder with light.pem / night.pem (default: $CELADON_EDGE_KEYS)")
    args = ap.parse_args()
    key_dir = args.key_dir or (Path(os.environ["CELADON_EDGE_KEYS"]) if os.environ.get("CELADON_EDGE_KEYS") else None)

    pal = palette_sets()
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    report = []
    artifacts = []
    for name, cfg in THEMES.items():
        src = HERE / name / "manifest.json"
        manifest = json.loads(src.read_text(encoding="utf-8"))
        assert manifest.get("manifest_version") == 3
        assert manifest["version"] == VERSION, manifest["version"]
        assert "update_url" not in manifest, "manifest must not contain update_url"
        assert "images" not in manifest["theme"], "manifest must not contain theme.images"
        assert "key" in manifest, "manifest must keep the public key for a stable ID"
        colors = manifest["theme"]["colors"]
        assert len(colors) == EXPECTED_COLORS, len(colors)
        bad = [(k, v) for k, v in colors.items() if rgb_hex(v) not in pal[cfg["palette"]]]
        assert not bad, "colours outside palette: %r" % bad[:5]

        zb = zip_bytes(manifest)
        out_zip = dist / cfg["zip"]
        out_zip.write_bytes(zb)
        verify_zip(out_zip, manifest)
        artifacts.append(out_zip)

        spki = base64.b64decode(manifest["key"])
        hex_id = hashlib.sha256(spki).hexdigest()[:32]
        out_crx = dist / cfg["crx"]
        crx_info = None
        pem = (key_dir / (cfg["key"] + ".pem")) if key_dir else None
        if pem and pem.is_file():
            key = load_private_key(pem)
            crx_b, crx_id = build_crx(zb, manifest["key"], key)
            assert crx_id.hex() == hex_id
            out_crx.write_bytes(crx_b)
            crx_info = verify_crx(out_crx, zb, manifest)
        elif out_crx.is_file():
            crx_info = verify_crx(out_crx, zb, manifest)
            assert crx_info["crx_id_hex"] == hex_id
        if out_crx.is_file():
            artifacts.append(out_crx)
        report.append({
            "theme": name, "zip": cfg["zip"], "zip_bytes": len(zb),
            "zip_sha256": hashlib.sha256(zb).hexdigest().upper(),
            "crx": cfg["crx"] if crx_info else None,
            "crx_bytes": crx_info["crx_bytes"] if crx_info else None,
            "crx_sha256": hashlib.sha256(out_crx.read_bytes()).hexdigest().upper() if crx_info else None,
            "crx_id": extension_id(hex_id), "crx_id_hex": hex_id,
            "crx_rebuilt": bool(pem and pem.is_file()),
            "colors": len(colors), "version": VERSION,
        })

    rel = sync_release(dist, artifacts)
    print(json.dumps({"themes": report, "release": str(rel)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
