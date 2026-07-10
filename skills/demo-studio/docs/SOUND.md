# Sound design — the full playbook

How to put the RIGHT sound effect on every animation, end to end. The video renders SILENT, then a
single SFX track is built as a data file and muxed on. This is battle-tested (40+ iterations building
the original film) and the reason the demo feels satisfying instead of flat.

The repo ships everything you need: an all-original kit in `sfx/`, the synth that made it
(`templates/make_kit.py`), and the cue placer (`templates/build_audio_kit.py`).

## The pipeline (always the same)
1. **Render the video silent** (HyperFrames). Never bake audio into the composition — keep it a
   separate layer you can re-roll independently.
2. **Have a KIT** of clean one-shot `.wav`s in `sfx/` (already shipped; regenerate with
   `python3 templates/make_kit.py`). One file per sound *type*, short, dry, peak-normalized.
3. **Write a CUE LIST** in `templates/build_audio_kit.py`: `(time_seconds, token, gain_dB, semitones)`
   per hit, timed to the exact animation beats. The script trims, pitch-shifts, gains, sums into one
   buffer, soft-limits, writes `master.wav`.
4. **Mux** onto the silent video:
   ```
   python3 templates/build_audio_kit.py master.wav
   ffmpeg -y -i out/video.mp4 -i master.wav -c:v copy -c:a aac -b:a 256k -shortest out/video-sound.mp4
   ```
5. **Verify by measuring** (you can't hear a render): print per-section RMS/peak so you know each cue
   fired and the mix has dynamics (loud explosion, quiet gaps). Extract a frame at each hit to confirm sync.

## Why the kit is synthesized

Every sound in `sfx/` is generated from numpy in `templates/make_kit.py` — no samples, no licensed
files — so the whole kit is original and license-clean to ship and reuse. Two reasons beyond licensing:

- **Dry percussive one-shots** (click, pop, tick, thump, type) are exactly what text-to-audio models
  return *near-silent* on. Synth is simply the right tool.
- A **cohesive kit from one engine** beats a grab-bag of random library files whose timbres clash.

You can swap in richer generated or recorded textures later (a real duck quack, a lush riser). If you
do: extract ONE clean event, trim to its first onset, fade the ends, normalize, and check the
peak (> 0.1) — and mind the source's license before redistributing.

## Motion → SFX mapping (the canonical table)

Pick the sound by **how the thing moves**, tied to the story beat. One clear sound per real beat; let
gaps breathe. Tokens below are files in `sfx/`.

| Animation | Sound (token) | Notes |
|---|---|---|
| Element appears / pops in | **pop** (pitch-varied) | the workhorse, ~75% of cues |
| Hero element (record button, CTA) | **pophard** | lower/harder pop |
| Mouse click / cursor / checkbox | **click** | loud + a touch of **thump** under it for "press down" |
| Panel flies in (3D), scene transition | **whoosh** | |
| Hard scene CUT / big reveal | **thump** | ~1 per 4-6s only; overuse kills it |
| Camera zoom in / out | **zoomin / zoomout** | |
| Box draws / arrow draws / drag | **swish / drag** | soft, it's *appearing*, not a physical object |
| Many things implode / converge | **wash** (heavy-lowpass) | **implode** = reversed whoosh for the suck-in |
| Counter / points accumulate | **coin**, ascending pitch | one of the few "character" sounds; people love it |
| Typing on screen | **type** | light, sparse |
| Saved / captured / confirm / "it's live" | **confirm** (warm muffled) | keep ONE confirm sound across all such moments |
| Explosion endcard | **boom**, full level | the loudest moment; duck everything around it |
| Value-prop / resolve hold | **resolve** | a warm swell, not a tick |
| Notification appears | **notify / ding / dinghi** | |
| Unlock / level-up | **unlock** | two-note up |

## Mixing rules
- **pop = the landing, whoosh = the motion.** Layer them: whoosh starts ~80-120ms before the element
  settles, pop lands on the settle frame.
- **Vary pitch ±2-3 semitones** on repeated pops. **Cascades climb a scale** (ascending semitones) so
  they don't machine-gun.
- **Anti-machine-gun:** when many items appear fast (e.g. 12 cards in 0.66s), don't fire 12 equal pops —
  **accent alternate hits** (loud/soft, e.g. -14/-19 dB) so it reads as ~6 prominent + soft in-between.
  If it still feels too fast, the real fix is re-timing the *video* so items stagger slower.
- **Impacts only on hard cuts** (~1 per 4-6s). **Duck the sounds around a boom** so it dominates.
- Keep it **light** (~0.8-1 hit/sec average; denser only in floods/cascades/credits). Leave **silent
  gaps** — wall-to-wall SFX sounds cheap.
- **Trim every clip to its attack** and cap its length so reverb tails don't pile into mud.
- SFX **mono/centered**; if you add a music bed later it goes wide and the SFX cut through.

## What people actually reject (the confirm/success sound especially)
The "captured/success" sound is the hardest. Rejected, in order: a sharp ping, a 2-note marimba chime
("annoying chime"), a descending sweep ("laser beep"), a warm rising tone ("still a tick"). What
landed: a **single warm, low-passed (muffled) marimba 'tok'** with a soft woody attack — that's the
`confirm` token. Lesson: for "this happened / saved", go **warm + muffled + percussive-ish, not bright,
not melodic, not a sweep**, and reuse the SAME confirm sound everywhere so it's a consistent language.

## Files
- `sfx/*.wav` — the 25-sound kit, ready to use.
- `templates/make_kit.py` — synthesizes the whole kit (edit recipes / add sounds here).
- `templates/build_audio_kit.py` — the cue list + placer + limiter; edit the `CUES` list, re-run.
