# agent-cost-analysis

What an AI agent task costs, and what a *successful* one costs, from the run records of 12 labs. Analysis only: no API calls, stdlib Python, lab repos read-only.

```bash
python3 normalise.py   # lab records -> results/runs.csv (expects the lab repos as sibling folders)
python3 analyse.py     # -> results/summary.md, results/summary.json
python3 verify.py      # reproduces figures the labs already published; exits 1 if any differs
python3 facts.py       # derived numbers quoted in the post
python3 corrections.py # old vs corrected figures for two published posts
```

## Rules
- Cost per success = all spend on the cell, failed runs included / successful runs. Main runs only; pilots are in the CSV (`main_run=0`) but not the tables.
- Provider and harness errors are kept in the CSV with a reason in `excluded`, and left out of every rate and cost.
- `cost_recorded` is the lab's figure; `cost_usd` is the one used. They differ in five labs (`cost_basis` says why):
  - sdlc, fragile-codebase: GPT and Gemini cached tokens had been charged at the full input price; re-priced from tokens. OpenAI cache writes were not recorded there, so those costs are slightly low.
  - mcp-poisoning: GPT runs behind the Claude SDK had been priced as Claude; re-priced from tokens.
  - codex-practices: the lab recorded a range; the lower bound (30-minute cache-write price) is used.
  - agent-memory: the lab asked each question 3 times; one load plus one answer is counted.

## Not priced
- pdf-parser-lab: local models, no electricity or hardware cost recorded.
- verification-tax-lab: two practice runs only ($0.30), no study data yet.
- pg19-upgrade, valkey-redis, queue-backends, nextjs-tanstack-soak, ai-crawler-timing: no model calls.
- Grading: review-bench's judge cost $9.84 (not in the tables); on-call's judge cost was not recorded.
- GPT-5.6 Sol (16 on-call runs) is at the $4/$20 the lab was billed at; OpenAI's page read $5/$30 on 15 Dec 2026.
