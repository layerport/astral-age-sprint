# How It Was Made — Astral Age Sprint

A 60-second vertical video about 80s New Age space magic fantasy.
The whole piece was built from still images, motion, and sound —
no camera footage was used at any point.

## Concept

The story follows a hooded traveller moving through a dreamlike
cosmos. Nebula skies swirl above chrome geometry, glowing sigils
float in the dark, and everything feels warm, slow, and a little
mystical — like a late-night synth record cover come alive.

The visual language is deliberately retro-futuristic: deep purples
and teals, soft starlight, reflective metal shapes, and symbols
that pulse gently instead of flashing hard.

## The 8 Shots

The video is made of 8 shots, each exactly 7.5 seconds long.
8 × 7.5 seconds gives the full 60-second runtime.

Each shot starts from a single still image. A slow zoom-out is
applied over the whole shot, so the frame feels like it is
breathing outward and revealing more of the world. The zoom is
gentle on purpose — fast movement would break the calm, drifting
mood of the piece.

Shot order was planned so the traveller's journey feels
continuous: wide sky, closer geometry, sigils, then back out to
the cosmos again for the closing image.

## Keyframes Sheet

All 8 stills are also collected into one keyframes sheet, laid
out as a 4 × 2 tile grid. Each tile is the frame taken from the
middle of its shot, at these times:

- Shot 1: T = 3.75
- Shot 2: T = 11.25
- Shot 3: T = 18.75
- Shot 4: T = 26.25
- Shot 5: T = 33.75
- Shot 6: T = 41.25
- Shot 7: T = 48.75
- Shot 8: T = 56.25

The sheet is a quick visual proof of the whole video: one glance
shows the colour, the traveller, and the mood of every shot.

## Audio

The soundtrack is a 60-second synth pad made from scratch for
this video. It is a soft, layered pad — slow chords, a warm low
end, and a little shimmer on top — designed to sit under the
images without competing with them.

It runs the full length of the video, fading in at the start and
fading out at the end so the piece opens and closes cleanly.

## Final Video

- Resolution: 1080 × 1920 (vertical)
- Frame rate: 30 fps
- Video codec: H.264
- Audio codec: AAC
- Duration: 60 seconds

The vertical 1080 × 1920 frame is the native format for the
sprint entry, so no cropping or reformatting was needed at the
end — the shots were composed vertically from the start.

## How main.py Works

The entry point is deliberately small. When `main.py` runs, it
takes the finished keyframes sheet (`keyframes.jpg`) and copies
it to `/output/entry.png`, which is the file the sprint expects
as the submission image.

There is no rendering or re-encoding inside that step — the
video and the sheet are already finished by then, so the script
is just a reliable handoff: take the sheet, place it where the
entry needs it, and finish.
