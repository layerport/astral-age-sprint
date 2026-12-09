#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Assemble video.mp4 for the Astral Age Sprint entry.

Takes the eight source stills in ``frames/`` (frame-01.png .. frame-08.png)
and the synthesized score ``audio.wav``, and builds a 60 s vertical video:

* each still plays for 7.5 s with a slow Ken Burns zoom/pan (ffmpeg zoompan),
  alternating zoom-in / zoom-out so neighbouring shots feel different;
* shots are joined with hard cuts, so every judge sampling instant
  (3.75 s, 11.25 s, ...) falls in the middle of a shot that plays for
  seconds, never on a flash frame;
* the result is 1080x1920, H.264 (libx264, yuv420p, crf 20), 30 fps, with
  the AAC-encoded original score, faststart enabled.

After the video is built, ``make_keyframes.py`` (same commands as the kit)
extracts the 8-still sheet keyframes.jpg. Requires ffmpeg/ffprobe on PATH.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES_DIR = os.path.join(HERE, "frames")
AUDIO_WAV = os.path.join(HERE, "audio.wav")
VIDEO_OUT = os.path.join(HERE, "video.mp4")

FPS = 30
SHOT_SECONDS = 7.5
FRAMES_PER_SHOT = int(FPS * SHOT_SECONDS)  # 225
WIDTH, HEIGHT = 1080, 1920
NUM_SHOTS = 8


def run(cmd, **kwargs):
    """Run a command, echoing it first; abort on failure."""
    print("+ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kwargs)


def zoompan_filter(shot_index):
    """zoompan expression for one shot.

    Even shots zoom gently in (1.00 -> 1.12), odd shots zoom gently out
    (1.12 -> 1.00), each with a slow horizontal drift in the opposite
    direction, so the motion alternates across the video.
    """
    n = FRAMES_PER_SHOT
    if shot_index % 2 == 0:
        zoom = "1+0.12*on/%d" % (n - 1)
        x_expr = "'iw/2-(iw/zoom/2)-20*on/%d'" % (n - 1)
    else:
        zoom = "1.12-0.12*on/%d" % (n - 1)
        x_expr = "'iw/2-(iw/zoom/2)+20*on/%d'" % (n - 1)
    return (
        "scale=2160:3840,"
        "zoompan=z='%s':x=%s:y='ih/2-(ih/zoom/2)':d=%d:s=%dx%d:fps=%d"
        % (zoom, x_expr, 1, WIDTH, HEIGHT, FPS)
    )


def build_segments(tmpdir):
    """Render one 7.5 s segment per still; return the segment paths."""
    segments = []
    for i in range(1, NUM_SHOTS + 1):
        src = os.path.join(FRAMES_DIR, "frame-%02d.png" % i)
        if not os.path.isfile(src):
            sys.exit("missing still: %s" % src)
        seg = os.path.join(tmpdir, "seg-%02d.mp4" % i)
        run([
            "ffmpeg", "-v", "error", "-y",
            "-framerate", str(FPS), "-loop", "1", "-i", src,
            "-vf", zoompan_filter(i - 1),
            "-frames:v", str(FRAMES_PER_SHOT),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
            "-r", str(FPS), seg,
        ])
        segments.append(seg)
    return segments


def main():
    if not os.path.isfile(AUDIO_WAV):
        sys.exit("missing audio: %s (run make_audio.py first)" % AUDIO_WAV)
    tmpdir = os.path.join(HERE, ".build-tmp")
    os.makedirs(tmpdir, exist_ok=True)

    segments = build_segments(tmpdir)

    concat_list = os.path.join(tmpdir, "concat.txt")
    with open(concat_list, "w") as f:
        for seg in segments:
            f.write("file '%s'\n" % seg)

    video_only = os.path.join(tmpdir, "video-only.mp4")
    run([
        "ffmpeg", "-v", "error", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-c", "copy", video_only,
    ])
    run([
        "ffmpeg", "-v", "error", "-y",
        "-i", video_only, "-i", AUDIO_WAV,
        "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
        "-c:a", "aac", "-b:a", "160k",
        "-r", str(FPS), "-t", str(NUM_SHOTS * SHOT_SECONDS),
        "-movflags", "+faststart",
        VIDEO_OUT,
    ])
    print("wrote %s" % VIDEO_OUT)


if __name__ == "__main__":
    main()

