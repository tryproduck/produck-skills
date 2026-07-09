# Step 3 — Build your first demo video

This is a hands-on walkthrough. By the end you'll have a rendered, sound-designed demo video for your
own product. Do it in order the first time; you can skip around once you know the shape.

Assumes you finished [Step 1 (setup)](SETUP.md) and skimmed [Step 2 (how it works)](HOW-IT-WORKS.md).

---

## 1. Render the example, so you have a baseline

```bash
./scripts/render.sh example --sound
open example/out/video-sound.mp4        # Linux: xdg-open
```

You'll get an ~11.5s film with four scenes: an intro, a flood of user bubbles that implode
and burst, a product window with a camera push and a counter climbing 0→60, and an explosion endcard.
This is your reference. Every change you make from here, you re-render and compare.

Open `example/index.html` in your editor and read it top to bottom once. It's heavily commented and
short. Notice three regions:
- the **`:root` block** (colours + fonts),
- the **`<body>`** (the four scene `<div>`s),
- the **`<script>`** (the paused timeline that animates them).

## 2. Make your own project

Copy the example. Never edit the example itself, so you always have a working reference.

```bash
cp -r example my-demo
cd my-demo
```

Render it to confirm the copy works, then we start changing it:

```bash
../scripts/render.sh . 
open out/video.mp4
```

## 3. Re-skin the brand (2 minutes, biggest visual payoff)

At the top of `my-demo/index.html`, find the `:root` block. Change these to your brand:

```css
:root {
  --canvas:#FFFFFF;      /* page background */
  --panel:#F5F1E8;       /* cards / windows */
  --ink:#0E0E0E;         /* text + borders (near-black, not pure #000) */
  --accent:#FF7A1A;      /* YOUR ONE brand colour — this is 90% of the identity */
  --accent-2:#E85D00;    /* a darker shade of it */
  /* ...fonts below... */
}
```

Then change the product name in two places: the `.mark` glyph and `#wordmark` text in the intro scene,
and `yourproduct.app` in the window title bar. Re-render:

```bash
../scripts/render.sh .
open out/video.mp4
```

That's the whole re-skin. The rules behind *why* one accent and near-black look premium are in
[`BRANDING.md`](BRANDING.md). The golden rule: **one accent colour, one focal point per scene.**

## 4. Tell your product's story

The example ships with **generic placeholder copy** on purpose (a flood of items, a surface where
sources connect and a number climbs, a payoff). It is there to show the techniques, not to hand you a
story. Your product has its own. Write yours as one line first, then map it to scenes. Some patterns:

- **Problem → product → payoff** (the safe default)
- **Before (messy) → your product → after (clean)**
- **A flood of inputs → your product turns them into one output**
- **A short tour of the two or three features people care about**

Now edit the scenes to match. Each scene is a `<div class="scene">` in the body plus a block of `tl.*`
calls in the script, anchored to a named start time (`S_INTRO`, `S_FLOOD`, `S_SURF`, `S_END`). To change
what a scene *says*, edit its HTML. To change *when* or *how* it animates, edit its `tl` block.

The window scene (`#surface`) is the one to make yours first: replace the source chips and the
"sources connected" label with real things from your product. Keep the retro-OS window chrome, it reads
as real software.

## 5. Add or change a camera move

The camera is just `scale` + `x`/`y` on a scene element. Here's a push-in on your window:

```js
// after your window has flown in, push into it
tl.to("#win", { scale: 1.28, x: 180, y: 60, duration: 0.9, overwrite: "auto" }, S_SURF + 2.1);
```

Increase `scale` to push harder; change `x`/`y` to aim at the part you want to fill the frame. Add a
second, slower push later in the same scene for energy. The measured dolly and follow-cam variants (for
tall content or a moving element) are in [`ARCHITECTURE.md`](ARCHITECTURE.md#camera-the-signature-move).

Re-render after each change and eyeball a frame:

```bash
../scripts/render.sh .
ffmpeg -ss 7.0 -i out/video.mp4 -frames:v 1 /tmp/frame.png && open /tmp/frame.png
```

Extracting a single frame at a specific time is the fastest way to check a beat without watching the
whole thing.

## 6. Pull in more set-pieces (optional)

Everything in the example is reusable, and there's more in the reference. Want a "context accumulates"
web where lines draw into a growing hub? A contributors wall mixing real faces and identicons? A GitHub
release mockup? Each one has copy-paste-ready code in
[`ARCHITECTURE.md`](ARCHITECTURE.md). Add one scene at a time, re-render, keep what works.

If you want real photos of people (for testimonial bubbles or a contributors wall), generate a 2×2 grid
of faces with any image model, crop into four squares, and drop them into circular bubbles. The recipe
is in ARCHITECTURE.md under "People as circular avatars."

## 7. Design the sound (do this last, once the picture is locked)

Open `../templates/build_audio_kit.py` and find the `CUES` list. Each row is
`(time_in_seconds, sound, volume_dB, optional_pitch)`. Match a sound to each animation beat using the
rule **pick the sound by how the thing moves**:

| Your animation | Use |
|---|---|
| something pops in | `pop` (vary the pitch on repeats) |
| a click | `click` |
| a panel flies in / scene changes | `whoosh` |
| things converge to the center | `wash` |
| a counter climbs | `coin` (ascending pitch: 0, 2, 4, 7...) |
| something is saved / goes live | `confirm` (reuse it everywhere) |
| the explosion | `boom` |

Time each cue to the exact frame the animation lands (use the frame-extraction trick above to find the
time). Then build and mux:

```bash
../scripts/render.sh . --sound
open out/video-sound.mp4
```

Edit the cue list, re-run, repeat. It's a second per iteration because only the audio rebuilds. The full
mixing rules (vary pitch, accent alternate hits so fast floods don't machine-gun, leave silent gaps, one
loud impact per few seconds) are in [`SOUND.md`](SOUND.md). Want a new sound that isn't in the kit? Add
a recipe to `make_kit.py` and re-run it.

## 8. Ship

You now have two files in `out/`: `video.mp4` (silent, good for a muted autoplay on a landing page or to
take into a video editor) and `video-sound.mp4` (the full experience for YouTube/social). Post the one
that fits the channel. Social feeds autoplay muted, so many people ship the silent cut there and the
sound cut on YouTube.

---

## The loop, in one line

**edit `index.html` → `render.sh .` → check a frame → repeat; then design the sound last.** That's the
whole job. Start small (get the intro and one real scene great), then add scenes one at a time.

Stuck on a specific effect? [`ARCHITECTURE.md`](ARCHITECTURE.md) has the code for every set-piece in the
example and several that aren't. Stuck on sound? [`SOUND.md`](SOUND.md). Want it to look more premium?
[`BRANDING.md`](BRANDING.md).
