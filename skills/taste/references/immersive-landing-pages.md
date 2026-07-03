# Immersive Landing Pages

Use this when the desired page should feel closer to a high-end creative technology site than a standard SaaS template. Immersive does not mean loud. It means the signature visual or motion layer makes the thesis tactile.

## Reference traits worth copying conceptually

Do copy:

- Category-first positioning.
- Severe editorial typography.
- Sparse, confident copy.
- Domain artifact collage.
- One memorable interactive hero.
- Research, lab, or company worldview.
- Recruiting as proof of mission.
- A bespoke motion layer on top of a simple semantic site.

Do not copy blindly:

- Exact black/white styling unless it fits the product thesis.
- Per-letter animation everywhere.
- Vague product language when the funnel needs self-serve clarity.
- WebGL that exists only to look cool.
- Visual mystery that weakens semantic clarity.

## When WebGL is worth it

Use WebGL or Three.js only when it clarifies the brand or product metaphor:

- Spatial product: maps, infrastructure, agents, layers, workflows, networks.
- Premium proof: the company must feel technically exceptional.
- Interactive demo: cursor or scroll motion helps explain the mechanism.

Do not add WebGL just to avoid empty space. If the same concept works as a static SVG, HTML artifact collage, or CSS transform system, start there.

## Signature interaction bar

A tasteful signature interaction has this structure:

1. DOM headline, copy, nav, and CTAs remain semantic HTML.
2. Motion reinforces the category thesis.
3. One memorable interaction beats many templated effects.
4. Canvas is decorative or explanatory, not the only source of information.
5. Movement is slow, cursor-reactive or scroll-reactive, and never competes with reading.
6. Mobile and reduced-motion users get a static poster or CSS-only layout.
7. If scripts fail, the page still reads correctly.

Recommended stack:

- Webflow or Framer for the marketing shell when speed matters.
- Bespoke custom code for the one or two signature interactions.
- Three.js or React Three Fiber for a scene with real spatial meaning.
- GSAP/ScrollTrigger or Framer Motion for timeline choreography.
- Lottie for lightweight decorative motion only.
- CSS transforms and opacity for UI motion outside a canvas.

## Performance guardrails

- Cap DPR to `Math.min(window.devicePixelRatio, 1.5)`.
- Lazy-load Three.js after the critical hero text paints when possible.
- Pause animation after idle or when the tab is hidden.
- Respect `prefers-reduced-motion: reduce`.
- Avoid animating React state on each frame. Use refs.
- Keep LCP as text or a static poster, not a late WebGL frame.
- Test screenshot, Lighthouse, mobile, and CPU-throttled behavior before shipping.

## Higgsfield MCP use

Use Higgsfield MCP for art direction, not unsupported claims. Good tasks:

- Generate a premium abstract hero plate matching the design thesis.
- Create texture cards, 3D-looking panels, or motion storyboard frames.
- Restyle a provided product screenshot into a polished marketing visual.
- Generate before/after creative directions for comparison in a PR.

Prompt pattern:

```text
Premium restrained editorial hero texture for [product/category]:
[domain artifact metaphor], [material/lighting], [brand palette],
clear focal point, no logos, no readable fake brand names, no fake metrics.
```

After generation, verify rights, dimensions, contrast, and file weight. Prefer local optimized assets in the repo over hotlinking external generation URLs. If the MCP server is unavailable, document the intended prompt and build a procedural/static fallback.

## Screenshot verification checklist

- Hero has one unmistakable focal object.
- Text remains readable over or around the visual stage.
- CTA is visible without competing against the animation.
- Motion supports hierarchy: reveal, orbit, parallax, hover feedback, or pointer response.
- Reduced-motion screenshot still looks intentional.
- The page wins at thumbnail size and does not look like a generic SaaS template.
