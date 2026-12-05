#!/usr/bin/env python3
"""Copy the pre-rendered 5 December front page into the harness output dir.

Stdlib only. The PNG is a fixed file in this repository, so every run
writes the same bytes: deterministic, with no network, no clock and no
randomness anywhere in the path.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def main():
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
