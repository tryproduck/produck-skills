# Website Improvement Loop

Use this loop when applying the taste skill to a real site.

## 1. Baseline capture

Run the site locally or open the deployed URL. Capture screenshots at the same viewport sizes you will use after editing.

```bash
npx -y chrome-devtools-axi open <url>
npx -y chrome-devtools-axi resize 1440 1100
npx -y chrome-devtools-axi screenshot artifacts/before-desktop.png
npx -y chrome-devtools-axi resize 390 844
npx -y chrome-devtools-axi screenshot artifacts/before-mobile.png
```

## 2. Visual diagnosis

Write a compact diagnosis before editing:

```markdown
Taste diagnosis:
- Hierarchy: [score]/5 — [evidence]
- Clarity: [score]/5 — [evidence]
- Trust: [score]/5 — [evidence]
- Rhythm: [score]/5 — [evidence]
- CTA gravity: [score]/5 — [evidence]
Top fixes: [1], [2], [3]
```

## 3. One coherent pass

Apply one design thesis. Do not mix multiple visual concepts.

Recommended order:

1. Set layout shell and max-width.
2. Set type scale.
3. Rewrite hero for outcome clarity.
4. Promote proof.
5. Rebuild feature sections into scan-first units.
6. Align CTA treatment across the page.
7. Add a single premium interaction layer if the design thesis calls for it: WebGL/Three.js hero, kinetic text, cursor-reactive cards, or Higgsfield-generated visual assets.
8. Remove weak decorations.

## 4. Immersive verification

If you added WebGL, Three.js, animation, or generated media, verify concrete runtime signals before screenshotting:

```bash
npx -y chrome-devtools-axi eval "() => ({ canvases: document.querySelectorAll('canvas').length, reduceMotion: matchMedia('(prefers-reduced-motion: reduce)').matches })"
```

Also check the page still communicates if scripts fail or motion is reduced.

## 5. Screenshot verification

Capture after screenshots at the same viewport.

```bash
npx -y chrome-devtools-axi resize 1440 1100
npx -y chrome-devtools-axi screenshot artifacts/after-desktop.png
```

Compare before/after at thumbnail size and at full size.

The result passes only if:

- The after page has a stronger focal point.
- The primary CTA is easier to find.
- The page communicates more trust without more clutter.
- The design system feels more consistent.
- No unsupported product claims were introduced.

## 6. PR handoff

In the PR body or README, include:

- Before screenshot.
- After screenshot.
- Three bullets explaining what changed.
- Any known limitations or follow-up ideas.
