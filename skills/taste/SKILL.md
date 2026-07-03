---
name: taste
description: Use when improving the visual taste, polish, trust, and conversion clarity of a website or product UI. Runs a visual hierarchy audit, applies a decisive design pass, and verifies the result with screenshots rather than subjective vibes.
license: Apache-2.0
metadata:
  author: produck
  version: "1.0.0"
---

# Taste — Website Visual Improvement

**Purpose:** Upgrade a website from merely functional to visibly credible, high-intent, and conversion-ready in one focused pass.

This skill is for agents asked to "make this look better," "polish the site," "improve the landing page," "make it feel premium," or "fix the design." Do not make random decorative changes. Taste is a system: hierarchy, restraint, alignment, rhythm, contrast, proof, and visual verification.

> Supporting files:
> - [`references/taste-principles.md`](references/taste-principles.md) — research-backed principles and the taste rubric.
> - [`references/website-improvement-loop.md`](references/website-improvement-loop.md) — the step-by-step browser screenshot loop.
> - [`references/benchmark-notes.md`](references/benchmark-notes.md) — one-shot before/after benchmark notes.
> - [`references/immersive-landing-pages.md`](references/immersive-landing-pages.md) — Taste Labs-inspired WebGL, Three.js, animation, and Higgsfield MCP patterns.

---

## 1. Outcome

A successful taste pass makes the page easier to understand before it makes the page prettier.

The finished page should answer these questions within five seconds:

1. **What is this?** The core promise is visible and specific.
2. **Why should I care?** The page leads with user outcomes, not feature inventory.
3. **What should I do next?** One primary CTA is visually dominant.
4. **Why should I trust it?** Proof appears early enough to reduce hesitation.
5. **Where should my eye go?** The layout has an obvious reading order.

---

## 2. Taste rules for agents

### 2.1 Decide before decorating

Before editing CSS, write a one-line design thesis:

```markdown
Design thesis: This page should feel [adjective], because [audience] needs to believe [trust claim] before taking [primary action].
```

Then map the page to a sequence:

```markdown
Sequence: promise → proof → mechanism → objections → action
```

If the current page lacks a sequence, fix structure before styling.

### 2.2 Create hierarchy with restraint

Use three hierarchy levers first:

1. **Scale:** one dominant headline, clear section titles, smaller supporting text.
2. **Spacing:** generous section rhythm, tight grouping inside components.
3. **Contrast:** one strong CTA color or treatment, muted secondary content.

Avoid using many colors, gradients, font weights, or shadows to compensate for weak structure.

### 2.3 Make the page feel intentional

A tasteful UI looks like every repeated decision came from the same system.

Use:

- One page max-width system.
- One radius family.
- One shadow language.
- One CTA treatment.
- One card border/background treatment.
- One spacing rhythm, preferably based on 4px or 8px increments.
- Two to three type sizes per section, not a new size for every line.

### 2.4 Use motion as a product surface

Premium sites like Taste Labs do not add animation as confetti. They use motion to make the product thesis tactile: layered depth, cursor response, scroll choreography, and crisp editorial type.

Use immersive treatment when the brand promise benefits from it:

- **WebGL / Three.js:** Use one hero-stage canvas for depth, perspective, product metaphor, or spatial proof. Keep DOM text and CTAs outside the canvas.
- **Animation:** Use GSAP/Framer/CSS motion for entrance, hover, and scroll states that reinforce reading order. Avoid endless unrelated movement.
- **Higgsfield MCP:** When available, generate or restyle premium visual assets for hero cards, texture plates, storyboard frames, and before/after creative directions. Commit generated assets only when license and repo policy allow it.
- **Fallbacks:** Always include static, mobile, and `prefers-reduced-motion` paths. A beautiful page that drops frames is not tasteful.

See `references/immersive-landing-pages.md` before adding WebGL or generated media.

### 2.5 Upgrade credibility early

Add or elevate proof above the first long explanation:

- Customer logos, user count, revenue/time saved, testimonial, case study metric, security/compliance note, founder/team credibility, or recognizable integration.
- If no proof exists, add a sober proof placeholder only when the product already claims it elsewhere. Do not invent metrics.

### 2.6 Improve copy only when it improves clarity

Taste includes words. Rewrite vague headings into outcome-led promises.

Bad:

```text
All-in-one platform for your workflow
```

Better:

```text
Turn user feedback into shipped product fixes in one sprint
```

Keep copy direct. Avoid inflated adjectives like revolutionary, seamless, effortless, next-generation, cutting-edge, robust, or powerful unless backed by evidence.

---

## 3. One-shot workflow

### Step 1 — Capture the baseline

Use the browser to capture screenshots before editing:

```bash
npx -y chrome-devtools-axi open http://localhost:3000
npx -y chrome-devtools-axi resize 1440 1100
npx -y chrome-devtools-axi screenshot /tmp/before.png
```

Also capture mobile if the task is responsive:

```bash
npx -y chrome-devtools-axi resize 390 844
npx -y chrome-devtools-axi screenshot /tmp/before-mobile.png
```

### Step 2 — Score the page

Use the taste rubric from `references/taste-principles.md`.

Score 1–5:

- Hierarchy
- Clarity
- Trust
- Visual rhythm
- CTA gravity
- Consistency
- Mobile scanability

Write the top three failures. Do not edit yet.

### Step 3 — Apply the smallest complete design system

Make one coherent pass:

1. Establish tokens or reuse existing tokens.
2. Redesign the hero first.
3. Move proof above dense explanation.
4. Convert feature lists into scan-first cards or rows.
5. Use one visual motif repeatedly.
6. If the page needs a premium feel, add one immersive layer: WebGL/Three.js hero, kinetic typography, cursor-reactive cards, or Higgsfield-generated art direction.
7. Remove decorative elements that do not guide attention.
8. Keep page weight and accessibility in view.

### Step 4 — Verify visually

Re-run screenshots and inspect them side-by-side:

```bash
npx -y chrome-devtools-axi screenshot /tmp/after.png
```

The after screenshot must show at least three visible improvements from the baseline:

- The headline is the strongest element.
- The primary CTA is obvious.
- Content groups are separated by spacing or containers.
- Trust/proof is visible without hunting.
- The page feels less noisy at thumbnail size.

### Step 5 — Do not ship until the page wins at thumbnail size

Open before and after screenshots as thumbnails. If the improved page does not have a clearer reading order when small, keep iterating. Good taste survives zooming out.

---

## 4. Agent guardrails

Do not:

- Add generic gradients, blobs, glassmorphism, fake dashboards, or stock emojis by default.
- Invent customer logos, testimonials, metrics, security claims, or press quotes.
- Change product facts to make the design easier.
- Hide real information behind vague marketing copy.
- Use visual novelty where clarity is missing.
- Ship without screenshots.
- Add WebGL, Three.js, video, or AI-generated visuals without a static fallback.
- Let animation obscure the headline, CTA, or proof.

Do:

- Preserve existing brand tokens unless they are demonstrably harming hierarchy.
- Prefer fewer stronger sections over many weak sections.
- Make one action primary and all others visibly secondary.
- Use real product UI, real customer language, or real workflow screenshots when available.
- Keep accessibility: readable contrast, focus states, semantic headings, tap targets.
- Pause or simplify animation on mobile, reduced motion, idle tabs, and weak connections.

---

## 5. PR checklist

Before opening a PR:

- [ ] Baseline screenshot captured.
- [ ] After screenshot captured at the same viewport.
- [ ] Taste rubric scores improved.
- [ ] No fake proof or unsupported claim added.
- [ ] No unrelated UI was redesigned.
- [ ] Mobile still scans correctly, if mobile is in scope.
- [ ] The PR includes screenshots or a link to screenshots.
