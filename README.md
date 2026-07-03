# 🦆 Produck Skills

**High-quality, user-experience-centered skills for your coding agents.**

This repository is our open-source, documentation-driven collection of [agent skills](https://code.claude.com/docs/en/skills) to help you build products users love.
Each skill is a folder of markdown that teaches a coding agent (Claude Code, Cursor, Codex, Copilot, and others) how to ship features and fixes that your users want to improve product-market fit — starting with turning messy user requests into context-rich PRDs your agents can actually execute.

![Star History Chart](https://api.star-history.com/svg?repos=tryproduck%2Fproduck-skills&type=timeline&legend=top-left)

> ⭐ **If these skills are useful, [star the repo](https://github.com/tryproduck/produck-skills)** — it helps other builders find it.

---

## Install

One line installs every skill in this repo into your coding agent:

```bash
npx skills add tryproduck/produck-skills
```

That's it. It uses the open [`skills`](https://github.com/vercel-labs/skills) CLI (no global install,
just `npx`) and works across 70+ agents — Claude Code, Cursor, Codex, Copilot, and more. The skills
are available the next time your agent starts.

---

## Skills Catalog

| Skill | What it does |
| --- | --- |
| [`user-alignment`](skills/user-alignment/SKILL.md) | Turn vague or messy user requests into aligned, agent-executable PRDs — with scope, bounded phases, testable acceptance criteria, and explicit do-not-do boundaries. |
| [`produck-feedback`](skills/produck-feedback/SKILL.md) | Act on real in-context user feedback: pull a feedback ticket's full context through the Produck MCP and drive a feedback → aligned PRD → build loop. Pairs with `user-alignment`. |
| [`taste`](skills/taste/SKILL.md) | Improve website visual taste with a screenshot-driven hierarchy, trust, spacing, CTA, and consistency loop — so agents ship visibly better UI instead of generic polish. |

More user-experience skills are on the way.

---

## Taste benchmark

We ran a one-shot website improvement benchmark on the same intentionally flawed fictional SaaS landing page:

1. **Baseline** — the original page.
2. **Generic improvement** — a normal "make it modern" pass without the taste skill.
3. **Taste-guided improvement** — the same task using the `taste` skill's rubric, sequence, and screenshot verification loop.

Screenshots were captured at `1440 × 1100` with `npx -y chrome-devtools-axi`. The taste-guided pass was visibly strongest: clearer headline gravity, earlier proof, stronger CTA hierarchy, calmer spacing, and a more consistent design system.

A second autoresearch loop used [Taste Labs](https://tastelabs.com/) as the reference for a higher bar: dark editorial staging, layered spatial hero composition, restrained CTA treatment, animation-ready hierarchy, and a WebGL/Three.js implementation path with static fallbacks.

### Taste Labs reference

![Taste Labs reference screenshot](docs/assets/taste-reference/tastelabs-reference.png)

### Baseline

![Baseline taste benchmark screenshot](docs/assets/taste-benchmark/baseline.png)

### Generic improvement without the taste skill

![Generic improvement screenshot](docs/assets/taste-benchmark/generic-improvement.png)

### Taste-guided improvement

![Taste-guided improvement screenshot](docs/assets/taste-benchmark/taste-improvement.png)

| Variant | Hierarchy | Clarity | Trust | Rhythm | CTA gravity | Consistency |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1 | 2 | 1 | 1 | 2 | 1 |
| Generic improvement | 3 | 3 | 2 | 3 | 3 | 3 |
| Taste-guided WebGL improvement | 5 | 5 | 4 | 5 | 5 | 5 |

Benchmark source files live in [`examples/taste-benchmark`](examples/taste-benchmark), the research-backed rubric lives in [`skills/taste/references/taste-principles.md`](skills/taste/references/taste-principles.md), and the immersive WebGL/Three.js/Higgsfield MCP guidance lives in [`skills/taste/references/immersive-landing-pages.md`](skills/taste/references/immersive-landing-pages.md).

---

## Produck MCP & plugin

The `produck-feedback` skill drives the **Produck MCP** — a hosted server that gives your agent two
tools over your own feedback:

- **`search_feedback`** — find relevant feedback tickets (filter by domain).
- **`get_feedback`** — load one ticket's full context: the user's written/spoken feedback,
  reconstructed page HTML, annotation markers, session activity, and a generated design doc.

Both installs need a Produck MCP token — mint one at
[tryproduck.com/app](https://tryproduck.com/app) → **MCP** (looks like `mcp_live_…`). The plugin reads
it at runtime; set it **before** the MCP tools will work (the skills work without it).

### Claude Code — plugin (skills + MCP)

```bash
# 1) in your shell: save your token
mkdir -p ~/.produck && echo "mcp_live_YOUR_TOKEN" > ~/.produck/mcp_token
```
```
# 2) in Claude Code:
/plugin marketplace add tryproduck/produck-skills
/plugin install produck@produck
```

### Codex — plugin (skills + MCP)

```bash
# 1) in your shell: export your token
export PRODUCK_MCP_TOKEN=mcp_live_YOUR_TOKEN

# 2) add the marketplace, then enable "produck" from the /plugins browser
codex plugin marketplace add tryproduck/produck-skills
```

### Any other agent

Install the skills with `npx skills add tryproduck/produck-skills`, then add the MCP server using your
agent's native config — see
[`skills/produck-feedback/references/connect-mcp.md`](skills/produck-feedback/references/connect-mcp.md)
for Cursor, opencode, manual Codex, and manual Claude Code snippets.

---

## Contributing

Want to add a skill? See [CONTRIBUTING.md](CONTRIBUTING.md) for the skill-authoring contract
(folder layout, required frontmatter, and the PR checklist). The bar is high-quality, UX-centered
skills only.

---

## About Produck

These skills come from the team building [Produck](https://tryproduck.com) — **Build products your users love.** 

Produck enables apps to capture in-context feedback from their users and rapidly ship features and fixes that improve product-market fit.

- 🌐 Website: [tryproduck.com](https://tryproduck.com)
- 📚 Docs: [docs.tryproduck.com](https://docs.tryproduck.com)
- 🐙 GitHub: [@tryproduck](https://github.com/tryproduck)

## License

[Apache-2.0](LICENSE)
