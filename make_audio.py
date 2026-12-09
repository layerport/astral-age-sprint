#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Synthesize the original ambient score for the Astral Age Sprint video.

An original 60-second New Age synth-pad piece, generated from scratch with
numpy — no samples, no borrowed music:

* a slow four-chord progression (Cmaj7 -> Am7 -> Fmaj7 -> G), 15 s per
  chord, each chord voiced as layered detuned sine/triangle pads with a
  slow attack and release;
* a soft high chime arpeggio (sine partials with exponential decay)
  wandering over a C-major pentatonic, one note every ~1.9 s;
* a slow amplitude swell (a gentle "filter-like" breathing LFO) over the
  whole piece, plus a 2 s fade in and a 3 s fade out.

Writes a 44.1 kHz 16-bit stereo WAV (``audio.wav``) next to this script.
"""

import math
import os
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_WAV = os.path.join(HERE, "audio.wav")

SR = 44100
DURATION = 60.0
N = int(SR * DURATION)

# MIDI note numbers for the four chords (15 s each).
CHORDS = [
    [48, 52, 55, 59],   # Cmaj7  (C E G B)
    [45, 48, 52, 55],   # Am7   (A C E G)
    [41, 45, 48, 53],   # Fmaj7 (F A C E)
    [43, 47, 50, 55],   # G     (G B D G)
]
CHORD_SECONDS = 15.0

# Pentatonic chime notes (MIDI), one per ~1.875 s, high register.
CHIME_NOTES = [76, 79, 81, 84, 79, 76, 81, 84, 86, 84, 81, 79,
               76, 79, 84, 81, 79, 76, 72, 76, 79, 81, 84, 88,
               86, 84, 81, 79, 76, 81, 84, 79]
CHIME_STEP = 1.875


def midi_to_freq(midi):
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)


def triangle(phase):
    """Triangle wave in [-1, 1] from a phase in cycles."""
    return 2.0 * np.abs(2.0 * (phase - np.floor(phase + 0.5))) - 1.0


def pad_track():
    """Layered detuned pads, one chord per 15 s block."""
    t = np.arange(N) / SR
    out = np.zeros(N)
    chord_len = int(CHORD_SECONDS * SR)
    for ci, chord in enumerate(CHORDS):
        start = ci * chord_len
        end = min(start + chord_len, N)
        seg_t = t[start:end] - t[start]
        # Slow attack (3 s) and release (3 s) envelope per chord.
        env = np.ones_like(seg_t)
        attack = seg_t < 3.0
        env[attack] = 0.5 - 0.5 * np.cos(np.pi * seg_t[attack] / 3.0)
        rel = seg_t > CHORD_SECONDS - 3.0
        env[rel] = 0.5 + 0.5 * np.cos(
            np.pi * (seg_t[rel] - (CHORD_SECONDS - 3.0)) / 3.0)
        voice = np.zeros_like(seg_t)
        for midi in chord:
            f = midi_to_freq(midi)
            phase = f * seg_t
            # Fundamental sine + slightly detuned triangle + soft octave.
            voice += np.sin(2 * np.pi * phase)
            voice += 0.6 * triangle(phase * 1.003)
            voice += 0.25 * np.sin(2 * np.pi * 2.0 * phase)
        # Soft sub-bass root one octave below the chord's lowest note.
        voice += 0.5 * np.sin(2 * np.pi * midi_to_freq(chord[0] - 12) * seg_t)
        voice *= env / len(chord)
        out[start:end] += voice
    return out


def chime_track():
    """Soft high chimes with exponential decay, one note per step."""
    t = np.arange(N) / SR
    out = np.zeros(N)
    for i, midi in enumerate(CHIME_NOTES):
        start = int(i * CHIME_STEP * SR)
        if start >= N:
            break
        f = midi_to_freq(midi)
        seg_len = min(int(3.0 * SR), N - start)
        seg_t = np.arange(seg_len) / SR
        decay = np.exp(-seg_t * 1.8)
        note = (np.sin(2 * np.pi * f * seg_t)
                + 0.4 * np.sin(2 * np.pi * 2.0 * f * seg_t)
                + 0.15 * np.sin(2 * np.pi * 3.01 * f * seg_t))
        out[start:start + seg_len] += 0.35 * note * decay
    return out


def main():
    t = np.arange(N) / SR
    mix = 0.55 * pad_track() + chime_track()
    # Slow breathing swell across the whole piece (period ~20 s).
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * t / 20.0 - math.pi / 2)
    mix *= swell
    # Fade in (2 s) and fade out (3 s).
    fade_in = np.minimum(t / 2.0, 1.0)
    fade_out = np.minimum((DURATION - t) / 3.0, 1.0)
    mix *= np.minimum(fade_in, fade_out)
    # Normalize to a gentle -3 dB peak and write 16-bit stereo WAV.
    peak = np.max(np.abs(mix))
    mix = mix / peak * 0.7 if peak > 0 else mix
    stereo = np.stack([mix, mix], axis=1)
    pcm = (stereo * 32767).astype(np.int16)
    with wave.open(OUT_WAV, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote %s (%.1f s)" % (OUT_WAV, DURATION))


if __name__ == "__main__":
    main()

