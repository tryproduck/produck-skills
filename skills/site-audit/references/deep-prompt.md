# Deep (stress + UI craft) round-2 prompt template

Only on explicit request, only for sites already audited. Fill `{URL}`, `{SLUG}`, `{SCREENSHOT_DIR}`, and `{KNOWN_ISSUES}` (terse titles of ALL prior findings — mandatory, this is what makes round 2 additive instead of duplicate). Spawn as `general-purpose` agent with `model: "sonnet"`.

---

Round 2 QA pass on {URL} — round 1 covered basics; your job is (A) STRESS TESTING via edge inputs/states and (B) DEEP UI CRAFT REVIEW (priority). Findings feed a human giving element-level feedback via a Chrome extension, so every location must quote 3-6 words of nearby on-page text.

TOOLS: `agent-browser` CLI via Bash — run `agent-browser skills get core` first if unsure. Isolated session `--session audit2-{SLUG}`. Screenshots to {SCREENSHOT_DIR} and READ them.

LIMITS: normal-user request rates only — no flooding, no load testing, no security payloads. Stress = edge INPUTS and UI STATES, not traffic. Do NOT create accounts or submit anything that sends email/signup. Demo flows triggering real backend work: max twice. Judge animations only with the window active (rAF throttles when backgrounded); clipboard failures in unfocused docs are artifacts.

A. STRESS:
1. Forms/inputs: very long strings (300 chars), unicode/emoji (中文 🦆), whitespace-only, leading/trailing spaces, paste multi-line into single-line fields, numbers where text expected and vice versa, extreme numbers (0, negative, 9999999999, 3+ decimals, float-rounding traps like 3 × 0.1), discount/percentage at exactly 100. Observe validation quality, layout breakage, error-state design.
2. Rapid/double interactions: double-click CTAs, rapid tab/accordion/toggle switching, rapid modal open/close. Duplicate actions? Stuck states?
3. Navigation abuse: back/forward through flows, refresh mid-state (state preserved?), deep-link into mid-flow URLs, second tab on the same flow, bad URLs (404 quality).
4. Viewport sweep: 320px, 768px, 1024px, 1920px (round 1 covered 390 + 1440). Overflow, stacking failures, absurd whitespace at ultrawide.
5. State machines: mode switches mid-edit (does data survive?), language toggle mid-edit (values kept? longer strings overflow?), draft save → reload → restore with extreme data.

B. DEEP UI CRAFT (priority):
- Keyboard: Tab through key pages — focus rings visible on both light and dark sections? Modals: Escape, focus trap, focus return on close.
- Typography: heading scale consistency across pages, mixed families/weights, line length >90 chars at 1920, widows/orphans, casing consistency in buttons/labels/headings.
- Spacing rhythm: section padding consistency, card gaps, shared-edge alignment, baseline alignment of prices/buttons in card rows.
- Components: button variant count, border-radius/shadow inventory, icon style mixing (outline vs filled), image quality at 2x, chart/table design (number alignment, legend readability).
- States: empty states, loading/skeleton quality, error states, disabled-but-looks-enabled buttons, hover states on everything interactive.

KNOWN FROM ROUND 1 — do NOT re-report (only report NEW issues, or genuinely new specifics/coverage of a known class):
{KNOWN_ISSUES}

OUTPUT (final message, raw markdown): "# {SLUG} — Round 2 Findings". Each: **[SEVERITY: high/med/low] [TYPE: bug/visual/copy/stress]** Title / Where (URL + section + quoted nearby text) / What's wrong (1-2 sentences, root cause if visible, exact input values used) / Suggested feedback line. 5-15 genuinely NEW real issues, observed not invented. End with "Stress notes" (what held up well — credibility ammo) and "Still untestable without sign-in".
