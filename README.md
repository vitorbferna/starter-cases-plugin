# starter-cases

A Claude Code plugin that turns 163 real Starter Story founder case studies into
an advice-led skill: it synthesizes distribution / customer-acquisition
playbooks grounded in named examples, and supports lookup/comparison across the
corpus.

Knowledge-only and dependency-free: pure Python 3 standard library, no API keys.

## Install

**Option A — as a plugin (clone the repo).**
Clone this repo into your Claude Code plugins directory so the `starter-cases`
plugin is discovered.

**Option B — skill only (no plugin).**
Copy `skills/starter-cases/` into `~/.claude/skills/` to use the skill
standalone.

## Use

Ask things like:
- "How do I get my first customers for a B2B SaaS form builder?"
- "Show me cases that grew via SEO with over $10k MRR."

The skill shortlists relevant cases, reads their detail, and cites the founders
it draws from.

## Maintaining the corpus

Case files live in `skills/starter-cases/data/cases/`. After adding or editing
cases, regenerate the index:

```bash
python3 skills/starter-cases/scripts/build_index.py
```
