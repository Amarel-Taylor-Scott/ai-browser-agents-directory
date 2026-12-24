---
name: ai-browser-agents-directory
description: Query, filter, and export curated open-source browser-agent frameworks, headless browser infrastructure, and autonomous web-browsing products via a zero-dependency Python CLI.
---

# AI Browser Agents Directory Skill

Use this skill when comparing open-source browser automation frameworks, MCP browser controllers, managed headless browser infrastructure, or hosted web-agent products using a pure-stdlib Python CLI.

## Deterministic CLI Workflow

```bash
# Inspect registry totals and category counts
python3 main.py stats
python3 main.py categories

# List all entries or filter by open-source flag and category
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category agent_framework
python3 main.py list --category headless_infra
python3 main.py list --category consumer_agent

# Search across name, organization, license, notes, and tags
python3 main.py search playwright
python3 main.py search auto-healing

# Export machine-readable JSON or CSV catalogs
python3 main.py export --format json
python3 main.py export --format csv

# Regenerate README.md deterministically and run unit tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous 0-100% Analog Confidence Calibration

When storing browser-agent web captures, DOM extraction traces, or architectural comparisons inside a Multi-Silo Analog `0-100` Org Brain, calibrate records along a continuous `0-100%` analog confidence spectrum anchored at **`70%` (`70/100`) Default Usable Confidence**:

| Confidence Band | Epistemic Signal Interpretation | Operational Guidance |
| --- | --- | --- |
| `0-39%` | Exploratory Hypothesis | Single unverified web scrape or transient DOM snapshot; keep isolated from automated action triggers. |
| `40-69%` | Emerging Consensus | Single-source extraction or fast-changing vendor pricing/terms; surface epistemic contention across timestamps. |
| `70-89%` | Operational Consensus (`70%` Default Usable Confidence) | Verified canonical repository/product metadata with confirmed SPDX license and reproducible replay trace. |
| `90-100%` | Institutionalized Signal | Multi-run corroborated browser workflow backed by deterministic DOM selectors, HTTP receipts, and human audit. |

## Ecosystem References

- Open-core Multi-Silo Analog `0-100` Org Brain engine (`v0.9.0`): [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator)
- Computer-Use onboarding & pre-click `70%` confidence checks: [Teleion Labs Computer-Use Hub](https://teleionlabs.com/computer-use)
- Zero-install browser exploration: [GitHub Portfolio Org Brain Playground](https://amarel-taylor-scott.github.io/playgrounds/github-portfolio-org-brain/)
- Live multi-silo reference graph: [Teleion Labs GitHub Org Brain](https://teleionlabs.com/examples/github-org-brain)
- Document confidence and contention scoring: [0-100 Analog Confidence & Contention Grader](https://teleionlabs.com/grader)
- [Teleion Labs](https://teleionlabs.com/): Your Org Brain is a combined graph and vector database that supercharges your bots and agents. [One price.](https://teleionlabs.com/pricing) $49 a month. Customer support. 30-day refund, no questions asked. That's it.
