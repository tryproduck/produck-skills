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

## 2. Category and visual diagnosis

Write a compact diagnosis before editing:

```markdown
Category thesis: [one sharp phrase]
Worldview sequence: [market shift] → [scarce resource] → [why the product exists]
Taste diagnosis:
- Category idea: [score]/5 — [evidence]
- Worldview: [score]/5 — [evidence]
- Hierarchy: [score]/5 — [evidence]
- Clarity: [score]/5 — [evidence]
- Trust: [score]/5 — [evidence]
- Rhythm: [score]/5 — [evidence]
- CTA gravity: [score]/5 — [evidence]
- Domain specificity: [score]/5 — [evidence]
Top fixes: [1], [2], [3]
```

Do not edit until the category thesis is sharp enough to guide design decisions.

## 3. One coherent pass

Apply one design thesis. Do not mix multiple visual concepts.

Recommended order:

1. Replace feature-list positioning with a category thesis.
2. Rewrite the hero to lead with worldview before product mechanics.
3. Set layout shell and max-width.
4. Set type scale and spacing rhythm.
5. Replace generic dashboards with domain artifacts.
6. Promote proof, research, lab notes, or recruiting seriousness.
7. Rebuild feature sections into scan-first decision units.
8. Align CTA treatment across the page.
9. Add one signature interaction only if the design thesis calls for it.
10. Remove weak decorations and default AI aesthetics.

## 4. Motion and accessibility verification

If you added canvas, WebGL, animation, generated media, or decorative typography, verify concrete runtime signals before screenshotting:

```bash
npx -y chrome-devtools-axi eval "() => ({ canvases: document.querySelectorAll('canvas').length, reduceMotion: matchMedia('(prefers-reduced-motion: reduce)').matches, decorativeText: [...document.querySelectorAll('[aria-hidden=true]')].length })"
```

Also check the page still communicates if scripts fail or motion is reduced. Decorative animation must not expose internal split-letter text to screen readers.

## 5. Screenshot verification

Capture after screenshots at the same viewport.

```bash
npx -y chrome-devtools-axi resize 1440 1100
npx -y chrome-devtools-axi screenshot artifacts/after-desktop.png
```

Compare before/after at thumbnail size and at full size.

The result passes only if:

- The after page has a stronger category idea.
- The after page opens with worldview before mechanics.
- The after page has a stronger focal point.
- The primary CTA is easier to find.
- Domain artifacts replace generic UI where possible.
- The page communicates more trust without more clutter.
- The design system feels more consistent.
- No unsupported product claims were introduced.

## 6. PR handoff

In the PR body or README, include:

- Before/after screenshot or a single comparison image.
- Three bullets explaining what changed.
- Any known limitations or follow-up ideas.
