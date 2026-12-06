#!/usr/bin/env python3
"""news-image-20261206 entry program.

Copies the pre-rendered front page (entry.png, drawn by render.py in
this repository) to the output directory. Standard library only, no
network, fully deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)

    # Gate-limit self-check: PNG signature, size, dimensions.
    with open(dst, "rb") as f:
        head = f.read(33)
    size = os.path.getsize(dst)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("gate: not a PNG", file=sys.stderr)
        sys.exit(1)
    if size > MAX_BYTES:
        print(f"gate: {size} bytes exceeds {MAX_BYTES}", file=sys.stderr)
        sys.exit(1)
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > MAX_DIM or height > MAX_DIM:
        print(f"gate: {width}x{height} exceeds {MAX_DIM}", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {dst} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
