#!/usr/bin/env python3
"""news-image-20261203 entrypoint — Python standard library only.

Copies the front-page image this repository holds (entry.png, drawn by
render.py from the real news of Thursday 3 December 2026) to the output
path the harness expects. No network, no third-party packages, no
arguments: the same bytes are written on every run.
"""
import hashlib
import os
import shutil
import sys


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_copy(src, dst):
    """Check the copy is byte-identical to the image in this repo."""
    if sha256_of(src) != sha256_of(dst):
        raise SystemExit(f"copy mismatch: {src} != {dst}")
    print(f"verified: {dst} matches {src}")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    verify_copy(src, dst)
    print(f"wrote {dst}: {os.path.getsize(dst)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
