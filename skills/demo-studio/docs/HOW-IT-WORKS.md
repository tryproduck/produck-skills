# Step 2 — How it works

Five minutes here and nothing in the tutorial will feel like magic. DemoStudio has only a few moving
parts, and they fit together in a straight line.

## The big idea: a web page that gets filmed

Your entire video is **one HTML file**. It has your scenes as `<div>`s, your styling in CSS, and your
animations in a little JavaScript. Then a tool called **HyperFrames** opens that page in a headless
browser, and instead of *playing* the animation, it **steps to each moment in time, screenshots the
page, and stacks the screenshots into a video.**

A 30-second video at 30 frames per second is 900 screenshots. HyperFrames takes all 900 and hands them
to ffmpeg, which encodes them into an MP4. That's the whole platform.

Two consequences fall out of "screenshot each moment," and they shape everything:

1. **The animation must be seekable, not just playable.** HyperFrames doesn't press play and record. It
   jumps to `t = 12.4s`, screenshots, jumps to `t = 12.433s`, screenshots. So your animation has to be
   able to render *any* moment on demand. That's why we use one **paused timeline** (below).
2. **Nothing random or clock-based.** If a shard flies to a random angle, it will be a *different*
   random angle in each screenshot, and the shard will jitter and tear. Same for `Date.now()`. Anything
   that should look random uses a **seeded** generator, so "random" is the same every time that frame is
   drawn.

## The paused timeline

We use [GSAP](https://gsap.com) (a battle-tested animation library) to describe the whole video as one
**timeline**, and we keep it **paused**:

```js
const tl = gsap.timeline({ paused: true });
window.__timelines = { main: tl };     // HyperFrames finds this and drives it
```

You add every animation to `tl` with an **absolute start time** (the last argument):

```js
tl.from("#logo",    { scale: 0, opacity: 0 }, 0.2);    // at 0.2s
tl.to  ("#window",  { scale: 1.3 },           6.6);    // camera push at 6.6s
tl.fromTo("#disc",  { scale: 0 }, { scale: 6 }, 9.3);  // explosion at 9.3s
```

Because the timeline is paused, HyperFrames can set it to any time (`tl.time(9.3)`) and the page shows
exactly what should be on screen at 9.3 seconds. That is what makes it seekable, which is what makes it
filmable. You never call `.play()`.

Scenes are full-screen `<div>`s stacked on top of each other; the timeline fades the current one in and
the previous one out. Anchoring start times to named constants (`const S2 = 3.4`) means moving one scene
shifts everything after it, so the film stays editable.

## The two layers: picture, then sound

The video renders **silent**. Sound is a completely separate layer you build afterward and mux on. This
is deliberate: you'll re-roll the sound mix many times, and you never want to re-render the (slow) video
to change a click.

Sound is a **data file**, not hand-placed clips. You write a list of cues:

```python
CUES = [
    (0.15, 'thump',  -7),      # (time_in_seconds, which_sound, volume_dB)
    (3.80, 'click',   0),
    (9.30, 'boom',    0),
]
```

`build_audio_kit.py` reads each cue, grabs that sound from `sfx/`, places it at that time, mixes them
into one `master.wav`, and ffmpeg lays it over the video. Change a number, re-run, done in a second.

Every sound in `sfx/` is **synthesized from math** by `make_kit.py` (a "pop" is a pitched sine that
glides down; a "boom" is a deep sub plus a noise burst). That's why the kit is original and free to
reuse, and why you can invent new sounds by editing recipes instead of hunting for samples.

## The pipeline, start to finish

```
   your edits            HyperFrames            ffmpeg                 ffmpeg
  index.html   ─render→  frames (PNGs)  ─encode→  raw.mp4  ─re-encode→  video.mp4 (silent)
                                                                              │
  build_audio_kit.py ──────────────────────────────────────→ master.wav      │ mux
                                                                              ▼
                                                                    video-sound.mp4
```

`scripts/render.sh` runs that entire chain for you. The one non-obvious step is the **re-encode**:
HyperFrames' MP4 has very few keyframes (it's optimized for size), which makes some players show a
frozen frame. Re-encoding with a keyframe every second fixes seeking and playback. `render.sh` always
does it; if you run commands by hand, don't skip it.

## What you actually edit

- **`index.html`** — your scenes, styles, and the timeline. This is 95% of your work.
- **The `:root` CSS variables** at the top — your colours and fonts. Change six lines, change the whole look.
- **`CUES` in `build_audio_kit.py`** — your sound, once the picture is right.

That's the model. Now go build one: [`TUTORIAL.md`](TUTORIAL.md).
