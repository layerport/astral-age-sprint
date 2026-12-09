#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Astral Age Sprint entrypoint (make.fun).

Copies the pre-rendered keyframes sheet (keyframes.jpg) to the
output directory as entry.png, byte for byte. The video itself is
built offline by build_video.py + make_keyframes.py; this entrypoint
does no rendering, no network, no randomness and reads no clock, so
it is fully deterministic.

Output directory is $MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
import shutil
import sys

SHEET_NAME = "keyframes.jpg"
ENTRY_NAME = "entry.png"
MAX_ENTRY_BYTES = 1048576


def sheet_path():
    """Absolute path of the keyframes sheet next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SHEET_NAME)


def output_path():
    """Absolute path of the entry file in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, ENTRY_NAME)


def main():
    """Copy the sheet to the output directory; return the exit code."""
    src = sheet_path()
    if not os.path.isfile(src):
        print("error: keyframes sheet not found: %s" % src, file=sys.stderr)
        return 1
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > MAX_ENTRY_BYTES:
        print(
            "error: entry exceeds 1 MiB: %s (%d bytes)" % (dst, size),
            file=sys.stderr,
        )
        return 1
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
