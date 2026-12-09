#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Extract the 8-still keyframes sheet from video.mp4 (kit commands).

Runs the exact kit pipeline via subprocess:
* ffprobe the duration D of video.mp4;
* for i in 0..7, grab the frame at T = (i + 0.5) * D / 8 (3 decimals),
  scaled/padded to a 248x441 still;
* tile the 8 stills into a 4x2 contact sheet, keyframes.jpg.

Requires ffmpeg/ffprobe on PATH. Deterministic: same video in,
same sheet out. No network, no randomness, no clock.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEO = os.path.join(HERE, "video.mp4")
SHEET = os.path.join(HERE, "keyframes.jpg")

NUM_STILLS = 8
STILL_FILTER = (
    "scale=248:441:force_original_aspect_ratio=decrease,"
    "pad=248:441:(ow-iw)/2:(oh-ih)/2:black"
)


def run(cmd, **kwargs):
    """Run a command, echoing it first; abort on failure."""
    print("+ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kwargs)


def probe_duration(path):
    """Return the duration of a media file in seconds (float)."""
    out = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            path,
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return float(out.stdout.strip())


def grab_stills(duration):
    """Grab one still per eighth of the video; return the still paths."""
    stills = []
    for i in range(NUM_STILLS):
        t = (i + 0.5) * duration / NUM_STILLS
        still = os.path.join(HERE, "still-%d.png" % i)
        run([
            "ffmpeg", "-v", "error", "-y",
            "-ss", "%.3f" % t,
            "-i", VIDEO,
            "-frames:v", "1",
            "-vf", STILL_FILTER,
            still,
        ])
        stills.append(still)
    return stills


def tile_sheet():
    """Tile the 8 stills into the 4x2 contact sheet."""
    run([
        "ffmpeg", "-v", "error", "-y",
        "-i", os.path.join(HERE, "still-%d.png"),
        "-vf", "tile=4x2:padding=4:color=black",
        "-frames:v", "1",
        "-q:v", "3",
        SHEET,
    ])


def main():
    if not os.path.isfile(VIDEO):
        sys.exit("missing video: %s (run build_video.py first)" % VIDEO)
    duration = probe_duration(VIDEO)
    print("duration: %.3f s" % duration)
    grab_stills(duration)
    tile_sheet()
    size = os.path.getsize(SHEET)
    print("wrote %s (%d bytes)" % (SHEET, size))
    if size > 1048576:
        sys.exit("keyframes.jpg exceeds 1 MiB: %d bytes" % size)


if __name__ == "__main__":
    main()
