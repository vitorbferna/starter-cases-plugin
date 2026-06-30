---
name: starter-cases
description: Use when the user asks how to get customers, find a distribution or customer-acquisition channel, get their first 100 users, grow a startup, or wants to look up / compare real founder case studies. Synthesizes channel playbooks grounded in 163 named Starter Story cases.
---

# Starter Cases — Founder Playbooks

A corpus of 163 real founder case studies (Starter Story). Use it to give
distribution / customer-acquisition advice grounded in named examples, and to
look up or compare cases.

All commands below run the query tool (Python 3 stdlib, no installs):

`python3 scripts/query_cases.py <subcommand>` (run from this skill's directory).

## When to use

- Advice: "how do I get my first customers for X?", "what channel for a [niche]
  [model]?", "how did founders cold-start?"
- Lookup/compare: "show me SaaS cases that grew via SEO", "compare cold-start
  tactics across these".

## Mode 1 — Advice-led (headline)

1. Pin the asker's situation: niche, business model, product type, stage.
2. Find analogues: `query_cases.py search "<keywords>"` or
   `query_cases.py filter --model <X> --channel <Y> --niche <Z>`.
3. Read detail for the shortlist only: `query_cases.py get <id> <id> ...`.
4. Synthesize a **channel playbook** from the `customer_acquisition` and
   `growth_tactics` fields. Lead with distribution/customer-acquisition. Cite
   each tactic to a `business_name` and say what they actually did.

## Mode 2 — Lookup / compare (supporting)

- `query_cases.py filter --model SaaS --channel SEO --min-revenue 10000`
- `query_cases.py channels` / `query_cases.py niches` to see filterable values.
- Present a compact comparison table from the index; `get` full detail only when
  asked to go deeper.

## Retrieval discipline

- ALWAYS shortlist via the script before reading cases. Never load all 163.
- Cite `business_name` + the `customer_acquisition` / `growth_tactics` fields so
  every claim is traceable, not generic.

## Honesty guardrails

- This corpus is all successes — surface survivorship bias.
- Don't overgeneralize from a single case.
- If no good analogue exists, say so rather than inventing one.
- `--min-revenue` filtering is best-effort (revenue strings are inconsistent);
  treat it as approximate.

## Quick reference

- `search "<keywords>" [--limit N]` — ranked shortlist (id + one-line).
- `filter [--model] [--channel] [--niche] [--min-revenue N] [--limit N]`.
- `get <id> [<id> ...]` — full case JSON.
- `channels` / `niches` — distinct values.
- Key full-case fields: `customer_acquisition` (cold_start, primary_channel,
  channels, content_strategy, paid_vs_organic, referral_virality),
  `growth_tactics`, `challenges`, `key_lessons`, `notable_quotes`.

Regenerate the index after editing cases: `python3 scripts/build_index.py`.
