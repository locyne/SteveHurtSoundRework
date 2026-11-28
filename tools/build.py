#!/usr/bin/env python3
"""Validate and package Steve Hurt Sound Rework.

The pack is intentionally a single universal archive:
  * pack_format 15 is the legacy marker. 1.7.10/1.8.9 do not check it;
  * 1.9-1.19.4 may show a one-time "newer pack" notice; 1.20-1.20.1 match it exactly.
  * supported_formats 15..999 covers 1.20.2-1.21.8.
  * min_format/max_format 15..999 covers 1.21.9+ (including 26.x).
  * 1.21.9+/26.x reject a multi-version pack whose pack_format is below 15.
Old versions that do not understand the newer fields simply ignore them.

Usage:
    python tools/build.py
    python tools/build.py --check
    python tools/build.py --output dist/custom.zip
"""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "pack"
DIST = ROOT / "dist"
SOUNDS_ROOT = PACK / "assets" / "minecraft" / "sounds"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
ZIP_NAME = f"SteveHurtSoundRework-v{VERSION}.zip"
FIXED_DATE = (2020, 1, 1, 0, 0, 0)
REQUIRED_FILES = ("pack.mcmeta", "pack.png", "assets/minecraft/sounds.json")


class ValidationError(Exception):
    pass


def fail(message: str) -> None:
    raise ValidationError(message)


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        fail(f"missing file: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        fail("pack.png is not a valid PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def ogg_ok(path: Path) -> None:
    data = path.read_bytes()
    if not data.startswith(b"OggS"):
        fail(f"not an Ogg file: {path.relative_to(ROOT)}")
    if b"vorbis" not in data[:4096]:
        fail(f"Ogg file is not Vorbis: {path.relative_to(ROOT)}")


def sound_name_path(name: str) -> Path:
    if not isinstance(name, str) or not name:
        fail("sound entry has an empty name")
    if ":" in name:
        namespace, name = name.split(":", 1)
        if namespace != "minecraft":
            fail(f"only the minecraft namespace is supported: {name}")
    candidate = SOUNDS_ROOT / (name + ".ogg")
    try:
        candidate.relative_to(SOUNDS_ROOT)
    except ValueError:
        fail(f"sound path escapes the sounds directory: {name}")
    return candidate


def validate() -> dict:
    for rel in REQUIRED_FILES:
        if not (PACK / rel).is_file():
            fail(f"missing required pack file: pack/{rel}")

    meta = load_json(PACK / "pack.mcmeta")
    pack = meta.get("pack")
    if not isinstance(pack, dict):
        fail("pack.mcmeta must contain a pack object")
    if pack.get("pack_format") != 15:
        fail("pack.pack_format must be 15: 1.21.9+ rejects multi-version packs below 15")
    if pack.get("supported_formats") != [15, 999]:
        fail("pack.supported_formats must be [15, 999]")
    if pack.get("min_format") != 15 or pack.get("max_format") != 999:
        fail("pack.min_format/max_format must be 15/999 for 1.21.9+")
    description = pack.get("description")
    if not isinstance(description, str) or not description.strip():
        fail("pack.description must be a non-empty string")

    sounds = load_json(PACK / "assets" / "minecraft" / "sounds.json")
    if not isinstance(sounds, dict) or not sounds:
        fail("sounds.json must be a non-empty object")

    referenced: set[Path] = set()
    for event, definition in sounds.items():
        if not isinstance(definition, dict):
            fail(f"sound event {event} must be an object")
        entries = definition.get("sounds")
        if not isinstance(entries, list) or not entries:
            fail(f"sound event {event} must have a non-empty sounds list")
        for entry in entries:
            if isinstance(entry, str):
                name = entry
            elif isinstance(entry, dict):
                name = entry.get("name")
            else:
                fail(f"sound event {event} has an invalid entry")
            path = sound_name_path(name)
            if not path.is_file():
                fail(f"sound event {event} references missing file: {path.relative_to(ROOT)}")
            referenced.add(path.resolve())

    # Catch the old mistake: replacing damage/hit*.ogg changes every mob, not just the player.
    for legacy in (PACK / "assets" / "minecraft" / "sounds" / "damage").glob("hit*.ogg"):
        fail(f"do not ship vanilla damage sounds: {legacy.relative_to(ROOT)}")

    all_ogg = {p.resolve() for p in SOUNDS_ROOT.rglob("*.ogg")}
    unused = sorted(p.relative_to(ROOT).as_posix() for p in all_ogg - referenced)
    if unused:
        fail("unused sound files: " + ", ".join(unused))

    for path in sorted(all_ogg):
        ogg_ok(path)

    width, height = png_size(PACK / "pack.png")
    if width != height:
        fail(f"pack.png must be square, got {width}x{height}")

    matrix = load_json(ROOT / "tools" / "version_matrix.json")
    if matrix.get("pack_format") != pack.get("pack_format"):
        fail("version_matrix.pack_format does not match pack.mcmeta")
    if matrix.get("supported_formats") != pack.get("supported_formats"):
        fail("version_matrix.supported_formats does not match pack.mcmeta")
    for row in matrix.get("ranges", []):
        label = row.get("label", "?")
        formats = row.get("formats")
        if not isinstance(formats, list) or not formats:
            fail(f"version range {label} has no formats")
        for fmt in formats:
            if not isinstance(fmt, int) or not 1 <= fmt <= 999:
                fail(f"version range {label} has an invalid pack format: {fmt!r}")
        for event in row.get("events", []):
            if event not in sounds:
                fail(f"version range {label} requires missing sound event: {event}")

    return {
        "meta": meta,
        "sounds": sounds,
        "referenced": referenced,
        "png": (width, height),
    }


def iter_pack_files():
    for path in sorted(PACK.rglob("*")):
        if path.is_file():
            rel = path.relative_to(PACK).as_posix()
            if rel.endswith((".pyc", ".pyo")) or "/__pycache__/" in f"/{rel}":
                continue
            yield path, rel


def build(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        output.unlink()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path, rel in iter_pack_files():
            info = zipfile.ZipInfo(rel, date_time=FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 << 16)
            info.create_system = 3
            zf.writestr(info, path.read_bytes())
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(f"built  {output.relative_to(ROOT)}")
    print(f"size   {output.stat().st_size:,} bytes")
    print(f"sha256 {digest}")
    (output.parent / "SHA256SUMS.txt").write_text(
        f"{digest}  {output.name}\n", encoding="utf-8", newline="\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate only, do not build")
    parser.add_argument("--output", type=Path, help="output zip path")
    args = parser.parse_args()

    try:
        info = validate()
    except ValidationError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    sounds = info["sounds"]
    total = sum(1 for _ in SOUNDS_ROOT.rglob("*.ogg"))
    print(f"pack     Steve Hurt Sound Rework v{VERSION}")
    print(f"icon     {info['png'][0]}x{info['png'][1]} px")
    print(f"sounds   {len(sounds)} events, {total} ogg files")
    print(f"formats  {info['meta']['pack']['pack_format']}..{info['meta']['pack']['max_format']}")
    if args.check:
        print("check    ok")
        return 0

    output = args.output or (DIST / ZIP_NAME)
    if not output.is_absolute():
        output = ROOT / output
    build(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
