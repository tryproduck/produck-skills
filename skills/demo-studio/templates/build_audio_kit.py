#!/usr/bin/env python3
"""
DemoStudio — place the SFX cues into one master track.

Your video renders SILENT. This script reads the kit in `sfx/`, drops each sound at an
exact time, pitch-shifts / gains it, sums everything into one buffer, soft-limits, and
writes `master.wav`. Then you mux that onto the video:

    pip install numpy soundfile librosa
    python3 templates/build_audio_kit.py master.wav
    ffmpeg -y -i out/video.mp4 -i master.wav -c:v copy -c:a aac -b:a 256k -shortest out/video-sound.mp4

The whole point is that the mix is a DATA FILE, not hand-placed clips. On feedback you edit
the CUES list `(time_seconds, token, gain_dB, semitones)` and re-render in a second. Keep the
silent master untouched and ship a separate `-sound.mp4` so you can A/B.

Read docs/SOUND.md for the motion->SFX mapping and the mixing rules baked into the cues below.
"""
import numpy as np, soundfile as sf, librosa, os, sys

SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(ROOT, 'sfx')

# ---------------------------------------------------------------------------
# EDIT THIS. One row per sound hit, timed to a real animation beat in your video:
#   (time_in_seconds, token, gain_dB, semitones)
# token = a filename in sfx/ without .wav. gain 0 = loudest; -14 is a normal pop.
# semitones = pitch shift (vary +/-2-3 on repeated pops so they don't machine-gun).
# The list below is a worked ~10s demo (see example/starter.html) — replace with yours.
# ---------------------------------------------------------------------------
CUES = [
    # intro: logo thump + tagline pop
    (0.15, 'thump',  -7),
    (0.18, 'whoosh', -13),
    (0.60, 'pop',    -15, 2),
    # flood of cards: one pop each, ACCENTED loud/soft so a fast burst doesn't machine-gun
    (2.60, 'pop', -14, 0), (2.66, 'pop', -19, 2), (2.72, 'pop', -14, 3),
    (2.78, 'pop', -19, 5), (2.84, 'pop', -14, 4), (2.90, 'pop', -19, 6),
    (3.30, 'wash', -6),                       # cards converge -> smooth wash
    (3.80, 'click', 0), (3.80, 'thump', -8),  # cursor click = click + a touch of thump under it
    # capture beat
    (4.60, 'whoosh', -11), (4.72, 'pop', -13), (5.20, 'type', -15),
    (6.10, 'confirm', -9),                     # saved / captured / is-live (reuse everywhere)
    (6.60, 'zoomin', -11),                     # camera push
    # context accumulates: 6 coins climbing a scale as a counter ticks up
    (7.40, 'coin', -9, 0), (7.54, 'coin', -9, 2), (7.68, 'coin', -9, 4),
    (7.82, 'coin', -9, 7), (7.96, 'coin', -9, 9), (8.10, 'coin', -9, 12),
    # endcard: riser -> BOOM (loudest, duck everything around it) -> resolve
    (8.70, 'riser', -9),
    (9.30, 'boom',   0),
    (9.60, 'whoosh', -17), (9.62, 'pop', -14, 0), (9.82, 'pop', -14, 4),
    (10.30, 'resolve', -11),
]

cache = {}
def load(tok, semis=0):
    key = (tok, semis)
    if key in cache: return cache[key]
    y, _ = librosa.load(os.path.join(KIT, tok + '.wav'), sr=SR, mono=True)
    if semis: y = librosa.effects.pitch_shift(y, sr=SR, n_steps=semis)
    m = np.max(np.abs(y)) or 1.0
    cache[key] = (y / m).astype(np.float32)
    return cache[key]

def main():
    total = max(t for t, *_ in CUES) + 2.0
    buf = np.zeros(int(total * SR), dtype=np.float32)
    for cue in CUES:
        t, tok, g = cue[0], cue[1], cue[2]
        semis = cue[3] if len(cue) > 3 else 0
        y = load(tok, semis) * (10 ** (g / 20))
        s = int(t * SR); e = min(len(buf), s + len(y))
        if e > s: buf[s:e] += y[:e - s]
    buf = np.tanh(buf * 1.05)                              # soft limiter
    pk = np.max(np.abs(buf)) or 1.0
    buf = buf / pk * (10 ** (-1.5 / 20))                  # -1.5 dBFS headroom
    out = sys.argv[1] if len(sys.argv) > 1 else 'master.wav'
    sf.write(out, buf, SR)
    print(f'wrote {out}: {round(len(buf)/SR, 1)}s, {len(CUES)} cues')

if __name__ == '__main__':
    main()
