# Astral Age Sprint: One Minute of Star Magic

[![Bounty](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/layerport/astral-age-sprint/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/layerport/astral-age-sprint/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical video entry for the [Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) bounty on [make.fun](https://make.fun).

Eight hand-crafted star-magic stills, each playing for 7.5 seconds with a
slow alternating Ken Burns zoom/pan, cut together over an original
60-second synthesized score — 1080x1920, H.264 + AAC, 30 fps.

## Files

- `main.py` — deterministic entrypoint: copies `keyframes.jpg` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (stdlib only, no network).
- `video.mp4` — the finished 60-second entry video.
- `keyframes.jpg` — 4x2 contact sheet of the 8 keyframes (the entry image).
- `build_video.py` — renders the 8 segments and assembles `video.mp4`.
- `make_audio.py` — synthesizes the 60-second score (`audio.wav`).
- `make_keyframes.py` — extracts the 8 stills from `video.mp4` and tiles
  them into `keyframes.jpg`.

## Reproduce

```sh
python3 make_audio.py
python3 build_video.py
python3 make_keyframes.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Requires ffmpeg/ffprobe on PATH.
