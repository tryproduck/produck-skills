---
name: site-audit
description: Use when auditing a website (or a batch of them) for real bugs, UI/design issues, and copy errors — "audit this site", "find bugs on <url>", "QA this website", "roast this landing page", or preparing element-level feedback to record with the Produck extension. Spawns one cost-efficient browser agent per site, verifies every claim with screenshots, and compiles a per-site feedback map with exact on-page locations, root causes, and ready-to-say feedback lines.
license: Apache-2.0
metadata:
  author: xander
  version: "1.0.0"
---

# Site Audit — bug & design QA fleet

**Purpose:** given one or more URLs, produce feedback that is ready to deliver — each finding
locatable in seconds (quoted nearby on-page text), explained with its root cause, and phrased as a
line the user can say or type while recording feedback (e.g. with the
[Produck](https://tryproduck.com) Chrome extension).

This is the **surface discovery layer**. Its output (5–15 findings per site) is the input to the
sibling skill **`produck-annotate`**, which reproduces each finding live and turns it into a
circle-this/type-that annotation walkthrough. Run `site-audit` first, `produck-annotate` after.

## Inputs

- **URLs** — one or many. Normalize first: strip trailing `%C2%A0`, `-`, whitespace, and tracking
  params; upgrade `http` → `https`.
- **Mode** — `standard` (default) or `deep` (only when the user explicitly asks for a
  second/deeper/stress round).
- **Focus** (optional) — "UI only", "bugs only", etc. Fold into the agent prompt's WHAT TO LOOK FOR
  section.

## Cost policy (hard rules)

1. Every audit agent runs on a fast, cost-efficient model (e.g. `model: "sonnet"` on the Agent
   tool). Reserve the top-tier model for planning and synthesis only — never for the browsing agents.
2. One agent per site, one pass. Never auto-launch a second round; `deep` mode only on explicit
   request.
3. Launch ALL site agents in a single message (parallel, background). Don't babysit; relay a 1–2
   line highlight as each completes, compile at the end.
4. Cap: agents aim for 5–15 real findings. If the user says a couple of good pieces is enough, stop
   running fleets — the standard pass already over-delivers; stop any in-flight agents.

## Workflow

### 1. Prepare
- Normalize URLs. Derive a short slug per site (e.g. `peerpush`).
- Create a screenshots dir per site: `<scratch-or-temp-dir>/<slug>/`.

### 2. Launch (one message, all sites)
For each site, spawn a general-purpose agent on the cheap model, in the background, with the prompt
from [`references/audit-prompt.md`](references/audit-prompt.md) — fill in `{URL}`, `{SLUG}`,
`{SCREENSHOT_DIR}`, and any focus/site-type hints (e.g. "if it's a playable game, play a round";
"site may be in French — report in English, quote French text"; "GitHub Pages site — watch for
/subpath 404s").

For `deep` mode use [`references/deep-prompt.md`](references/deep-prompt.md) instead — it REQUIRES a
`{KNOWN_ISSUES}` list (titles of prior findings) so the agent doesn't re-report round-1 items.

### 3. Relay as they land
One or two sentences per completed site in chat: the single best finding + whether sign-in gates the
core product. No full dumps mid-run.

### 4. Compile
Write ONE map file: `site-audits/feedback-map-YYYY-MM-DD.md` (create the dir in the working
directory, or wherever the user keeps audit output; if the file exists from an earlier run today,
append a `-2` suffix). Per site, include every finding as:

- `**[severity/type] Title**` → Where (URL + section + quoted 3–6 words of nearby text) → *Say:* the
  feedback line.

End the file with: cross-site patterns, and a "needs sign-in" list.

### 5. Report in chat
Per site, the top 3–5 findings, each as: **how to find it yourself** (open X, scroll to Y, look at
Z / resize to phone width) + **two sentences of context** (what's wrong + the root cause underneath).
This reproduce-it-yourself voice is the deliverable — not one-line bullets, not a wall of every
nitpick. Point at the map file for the rest. If the user wants to act on the findings with the
Produck extension, offer to run **`produck-annotate`** on the map.

## Non-negotiable agent rules (bake into every prompt)

- Normal-user request rates only. No flooding, no load testing. "Stress" = edge inputs and UI
  states, never traffic.
- No security payloads (no script injection, no SQLi strings). Long strings, unicode/emoji, extreme
  numbers, and whitespace are the edge inputs.
- Never create accounts, never submit forms that send email/signups. Poke client-side validation
  with clearly-invalid input only. If the core product is login-walled, flag "requires sign-in" and
  move on.
- Demo flows that trigger real backend work: run at most twice.
- Every claim must be observed in a screenshot or the HTML — agents must Read their screenshots, not
  guess from the DOM alone.

## Known false-positive traps (put in prompts, check before believing findings)

- **rAF throttling**: scroll/animation lag and "stuck reveals" in backgrounded automation windows
  are artifacts. Judge animation only with the window active; be conservative on scroll-timing
  claims.
- **Clipboard**: copy buttons "failing" in unfocused documents is a browser permission artifact, not
  a site bug.
- **Rate limiters**: a site 429ing its own assets after several page views IS a real finding, but
  verify it once on a cold visit before reporting — it may not reproduce for a first-time visitor.
- **curl vs browser**: an asset that 200s via curl can still be blocked in-browser by CSP — check
  `naturalWidth`/console, and report the CSP as the root cause.

## What reliably turns up gold (prioritize in prompts)

Cross-site patterns from past runs — the highest-hit-rate checks:

1. **Share metadata**: og:image 404/relative/missing, favicon 404 — broken on roughly half of indie
   sites.
2. **Mobile nav**: links that vanish below a breakpoint with no hamburger; CSS self-overrides.
3. **Self-contradicting numbers**: template/game/plan counts, prices, step totals differing between
   pages (and vs JSON-LD).
4. **Silent self-inflicted wounds**: CSP blocking the site's own assets/features, rate-limited own
   JS — clean console, dead feature.
5. **The conversion cliff**: polish collapsing exactly where the visitor acts (unbranded waitlist
   forms, off-brand onboarding/auth pages).
6. **White-on-white / dark-on-dark text**, clipped/truncated copy mid-word, buttons overflowing
   containers.
7. **Template leftovers**: lorem ipsum, "finalise with legal counsel", internal jargon (library
   names) in user-facing copy.

## Browser tooling quickstart (for the agents)

The prompts assume the [`agent-browser`](https://github.com/vercel-labs/agent-browser) CLI (v0.27+).
`agent-browser skills get core` prints the usage guide. Key commands: `open <url>`, `snapshot`
(a11y tree with @refs), `click @ref`, `fill @ref <text>`, `press <key>`, `scroll down <px>`,
`screenshot <path>`, and `--session <name>` for isolation (MANDATORY — parallel agents collide
otherwise). Set the mobile viewport via the CLI's viewport/resize option (check `--help`). Any
equivalent browser automation (Playwright MCP, etc.) works if you adapt the prompt's METHOD section
— keep the screenshot-and-Read discipline either way.
