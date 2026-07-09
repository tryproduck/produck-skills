# Architecture — how the graphics actually work

This is the code-level teaching doc: the exact patterns behind every "how did they do that"
moment in a DemoStudio film. All of it is plain HTML + CSS + GSAP, seeked frame-by-frame by
HyperFrames and rendered to MP4. Nothing here needs a design tool.

## The one rule that makes it renderable

The entire video is **one paused GSAP timeline** that HyperFrames seeks to each frame's time:

```js
gsap.registerPlugin(MotionPathPlugin);
gsap.defaults({ ease: "power3.out", duration: 0.6 });
const tl = gsap.timeline({ paused: true });
window.__timelines = { main: tl };        // HyperFrames drives tl.time(frame / fps)
```

Because the renderer *seeks* rather than *plays*, two things must hold:

1. **Everything is scheduled by absolute time** — the last argument of every `tl.to/from/fromTo/set/call`
   is the start time in seconds. Anchor scene starts with named consts so the timeline is editable:
   ```js
   const S1 = 0, S2 = 3.4, S3 = 9.0, END = 15.0;   // move S2 and everything after shifts
   ```
2. **No non-determinism.** `Math.random()`, `Date.now()`, argless `new Date()` produce different values
   per frame and tear the render. Use a seeded PRNG for any jitter:
   ```js
   let _s = 1234; const mul = () => (_s = (_s * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
   const rnd = (a, b) => a + mul() * (b - a);
   ```

Scenes are **absolutely-positioned, full-frame `<div>`s** inside `#stage`, overlapping in the DOM. The
timeline fades the active one in and the previous one out. `#stage` and the root each carry a
`data-duration` attribute that must equal the total length.

---

## Text

**Typewriter caption** — split into per-character spans, reveal with a stagger, flip the final word to
the accent colour, add a blinking caret:
```js
el.innerHTML = [...text].map(c => `<span class="ch">${c === ' ' ? '&nbsp;' : c}</span>`).join('');
tl.from(el.querySelectorAll('.ch'), { opacity: 0, duration: 0.02, stagger: 0.03 }, S1);
tl.to(el.querySelector('.ch:last-child'), { color: 'var(--accent)' }, S1 + 0.9);
```

**Kinetic fly-in lines** (motion-blur rise):
```js
tl.from(".line", { opacity: 0, y: 52, filter: "blur(9px)", duration: 0.62, stagger: 0.22 }, S2);
```

**Count-up number** — set the text at each step, punch the scale:
```js
[0, 10, 30, 60].forEach((v, i) => {
  tl.call(() => num.textContent = v, null, S3 + i * 0.4);
  tl.fromTo(num, { scale: 1.28 }, { scale: 1, duration: 0.3 }, S3 + i * 0.4);
});
```
No em dashes in on-screen copy (reads as AI) — use periods and commas.

---

## People as circular avatars

Any square image becomes a clean bubble:
```css
.av { width: 60px; height: 60px; border-radius: 50%; overflow: hidden; }
.av img { width: 100%; height: 100%; object-fit: cover; }
```
Add a name and a **role / credibility pill** next to it (`Top 1%`, `$200/mo`, `Internal team`) — the
pill is what sells that these are real, weighted voices.

**Identicons** give the natural GitHub look where not everyone has a face — a deterministic 5×5
**symmetric** pixel grid, one colour, inset in a round bubble:
```js
function identicon(seed) {
  let s = seed * 2654435761 >>> 0;
  const nx = () => (s = (s * 1103515245 + 12345) >>> 0) / 4294967296;
  const hue = Math.floor(nx() * 360), cells = [];
  for (let y = 0; y < 5; y++) for (let x = 0; x < 3; x++) {          // left half + center
    if (nx() > 0.5) { cells.push([x, y]); if (x < 2) cells.push([4 - x, y]); }   // mirror
  }
  return { hue, cells };   // render as a 5x5 grid of divs, fill cells with hsl(hue,60%,55%)
}
```
Mix faces and identicons in a **natural cluster**, not strict 1:1 alternation.

---

## Floods & particles (the "wall of items" beat)

Scatter so it doesn't read as a grid, and clamp everything on screen:
```js
bubbles.forEach((b, i) => {
  const x = clamp(rnd(0, W) + (i % 2) * 40, 0, W - b.w);      // brick offset on x
  const y = clamp(rnd(0, H) + rnd(-20, 20), 0, H - b.h);      // jitter y
  gsap.set(b, { x, y });
  tl.from(b, { scale: 0, opacity: 0, ease: "back.out(2)", duration: 0.3 }, S1 + i * 0.05);
});
```
**Implode → click → burst:** one fast `power3.in` tween of every item to the exact frame centre +
shrink; a cursor click; then `tl.set` them at centre and explode outward on a ring:
```js
bubbles.forEach((b, i) => {
  const a = i / bubbles.length * Math.PI * 2, d = 520;
  tl.set(b, { x: CX, y: CY }, T);
  tl.to(b, { x: CX + Math.cos(a) * d, y: CY + Math.sin(a) * d, opacity: 0 }, T);
});
```

---

## Transitions

- **3D fly-in** (parent needs `perspective`, element `transform-style: preserve-3d`):
  ```js
  tl.fromTo(panel,
    { rotationY: -42, rotationX: 13, z: -680, x: 300, scale: 0.9, opacity: 0, filter: "blur(11px)" },
    { rotationY: 0, rotationX: 0, z: 0, x: 0, scale: 1, opacity: 1, filter: "blur(0px)" }, T);
  ```
- **Blur-out handoff:** `tl.to(sceneA, { scale: 1.1, filter: "blur(12px)", opacity: 0 }, T)`.
- **Edge-on flip** (swap content unseen): `to{rotationY:-90}` → `set{rotationY:90}` (swap here) → `to{rotationY:0}`.
- **HUD pill flip** (change a label cleanly): `to{scale:0.66,opacity:0.35}` → `call(setLabel)` →
  `fromTo({scale:0.66},{scale:1, immediateRender:false})`. `immediateRender:false` avoids the fromTo mirror bug.

---

## Camera (the signature move)

The "camera" is just `scale` + `x/y` on the scene/window element. That's the whole trick.

- **Push / pull:** `tl.to("#win", { scale: 1.3 }, T)` … `tl.to("#win", { scale: 1.0, overwrite: "auto" }, T2)`.
- **Dolly across a tall element** — MEASURE, don't guess, so it always frames cleanly:
  ```js
  const SCALE = 1.6;
  const yy = -(el.offsetTop + el.offsetHeight / 2 - win.offsetHeight / 2) * SCALE;
  tl.to("#win", { scale: SCALE, y: yy }, T);
  ```
- **Follow a moving element:** animate the window's `y` from framing the start to framing the destination
  over the *same span* the element flies — the camera tracks it.

More than one zoom per scene reads as "effective"; a single static zoom feels flat. Add a slow
continuous push (Ken-Burns) for energy.

---

## An element moves to a new home

The satisfying "your fix ships" beat — a button flies into a new slot and recolors:
```js
const MX = slotCenterX - btnCenterX, MY = slotCenterY - btnCenterY;   // measured
tl.to("#btn", { x: MX, y: MY, duration: 0.7 }, T);
tl.to("#btn", { filter: "blur(4px)", duration: 0.15, yoyo: true, repeat: 1 }, T);  // motion blur
tl.add(() => btn.classList.add("fixed"), T + 0.35);                    // recolor mid-flight
```
Leave a **dashed ghost** at the origin and pop a small **code-diff chip** next to it
(`variant="ghost" → "primary"`) so the move references *what* changed, not just floating motion.

---

## "Context accumulates" web

Each source card draws a line into a hub, and the hub grows as connections land:
```css
.link { stroke-dasharray: var(--len); stroke-dashoffset: var(--len); opacity: 0; }
```
```js
sources.forEach((src, i) => {
  tl.set(link[i], { opacity: 1 }, T + i * 0.2);
  tl.to(link[i], { strokeDashoffset: 0, duration: 0.4 }, T + i * 0.2);   // draw the line on
  tl.fromTo(badge[i], { x: srcX[i], y: srcY[i], opacity: 1 },
                        { x: hubX, y: hubY, opacity: 0, duration: 0.4 }, T + i * 0.2);  // +N flows in
  tl.to(hub, { scale: 1 + (i + 1) * 0.08 }, T + i * 0.2 + 0.3);          // hub grows a notch
});
```
Read: the more context connects, the bigger and richer the thing in the middle.

---

## Explosion endcard

Raise all burst layers above the value card, then reveal the card underneath:
```js
tl.fromTo("#flash", { opacity: 0 }, { opacity: 1, duration: 0.06, yoyo: true, repeat: 1 }, B);
tl.fromTo("#disc",  { scale: 0 }, { scale: 5, opacity: 0, duration: 0.5 }, B);
tl.fromTo("#shock", { scale: 0, borderWidth: 40 }, { scale: 4, borderWidth: 0, opacity: 0 }, B);
for (let i = 0; i < 22; i++) {                                            // shards on a ring
  const a = i / 22 * Math.PI * 2;
  tl.to(shard[i], { x: Math.cos(a) * 700, y: Math.sin(a) * 700, rotation: rnd(-180, 180), opacity: 0 }, B);
}
[[6,0],[-5,3],[4,-4],[-3,2],[0,0]].forEach(([x, y], i) =>               // screen shake
  tl.set("#stage", { x, y }, B + i * 0.03));
```
Keep it tight (~3s). Don't let the endcard dwell.

---

## Realistic SaaS / GitHub UI (pure HTML/CSS)

No screenshots, no design tool — build the chrome as divs + inline SVG icons: an app window (title bar
+ traffic-light dots), a GitHub-style top nav + repo subnav, PR list rows with the git-pull-request
icon, a Release page (Latest pill, "released this · just now", a "shipped" line + per-user
credit avatars, a contributors wall). Diffs tick green one-by-one:
```js
rows.forEach((r, i) => {
  tl.add(() => r.classList.add("done"), T + i * 0.15);
  tl.fromTo(r.querySelector(".check"), { scale: 0 }, { scale: 1, ease: "back.out(3)" }, T + i * 0.15);
});
```

---

## Gotchas (learned the hard way)

- **`translate(-50%,-50%)` + GSAP conflict** — GSAP owns `transform`. Center with `xPercent/yPercent`
  or flex, or bake the translate into a `fromTo`.
- **SVG `transform-origin`** is finicky — prefer `svgOrigin`/explicit, or animate `strokeDashoffset`.
- **Hidden-then-draw lines** must be set hidden at `t=0` (`tl.set(...,0)` + CSS `opacity:0`) or they flash.
- **Scope per-scene CSS** under the scene id to avoid collisions.
- **Re-encode every render** — HyperFrames writes only ~2 keyframes; players show a frozen still otherwise.
- **`overwrite:"auto"`** on tweens that retarget the same property (successive camera scales).
