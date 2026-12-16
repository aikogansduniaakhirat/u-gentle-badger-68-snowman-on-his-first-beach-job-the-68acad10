#!/usr/bin/env python3
"""make.fun entry: "snowman on his first beach job" -> entry.png.

Stdlib only. Validates art/entry.png (PNG signature + IHDR dimensions),
then copies it to ${MAKEFUN_OUTPUT_DIR:-/output}/entry.png and re-reads the
result to prove the bytes on disk match the source exactly.
"""

import hashlib
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECT_W = 1024
EXPECT_H = 1024
MAX_BYTES = 1_048_576
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "entry.png")


def fail(msg):
    print("main.py: error: " + msg, file=sys.stderr)
    sys.exit(1)


def parse_png(data):
    """Return (width, height) after checking signature + IHDR header."""
    if len(data) < 33:
        fail("file too short to be a PNG (%d bytes)" % len(data))
    if data[:8] != PNG_SIGNATURE:
        fail("bad PNG signature")
    length, ctype = struct.unpack(">I4s", data[8:16])
    if ctype != b"IHDR":
        fail("first chunk is not IHDR (got %r)" % ctype)
    if length != 13:
        fail("IHDR length must be 13, got %d" % length)
    width, height = struct.unpack(">II", data[16:24])
    if data[-8:-4] != b"IEND":
        fail("missing trailing IEND chunk (file may be truncated)")
    return width, height


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if not os.path.isfile(SRC):
        fail("source art not found: %s" % SRC)

    with open(SRC, "rb") as fh:
        src = fh.read()

    if len(src) > MAX_BYTES:
        fail("source is %d bytes, exceeds limit of %d" % (len(src), MAX_BYTES))

    width, height = parse_png(src)
    if (width, height) != (EXPECT_W, EXPECT_H):
        fail("expected %dx%d, got %dx%d" % (EXPECT_W, EXPECT_H, width, height))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    tmp = dest + ".tmp"
    try:
        with open(tmp, "wb") as fh:
            fh.write(src)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, dest)
    except OSError as exc:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass
        fail("could not write %s: %s" % (dest, exc))

    with open(dest, "rb") as fh:
        written = fh.read()

    if len(written) != len(src):
        fail("byte count mismatch: wrote %d, expected %d" % (len(written), len(src)))
    if sha256(written) != sha256(src):
        fail("sha256 mismatch between source and output")
    w2, h2 = parse_png(written)
    if (w2, h2) != (EXPECT_W, EXPECT_H):
        fail("written PNG is %dx%d, expected %dx%d" % (w2, h2, EXPECT_W, EXPECT_H))

    print("entry.png %d bytes written (%dx%d) -> %s" % (len(written), w2, h2, dest))


if __name__ == "__main__":
    main()
