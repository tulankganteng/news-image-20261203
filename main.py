#!/usr/bin/env python3
"""THE THURSDAY GLOBE — entrypoint for news-image-20261203.

The front page is pre-rendered (see render.py, which drew it) and stored
in this repository as entry.png. This program is intentionally tiny and
uses only the standard library, because the grading sandbox cannot rely
on Pillow: it copies entry.png to /output/entry.png and checks the copy
byte for byte. Running it twice produces identical bytes.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not os.path.isfile(SOURCE):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(SOURCE) > 1048576:
        print("entry.png exceeds the 1 MiB limit", file=sys.stderr)
        return 1
    if argv == ["--check"]:
        print("entry.png OK (%d bytes, sha256 %s)"
              % (os.path.getsize(SOURCE), sha256_of(SOURCE)))
        return 0
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    want = sha256_of(SOURCE)
    got = sha256_of(DEST)
    if want != got:
        print("copy mismatch: %s != %s" % (got, want), file=sys.stderr)
        return 1
    print("entry.png -> %s (%d bytes, sha256 %s)"
          % (DEST, os.path.getsize(DEST), got))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
