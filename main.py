#!/usr/bin/env python3
"""Entrypoint for news-image-20261129 (stdlib only, no network, no Pillow).

The grader runs bare python:3.13 with no third-party packages, so this
file uses only the standard library. It reads the pre-rendered image
assets/entry.png (drawn on the dev machine by draw.py with Pillow),
validates it, and copies its bytes unchanged to
$MAKEFUN_OUTPUT_DIR/entry.png.

Validation: PNG magic, IHDR width/height 1024x1024, file size <= 1 MiB.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")

MAX_BYTES = 1_048_576
WANT_W, WANT_H = 1024, 1024


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(SRC):
        fail("missing asset: " + SRC)

    with open(SRC, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    w, h = struct.unpack(">II", data[16:24])
    if (w, h) != (WANT_W, WANT_H):
        fail("entry.png is %dx%d, expected %dx%d" % (w, h, WANT_W, WANT_H))

    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)

    print("wrote %s (%d bytes, %dx%d)" % (dst, len(data), w, h))


if __name__ == "__main__":
    main()
