# Immersive Landing Pages

Use this when the desired page should feel closer to a high-end creative technology site than a standard SaaS template. Taste Labs is the reference pattern: dark editorial restraint, centered brand confidence, a large tactile hero object, layered cards in perspective, kinetic typography, and motion that makes the product thesis feel spatial.

## Taste Labs reference traits

Observed from `https://tastelabs.com/` with browser screenshots and DOM/script inspection:

- Dark stage with minimal chrome and a quiet nav.
- Huge negative space before the visual payload.
- One hero sculpture: layered cards arranged in 3D perspective around a luminous center.
- Editorial typography with tight letter spacing, high contrast, and short lines.
- GSAP, ScrollTrigger, Lenis, SplitText, and canvas-based sections for kinetic reading.
- A real canvas appears deeper in the page; hero scripts are loaded from external bundles.
- CTA is restrained but always findable.

## When WebGL is worth it

Use WebGL/Three.js only when it clarifies the brand or product metaphor:

- Spatial product: maps, infrastructure, agents, layers, workflows, networks.
- Premium proof: the company must feel technically exceptional.
- Interactive demo: cursor/scroll motion helps explain the mechanism.

Do not add WebGL just to avoid empty space. If the same concept works as a static SVG, start there.

## Three.js implementation bar

A tasteful Three.js layer has this structure:

1. DOM headline, copy, nav, and CTAs remain semantic HTML.
2. Canvas is decorative or explanatory, not the only source of information.
3. Renderer uses alpha, antialias, capped DPR, and clear resize cleanup.
4. Geometry is simple: planes, instanced shapes, particles, or one compressed GLB.
5. Motion is slow, cursor-reactive, and tied to the thesis.
6. Mobile and reduced-motion users get a static poster or CSS-only layout.
7. If WebGL fails, the page still reads correctly.

Recommended stack:

- Three.js or React Three Fiber for the scene.
- GSAP/ScrollTrigger or Framer Motion for timeline choreography.
- Lenis only when smooth scrolling materially improves the piece.
- CSS transforms/opacity for UI motion outside the canvas.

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
Premium dark editorial WebGL-style hero texture for [product/category]:
[layered visual metaphor], [material/lighting], [brand palette],
clear focal point, no logos, no readable fake brand names, no fake metrics.
```

After generation, verify rights, dimensions, contrast, and file weight. Prefer local optimized assets in the repo over hotlinking external generation URLs. If the MCP server is unavailable, document the intended prompt and build a procedural/static fallback.

## Screenshot verification checklist

- Hero has one unmistakable focal object.
- Text remains readable over or around the visual stage.
- CTA is visible without competing against the animation.
- Motion supports hierarchy: reveal, orbit, parallax, or hover feedback.
- Reduced-motion screenshot still looks intentional.
- The page wins at thumbnail size and does not look like a generic SaaS template.
