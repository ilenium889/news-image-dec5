#!/usr/bin/env python3
"""Entry program for news-image-20261205: "THE WORLD TODAY" front page.

Copies the pre-drawn entry.png (beside this file) to the output directory
and self-checks the competition gate limits before writing:
  - the file is a PNG (checked by its magic bytes),
  - it is at most 1 MiB (1048576 bytes),
  - it is at most 1024 x 1024 pixels,
  - every PNG chunk's CRC is valid.

Exits 1 without writing anything if any check fails. The copy is byte for
byte, so two runs always write identical bytes.

Standard library only. No network.
"""
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Validate the gate limits. Returns (width, height) or raises."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    pos = 8
    width = height = None
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated PNG chunk header")
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"truncated PNG chunk {ctype!r}")
        chunk = data[pos + 8:pos + 8 + length]
        crc_stored, = struct.unpack(">I", data[end - 4:end])
        crc_actual = zlib.crc32(ctype)
        crc_actual = zlib.crc32(chunk, crc_actual) & 0xFFFFFFFF
        if crc_actual != crc_stored:
            raise ValueError(f"PNG chunk {ctype!r} has a bad CRC")
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", chunk[:8])
            if width > MAX_DIM or height > MAX_DIM:
                raise ValueError(f"image is {width}x{height}, over 1024x1024")
        pos = end
        if ctype == b"IEND":
            break
    if width is None:
        raise ValueError("PNG has no IHDR chunk")
    if pos != len(data):
        raise ValueError("trailing data after the PNG IEND chunk")
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    width, height = check_png(SOURCE)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest}: {width}x{height} PNG, "
          f"{os.path.getsize(dest)} bytes")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        sys.exit(1)
