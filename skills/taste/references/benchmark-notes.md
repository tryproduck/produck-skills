# Taste Skill Benchmark Notes

This repo includes a small static benchmark under `examples/taste-benchmark/`.

## Benchmark question

Can a one-shot website improvement pass produce a visibly better result when the agent follows the taste skill's category-first principles instead of applying generic "make it modern" instincts?

## Method

1. Start from the same intentionally flawed SaaS landing page.
2. Apply the taste skill's category thesis, worldview sequence, rubric, and verification loop.
3. Capture the baseline and taste-guided screenshots with `npx -y chrome-devtools-axi` at the same desktop viewport.
4. Compare category idea, worldview, hierarchy, proof placement, domain specificity, CTA gravity, and consistency.

## Result summary

The baseline is feature-led: generic platform copy, a fake dashboard, noisy spacing, and weak proof. The taste-guided pass reframes the page around one category idea: **the judgment layer for product feedback**. It opens with worldview, uses short declarative copy, replaces the dashboard with decision artifacts, and makes research/recruiting part of the brand proof.

## Scored comparison

| Variant | Category idea | Worldview | Hierarchy | Clarity | Trust | Rhythm | CTA gravity | Domain specificity | Consistency |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 1 |
| Taste-guided improvement | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 |

Scores are qualitative and intended as a regression guard for the skill, not as a scientific user study.
