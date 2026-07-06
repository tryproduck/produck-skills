---
name: produck-annotate
description: Use when turning a list of known website findings (from site-audit, from the user's notes, or from a fresh pass) into a Produck-extension annotation walkthrough — the user wants to "go deeper" on findings, "reproduce these", "make this annotation-ready", "where do I circle / what do I type", or drops a site plus a findings list and wants to act on it with the Produck Chrome extension. Confirms every finding live, pins the exact element to circle, the numbered steps to trigger it, and the ready-to-type feedback line.
license: Apache-2.0
metadata:
  author: xander
  version: "1.0.0"
---

# Produck Annotate — deep reproduction + circle-this/type-that walkthrough

**Purpose:** take issues that are already known (from the sibling **`site-audit`** skill, from the
user's own notes, or from a fresh pass) and produce a walkthrough the user can follow with the
**[Produck](https://tryproduck.com) Chrome extension open** — where every finding is (1) confirmed
live, (2) located to an exact circle-able element, (3) reproducible in numbered steps, and (4)
paired with the exact text to type in the extension's feedback box.

This is the DEEP layer. `site-audit` finds issues at surface level (5–15 bullets). This skill turns
each one into an action the user can physically take: **circle the element → open the text box →
type the change.**

## When to use vs not

- **Use** when there is (or will be) a findings list and the user wants to act on it with the
  Produck extension, or wants real reproduction steps + exact locations, not one-line bullets.
- **Don't use** to *discover* issues from scratch as the primary goal — run `site-audit` first (or
  let this skill call it, see Workflow step 1).

## Inputs

- **URL(s)** — one or many. Normalize: strip trailing whitespace/`%C2%A0`/`-`/tracking params;
  `http` → `https`.
- **Known findings** — the list to reproduce. May come from a prior `site-audit` run, be pasted by
  the user, or be generated fresh (step 1). Each finding = a terse title + enough detail to know
  what to look for.
- **Product context** (optional) — one line on what the site/app is (e.g. "on-device dictation, Mac
  + iPhone"; "SEO audit tool"). Helps the agent judge contradictions and priority.

## Cost policy (same hard rules as site-audit)

1. Every reproduction agent runs on a fast, cost-efficient model (e.g. `model: "sonnet"` on the
   Agent tool). The top-tier model is for synthesis only.
2. One agent per site. Launch all site agents in a single message (parallel) when there are several.
3. This is a reproduction pass over a KNOWN list — it does not fan out to hunt for new bugs. If the
   user also wants new issues, run `site-audit` (or its `deep` mode) separately.
4. Run the agent in the foreground when there's a single site and its output is needed to
   synthesize now; background + parallel when there are several.

## Workflow

### 1. Get the findings list
- If the user pasted findings (or a prior `site-audit` map exists), use those verbatim as
  `{KNOWN_FINDINGS}`.
- If they only gave a URL and want the whole thing end-to-end, run the `site-audit` skill first to
  produce the findings, then feed its output into this skill. (Say so; don't silently skip
  discovery.)

### 2. Prepare
- Derive a short slug per site. Screenshots dir: `<scratch-or-temp-dir>/<slug>/`.

### 3. Spawn the reproduction agent(s)
For each site, spawn a general-purpose agent on the cheap model, using the prompt in
[`references/repro-prompt.md`](references/repro-prompt.md) with `{URL}`, `{SLUG}`,
`{SCREENSHOT_DIR}`, `{PRODUCT_DESC}`, and `{KNOWN_FINDINGS}` (number the findings). The agent's job
is reproduction + location mapping, NOT new-bug discovery.

### 4. Synthesize into the walkthrough (this is the deliverable)
Reshape the agent's per-finding report into a **page-by-page, top-to-bottom walkthrough** — the
order the user physically walks the page with the extension. See "Output format" below. Do the
reshaping yourself with top-model judgment; don't just relay the agent's raw block.

### 5. Offer the follow-up
End by offering to bundle multiple sites into one printable reference, or drop the walkthrough into
the user's docs tool of choice.

## Output format (the walkthrough)

Open with a 3-line orientation reminding the user how the extension maps to findings (the three
buckets below). Then, per site, group findings **by page, in visual top-to-bottom order**. Each
circle-able finding is:

- **A one-line title** naming the element to circle + its rough position and the 3–6 words of
  nearest on-page text.
- **Reproduce:** numbered steps a human follows in a normal browser (which page, resize to what,
  click what, look at what).
- **Type:** the exact feedback line to paste into the Produck text box — it describes the change,
  in the user's voice, concrete and specific.

### The three buckets (state them up top, sort every finding into one)
- **Circle-able** — a real visible element exists. Walk, circle, type.
- **Head / code-only** — canonicals, JSON-LD, meta tags, duplicate HTML, title length: nothing on
  the rendered page to circle. Circle the nearest visible proxy (e.g. the pricing cards for a
  JSON-LD price bug) and note it's a code fix, or just log it for the dev.
- **Skip** — findings that NO LONGER reproduce or have changed since the audit. List them
  explicitly with what changed so the user doesn't waste annotations. Never quietly drop a finding.

End each site with a one-line **Held up** note (what's genuinely solid) — honest credibility ammo
that keeps the feedback trustworthy.

## Honesty rules

- Report `CONFIRMED` / `NOT-REPRODUCED` / `CHANGED` truthfully. If a measured value differs from
  the original finding (e.g. the h1 is 68px, not 48px), say the real number.
- Watch the known false-positive traps from `site-audit`: rAF throttling in backgrounded windows,
  clipboard failures in unfocused documents, curl-vs-browser CSP differences. Judge animation only
  with the window active.
- Every claim must be observed in a screenshot or the HTML the agent actually read — no guessing
  from the DOM alone.
