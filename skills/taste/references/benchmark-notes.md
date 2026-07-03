# Taste Skill Benchmark Notes

This repo includes a small static benchmark under `examples/taste-benchmark/`.

## Benchmark question

Can a one-shot website improvement pass produce a visibly better result when the agent follows the taste skill than when it applies generic "make it modern" instincts?

## Method

1. Start from the same intentionally flawed SaaS landing page.
2. Produce one generic improvement pass without the taste skill.
3. Produce one improvement pass using the taste skill's sequence, rubric, and verification loop.
4. Capture all screenshots with `npx -y chrome-devtools-axi` at the same desktop viewport.
5. Compare visual hierarchy, clarity, proof placement, CTA gravity, and consistency.

## Result summary

The generic pass improves colors and surface polish, but still leaves competing cards, generic copy, and weak proof placement. The taste-guided pass makes stronger structural decisions: one dominant promise, visible proof, tighter section sequence, consistent cards, and a clearer primary action.

## Scored comparison

| Variant | Hierarchy | Clarity | Trust | Rhythm | CTA gravity | Consistency |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1 | 2 | 1 | 1 | 2 | 1 |
| Generic improvement | 3 | 3 | 2 | 3 | 3 | 3 |
| Taste-guided improvement | 5 | 5 | 4 | 5 | 5 | 5 |

Scores are qualitative and intended as a regression guard for the skill, not as a scientific user study.
