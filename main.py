#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Reads kitten.png from this script's own directory, validates it against
the competition gate (whole PNG, at most 1 MiB, at most 1024x1024 px),
and writes it to /output/entry.png.

Python 3.13 standard library only. No network access.
"""

import binascii
import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width and height from a PNG's IHDR chunk.

    Also walks the chunk chain, verifying each chunk's CRC and that
    the file ends with a proper IEND chunk, so a truncated or
    corrupted PNG is rejected instead of being copied through.
    """
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a PNG file (missing IHDR chunk)")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise ValueError("not a PNG file (zero dimension in IHDR)")

    offset = 8
    seen_iend = False
    while offset + 8 <= len(data):
        chunk_len = struct.unpack(">I", data[offset:offset + 4])[0]
        ctype = data[offset + 4:offset + 8]
        end = offset + 12 + chunk_len
        if end > len(data):
            raise ValueError("not a PNG file (truncated chunk)")
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = binascii.crc32(data[offset + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"not a PNG file (bad CRC in {ctype!r} chunk)")
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("not a PNG file (trailing data after IEND)")
            break
        offset = end
    if not seen_iend:
        raise ValueError("not a PNG file (missing IEND chunk)")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "kitten.png"
    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"error: kitten.png is {len(data)} bytes, over {MAX_BYTES}",
              file=sys.stderr)
        return 1

    try:
        width, height = read_png_dimensions(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(f"error: image is {width}x{height}, over "
              f"{MAX_DIMENSION}x{MAX_DIMENSION}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
