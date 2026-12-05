#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page to /output/entry.png.

Stdlib only. Deterministic: the same bytes are written on every run,
because entry.png is a fixed file in this repository and the copy is a
plain byte copy. No network, no randomness, no timestamps.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
