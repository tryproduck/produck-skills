# Taste Principles and Rubric

Taste is not decoration. Taste is the ability to make the intended thing feel obvious, trustworthy, and worth acting on.

## Research anchors

- [Nielsen Norman Group on visual hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) defines it as organizing design elements so the eye consumes them in order of intended importance. It highlights scale, color/contrast, spacing, and grouping as practical hierarchy levers.
- [NN/g's visual-design principles](https://www.nngroup.com/articles/principles-visual-design/) emphasize scale, hierarchy, balance, contrast, and Gestalt as usability tools, not just aesthetics.
- [NN/g's good visual design guidance](https://www.nngroup.com/articles/good-visual-design/) recommends alignment to a grid, clear type hierarchy, intentional color, and consistency.
- [Stanford Web Credibility guidelines](https://credibility.stanford.edu/guidelines/) found that visual design, layout, typography, and consistency strongly influence perceived credibility; its public guidelines explicitly recommend professional, purpose-appropriate design and useful, easy-to-use sites.

## Category-first taste principles

### 1. Build around one sharp category idea

The page should communicate one memorable thesis, not a list of features. Name the category in language that feels inevitable, infrastructural, and slightly provocative.

Useful patterns:

- `X layer for Y`
- `making A measurable`
- `turning subjective B into usable infrastructure`

If the phrase cannot sit above the hero as the page's thesis, it is probably too generic.

### 2. Lead with worldview before mechanics

Open with the market shift or tension, then state the scarce resource, then explain why the product exists. Do not start with dashboards, workflows, or feature bullets.

Good rhythm:

```text
Creation is cheap. Judgment is scarce.
The challenge is not generating more. It is knowing what deserves to exist.
We make subjective quality measurable.
```

### 3. Use short, declarative copy

Prefer high-conviction sentences. Cut generic SaaS phrasing. Avoid `10x`, `seamless`, `AI-powered`, `supercharge`, vague productivity claims, and inflated adjectives unless the page proves them.

### 4. Make the visual system embody the thesis

If the product is about judgment, the page itself must feel judged, edited, and restrained. Use fewer elements and make each one intentional. Decorative complexity must reinforce the concept or leave the page.

### 5. Avoid default AI aesthetics

Do not default to neon blobs, purple-blue gradients, robots, chatbot visuals, fake dashboards, sparkles, or floating checkmarks. Use them only when they are the product's actual domain language.

### 6. Use domain artifacts instead of generic UI

Show real-feeling artifacts from the product's judgment domain. For design and taste products, useful artifacts include interfaces, layouts, brand systems, typography, product shots, charts, visual comparisons, and rejected/accepted examples. The goal is to make the scope of judgment felt without explaining every feature.

### 7. Make motion bespoke, not templated

Use motion to express the thesis, not to decorate. Prefer one or two memorable custom interactions over many generic animations.

Strong patterns:

- Hover or image trails.
- Orbiting artifact systems.
- Subtle pointer-reactive layouts.
- Scroll-driven editorial reveals.
- Restrained canvas or WebGL moments.

Motion should feel precise, quiet, and intentional.

### 8. Treat recruiting, research, and content as brand proof

A serious company can make hiring, research, essays, and lab notes part of the core site. This signals depth, taste, and category ownership. Do not bury worldview content in a generic blog page when it can strengthen the main brand experience.

### 9. Make infrastructure culturally important

Infrastructure pages often feel dry. Raise the stakes. Explain what changes in the world if this infrastructure exists, and connect technical work to a bigger cultural or creative shift.

### 10. Use austerity as a premium signal

High-end design often comes from restraint, not density. Black/white, strong typography, whitespace, and disciplined hierarchy can feel more premium than gradients and cards. If using color, use it sparingly and purposefully.

### 11. Let the page feel like a manifesto

A strong early-stage site does not need to explain every workflow. It can create belief first, then route serious users to contact, careers, research, or a focused product path. Mystery is useful only when the thesis is sharp.

### 12. Keep animated typography accessible

Letter-split text can look premium but often hurts accessibility. Add proper accessible labels, hide decorative spans with `aria-hidden="true"`, and do not expose internal decorative text in the accessibility tree.

### 13. Pick the stack for the signature interaction

Webflow or Framer is fine for the marketing shell. Add bespoke custom code for the one or two signature interactions. Use canvas or WebGL only where it adds brand value. Use Lottie for lightweight decorative motion, not the signature feel. Keep real product surfaces separate when needed.

### 14. Copy conceptually, not literally

Good references teach category-first positioning, severe editorial typography, sparse copy, domain artifact collage, one memorable interactive hero, research/lab worldview, recruiting as proof, and a bespoke motion layer on top of a simple site.

### 15. Do not copy blindly

Do not copy another site's exact black/white style unless it matches the thesis. Do not overuse per-letter animation. Do not make product too vague if the funnel requires self-serve conversion. Do not add WebGL unless it expresses a real idea. Do not prioritize cool over semantic clarity.

## The taste rubric

Score each dimension from 1 to 5.

| Dimension | 1 | 3 | 5 |
| --- | --- | --- | --- |
| Category idea | Feature list or vague platform language | A promise exists but no memorable category | One sharp thesis frames the entire page |
| Worldview | Starts with mechanics | Mentions a market tension later | Opens with the shift, scarce resource, and reason to exist |
| Hierarchy | Everything competes | Some order, but weak emphasis | The eye knows what to read first, second, third |
| Clarity | Vague promise | Understandable after reading | Value is obvious in five seconds |
| Trust | Unsupported claims | Some proof, buried or generic | Proof is specific, early, and credible |
| Visual rhythm | Crowded or randomly spaced | Mostly consistent | Spacing creates calm, scan-first sections |
| CTA gravity | CTA hidden or one of many | CTA visible but not dominant | One next step is unmistakable |
| Domain specificity | Generic SaaS UI and icons | Some relevant examples | Artifacts feel native to the product's judgment domain |
| Consistency | One-off styles everywhere | Mostly coherent | Tokens/components feel like one system |
| Motion restraint | Generic animation or noise | Motion is tasteful but ornamental | Motion expresses the thesis and respects reduced motion |
| Accessibility | Visual effect leaks into semantics | Mostly usable | Semantic, readable, keyboard-safe, and screen-reader clean |
| Mobile scanability | Requires pinching or rereading | Works with friction | Reads cleanly in thumb-scroll chunks |

## High-leverage fixes

### 1. Write the category sentence first

Before touching CSS, write one sentence that could become the hero eyebrow or first line. If it sounds like any SaaS company could say it, rewrite it.

### 2. Replace feature inventory with a belief sequence

Use this order for frontier, developer, design, and infrastructure products:

```text
market shift → scarce resource → category idea → product reason → proof/action
```

### 3. Convert paragraphs into decision units

Visitors scan before they read. Dense text blocks should become cards, numbered steps, comparison rows, outcome bullets, or proof snippets.

### 4. Use spacing as meaning

Spacing should communicate relationships. Tight spacing means items belong together. Wide spacing means a new idea begins. Equal spacing across repeated cards means equal rank.

### 5. Remove false hierarchy

False hierarchy happens when decorative elements are louder than decisions. Remove or quiet random badges, too many accent colors, equal-weight CTAs, heavy borders around low-priority content, icons without meaning, and backgrounds that fight text.

### 6. Increase trust density without clutter

Good proof is specific and early. Never fabricate proof. If proof is unavailable, improve credibility through clarity, polish, transparent limitations, research notes, or recruiting seriousness.
