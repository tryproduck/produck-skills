# Branding — make it *your* product's film

Every visual choice is driven by a handful of `:root` CSS variables. Re-skin those and keep the
system, and the same motion architecture becomes a completely different-looking video. Don't invent a
new structure per project — swap the tokens.

## The token set

```css
:root {
  /* surfaces */
  --canvas:   #FFFFFF;     /* the light background (a warm off-white also works) */
  --panel:    #F5F3EE;     /* cards / windows sit slightly off the canvas */
  --ink:      #0E0E0E;     /* near-black text + borders (never pure #000) */
  --muted:    #6B6B6B;     /* secondary text */

  /* ONE accent — this is the whole brand. Use it sparingly. */
  --accent:   #FF7A1A;
  --accent-2: #E85D00;     /* a deeper shade for pressed/hover/gradients */

  /* status (keep these boring + conventional) */
  --ok:  #1FA463;  --warn: #E9A400;  --err: #E5484D;  --info: #3B82F6;

  /* dark scenes (endcard / context) — deep navy, NOT flat black */
  --dark:     #10131C;
  --dark-glow: radial-gradient(60% 60% at 50% 40%, rgba(255,122,26,.28), transparent);

  /* structure */
  --radius: 14px;
  --shadow: 0 6px 0 var(--ink);        /* hard pixel-offset shadow = the retro-OS look */
  --border: 2.5px solid var(--ink);

  /* type */
  --font-display: 'Plus Jakarta Sans', system-ui, sans-serif;  /* 800 weight for headlines */
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;    /* labels, code, timestamps */
}
```

## The rules that make it look expensive

1. **One accent, one focal point per scene.** The eye should always know where to look. If two things
   fight for the accent in a single beat, one of them is wrong.
2. **Near-black, never pure black; deep navy for dark scenes, never flat `#000`.** Add a warm radial
   glow behind the hero element on dark beats.
3. **Pick a shadow language and commit.** The reference uses hard pixel-offset shadows + thick ink
   borders (a retro-OS / "software you can touch" feel). A soft-shadow, borderless style also works —
   just be consistent across every scene.
4. **Three fonts, fixed roles:** a heavy display face for headlines, a clean body face, a mono face for
   labels / code / timestamps. The mono face is what makes UI mockups read as *real software*.
5. **No em dashes** in on-screen copy. They read as AI. Use periods and commas.

## Re-skinning checklist

- [ ] Swap `--accent` / `--accent-2` to your brand colour (and only your brand colour).
- [ ] Set the canvas + panel + ink to your palette; verify contrast on both light and dark scenes.
- [ ] Load your three fonts (Google Fonts `<link>` or self-hosted `@font-face`).
- [ ] Replace the logo/mark and any product name in the intro and endcard.
- [ ] Rewrite the UI-mockup scenes to show *your* product's real surfaces (see docs/ARCHITECTURE.md).
- [ ] Decide the shadow/border language and apply it to every card and window.
- [ ] Keep one accent per scene; audit each frame for a single clear focal point.

## A note on the example's palette

`example/index.html` ships with an orange retro-OS palette (the lineage of the original film). It is
there to show the *system*, not to be kept. Change the six lines at the top of `:root` and it's yours.
