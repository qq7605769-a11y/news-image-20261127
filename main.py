#!/usr/bin/env python3
"""Entry program for news-image-20261127 (Python 3.13, stdlib only).

Writes the finished front page (entry.png, in this directory) to the
grader's output directory. Before copying, it checks the PNG is whole:
the 8-byte signature, a chunk chain that ends in IEND with every chunk's
CRC matching, dimensions within 1024x1024, and a total size within 1 MiB.
No network; two runs write the same bytes.
"""
import os
import struct
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def check_png(blob):
    """Return (width, height) if blob is a whole, in-limits PNG, else raise."""
    if len(blob) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB limit" % len(blob))
    if blob[:8] != PNG_MAGIC:
        raise ValueError("entry.png has a bad PNG signature")
    pos, width, height, seen_iend = 8, None, None, False
    while pos + 8 <= len(blob):
        size = struct.unpack(">I", blob[pos:pos + 4])[0]
        kind = blob[pos + 4:pos + 8]
        end = pos + 12 + size
        if end > len(blob):
            raise ValueError("truncated chunk %r" % kind)
        payload = blob[pos + 8:pos + 8 + size]
        crc = struct.unpack(">I", blob[pos + 8 + size:end])[0]
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != crc:
            raise ValueError("chunk %r fails its CRC" % kind)
        if kind == b"IHDR":
            width, height = struct.unpack(">II", payload[:8])
        if kind == b"IEND":
            seen_iend = True
            if end != len(blob):
                raise ValueError("bytes after IEND")
            break
        pos = end
    if width is None:
        raise ValueError("no IHDR chunk")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("image is %dx%d, over 1024x1024" % (width, height))
    if not seen_iend:
        raise ValueError("no IEND chunk: file is truncated")
    return width, height


def main():
    blob = SOURCE.read_bytes()
    width, height = check_png(blob)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)
    # Read it back and confirm what landed is exactly what we validated.
    written = TARGET.read_bytes()
    if written != blob:
        raise ValueError("written entry.png differs from the validated source")
    w2, h2 = check_png(written)
    if (w2, h2) != (width, height):
        raise ValueError("written entry.png dimensions differ")
    print("entry.png: %dx%d, %d bytes -> %s" % (width, height, len(blob), TARGET))
    return 0


if __name__ == "__main__":
    sys.exit(main())
