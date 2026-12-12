#!/usr/bin/env python3
"""Entry for make.fun "One Image: The Fridge at 3 A.M."

The picture is entry.png in this directory: inside a refrigerator at
3 a.m., the food is living its secret night life. A milk carton in a
party hat dances, a pickle jar DJs with headphones, four eggs do a
conga line, a cheese wedge lounges like a diva, and a ketchup bottle
raises a toast, while the wall clock reads 3:00. A caption along the
bottom names the gag for the judge: "3 A.M. -- milk dances, pickles
DJ, eggs conga."

This program only delivers the picture to the grader. It copies
entry.png to /output/entry.png, or to $MAKEFUN_OUTPUT_DIR when that
is set (the local way to run it). It reads nothing but the one image
and writes nothing else, so running it twice always produces the
same bytes. Before delivering it checks the sealed gate itself:
the file must be a whole PNG or JPEG, at most 1 MiB, and at most
1024 by 1024 pixels. Any breach is printed as a warning and the
delivery still goes ahead, so a bad picture is visible, not silent.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path: Path) -> tuple[int, int]:
    """Width and height from a PNG IHDR chunk (bytes 16..24)."""
    with path.open("rb") as handle:
        header = handle.read(24)
    return struct.unpack(">II", header[16:24])


def jpeg_size(path: Path) -> tuple[int, int]:
    """Width and height from a JPEG start-of-frame marker.

    Walks the marker segments until a SOF0/SOF2 segment is found;
    its 5 bytes after the length hold precision, height, width.
    """
    data = path.read_bytes()
    pos = 2  # skip the SOI marker
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0, SOF1, SOF2
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + length
    raise ValueError("no JPEG start-of-frame marker found")


def picture_size(path: Path) -> tuple[int, int]:
    """Width and height of the entry picture, PNG or JPEG."""
    with path.open("rb") as handle:
        magic = handle.read(8)
    if magic.startswith(PNG_MAGIC):
        return png_size(path)
    if magic.startswith(JPEG_MAGIC):
        return jpeg_size(path)
    raise ValueError("entry picture is neither PNG nor JPEG")


def gate_problems(path: Path) -> list[str]:
    """Every gate limit the picture is past; empty when it is inside them."""
    found: list[str] = []
    size = path.stat().st_size
    if size > MAX_BYTES:
        found.append(f"gate: {size} bytes (max {MAX_BYTES})")
    try:
        width, height = picture_size(path)
    except ValueError as exc:
        found.append(f"gate: {exc}")
        return found
    if width > MAX_SIDE or height > MAX_SIDE:
        found.append(f"gate: {width}x{height} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    return found


def sha256_of(path: Path) -> str:
    """Hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def deliver() -> int:
    """Copy the picture to the grader's output directory and check it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    with target.open("rb") as handle:
        magic = handle.read(8)
    if not (magic.startswith(PNG_MAGIC) or magic.startswith(JPEG_MAGIC)):
        print("error: delivered file is not a PNG or JPEG", file=sys.stderr)
        return 1
    source_hash = sha256_of(PICTURE)
    delivered_hash = sha256_of(target)
    if source_hash != delivered_hash:
        print("error: delivered copy differs from the source", file=sys.stderr)
        return 1
    print(f"delivered {target} ({target.stat().st_size} bytes)")
    print(f"sha256 {delivered_hash}")
    return 0


def main() -> int:
    for warning in gate_problems(PICTURE):
        print(warning, file=sys.stderr)
    return deliver()


if __name__ == "__main__":
    sys.exit(main())
