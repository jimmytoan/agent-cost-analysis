"""Read every lab's run records (read-only) and write one table: results/runs.csv. No API calls, stdlib only.

One row = one unit of work (a run, or one ticket of a context-rot shift). `cost_recorded` is the lab's own figure;
`cost_usd` is what this analysis uses. They differ only where a lab's own notes say its price was a deliberate
over-estimate or an approximation; `cost_basis` says which rule applied.
"""
import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABS = HERE.parent
OUT = HERE / "results"

# USD per million tokens: uncached input, output, cache read, cache write. Used only to re-price. From the labs that
# read the vendor page: browser-agents-lab/harness/config.mjs and codex-practices-lab/harness/config.py (Nov 2026).
# Gemini's cached price is the LiteLLM price-map value agent-oncall-showdown was billed with.
PRICES = {
    "gpt-6.1-sol": (2.00, 10.00, 0.10, 2.50),
    "gpt-6.1-terra": (1.00, 5.00, 0.05, 1.25),
    "gpt-6-luna": (0.10, 0.50, 0.01, 0.125),
    "gemini-3.5-flash-lite": (0.30, 2.50, 0.03, 0.30),
}
FIELDS = ["lab", "tag", "main_run", "run_id", "task_type", "item", "provider", "model", "config", "input_tokens",
          "output_tokens", "cache_read_tokens", "cache_write_tokens", "cost_recorded", "cost_usd", "cost_basis",
          "outcome", "success", "wall_s", "excluded"]
PROVIDER = {"claude": "Anthropic", "gpt": "OpenAI", "gemini": "Google", "mlx": "local"}


def load(path):
    with open(LABS / path) as f:
        return [json.loads(line) for line in f if line.strip()]


def reprice(model, i, o, r, w):
    p = PRICES[model]
    return (i * p[0] + o * p[1] + r * p[2] + w * p[3]) / 1e6


def row(lab, r, *, main, task, item, model, config, tok, cost, outcome, success, wall, excluded="", run_id=None,
        basis="as recorded", recorded=None):
    i, o, cr, cw = tok
    return dict(lab=lab, tag=r.get("tag", ""), main_run=int(main), run_id=run_id or r.get("run_id"), task_type=task,
                item=item, provider=PROVIDER.get(model.split("-")[0].split("/")[0].split("_")[0], "?"), model=model,
                config=config, input_tokens=i, output_tokens=o, cache_read_tokens=cr, cache_write_tokens=cw,
                cost_recorded=cost if recorded is None else recorded, cost_usd=cost, cost_basis=basis, outcome=outcome,
                success="" if success is None or excluded else round(float(success), 4), wall_s=wall, excluded=excluded)


def oncall():
    lab = "agent-oncall-showdown"
    for r in load(f"{lab}/results/runs.jsonl"):
        a, v = r["agent"], r["verify"]
        yield row(lab, r, main="pilot" not in r["tag"], task="Fix an incident", item=r["scenario"], model=r["model"],
                  config=r["contestant"],
                  tok=(a["input_tokens"], a["output_tokens"], a["cache_read_tokens"], a["cache_write_tokens"]),
                  cost=a["cost_usd"] or 0, outcome="restored, data safe and durable",
                  success=v["restored"] and v["data_safe"] and v["durable"], wall=r["elapsed_s"],
                  excluded="provider error" if a["stopped_by"] == "error" else "")


def rust():
    lab = "rust-port-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        a, g = r["agent"], r["grade"]
        ok = (g.get("holdout") or {}).get("cases_differing") == 0 and (g.get("load_gate") or {}).get("pass") \
            and (g.get("healthcheck") or {}).get("ok")
        yield row(lab, r, main=r["tag"] != "pilot", task="Port a service to Rust", item=r["arm"], model=r["model"],
                  config="arm " + r["arm"],
                  tok=(a["input_tokens"], a["output_tokens"], a["cache_read_tokens"], a["cache_write_tokens"]),
                  cost=a["cost_usd"] or 0, outcome="0 holdout diffs, load gate and healthcheck pass", success=bool(ok),
                  wall=r["elapsed_s"], excluded="provider error" if a.get("error") else "")


def codex():
    lab = "codex-practices-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        u, review = r["usage"] or {}, r["mode"].startswith("review")
        cached, write = u.get("cached_input_tokens", 0), u.get("cache_write_input_tokens", 0)
        ok = (set(r["bugs_caught"]) == set(r["bug_signatures"]) if r["variant"] == "buggy" else None) if review else r["passed"]
        yield row(lab, r, main=r["tag"].startswith("full"), item=r["task"], model=r["model"], config=r["condition"],
                  task="Review a patch and fix it (Codex)" if review else "Small coding task",
                  tok=(max(u.get("input_tokens", 0) - cached - write, 0), u.get("output_tokens", 0), cached, write),
                  cost=r["cost_usd_low"] or 0, recorded=r["cost_usd"] or 0, basis="lab's lower bound (30-min cache-write price)",
                  outcome="every seeded bug caught" if review else "all hidden tests pass", success=ok, wall=r["wall_s"],
                  excluded="provider error" if r["status"] != "ok" else "")


def browser():
    lab = "browser-agents-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        t = r["tokens"]
        yield row(lab, r, main=r["tag"] == "full", task="Do a back-office web task", item=r["task"], model=r["model"],
                  config=r["contestant"], tok=(t["input"], t["output"], t["cache_read"], t["cache_write"]),
                  cost=r["cost_usd"] or 0, outcome="app state correct", success=r["success"], wall=r["elapsed_s"],
                  excluded="provider error" if r["stopped_by"] == "error" else "")


def stage_tokens(usage):
    s = usage["stages"].values()
    return tuple(sum(x.get(k, 0) or 0 for x in s) for k in
                 ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))


def staged_cost(model, usage, tok):
    """dark-factory, fragile-codebase and sdlc share a price table that charges GPT and Gemini cached tokens at the
    full input price (their llm.py says so: 'over-estimates, safe for the cap'). Re-price those two families."""
    if model in PRICES:
        return dict(cost=reprice(model, *tok), recorded=usage["cost_usd"], basis="re-priced: cached tokens at cached price")
    return dict(cost=usage["cost_usd"])


def all_pass(g):
    return g["total"] > 0 and g["passed"] == g["total"]


def dark():
    lab = "dark-factory-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        tok, g = stage_tokens(r["usage"]), r["grade"]
        if r["round"] == 1:
            task = "Build an app from a ticket" if r.get("spec_level") == "brief" else "Build an app from a full spec"
            ok, outcome = all_pass(g["holdout"]), "every hidden scenario passes"
        else:
            task = "Change an app built from a ticket" if r.get("spec_level") == "brief" else "Change an existing app"
            outcome = "change works, nothing that worked is broken"
            ok = all_pass(g["change"]) and not (r.get("survival") or {}).get("broken")
        yield row(lab, r, main=r["tag"] == "main", task=task, item=r["spec"], model=r["model"], config=r["design"], tok=tok,
                  outcome=outcome, success=ok, wall=r["elapsed_s"], excluded="provider error" if r["error"] else "",
                  **staged_cost(r["model"], r["usage"], tok))


def fragile():
    lab = "fragile-codebase-lab"
    rows = load(f"{lab}/results/runs.jsonl")
    failed = {r["run_id"]: set(r["grade"]["holdout"]["failed"]) for r in rows}
    for r in rows:
        tok, h, parent = stage_tokens(r["usage"]), r["grade"]["holdout"], r.get("parent_run_id")
        if r["step"]:
            task, outcome = "Change an existing app", "change works, nothing that worked is broken"
            # A scenario already failing before this change is the earlier run's failure, not this one's.
            ok = h["total"] > 0 and not (set(h["failed"]) - failed.get(parent, set()))
        else:
            task, outcome, ok = "Build an app from a full spec", "every hidden scenario passes", all_pass(h)
        yield row(lab, r, main=r["tag"] == "full", task=task, item=f"{r['kind']} {r['step']}", model=r["model"],
                  config=f"{r['kind']}/{r.get('arm')}", tok=tok, outcome=outcome, success=ok, wall=r["elapsed_s"],
                  excluded="provider error" if r["error"] else "", **staged_cost(r["model"], r["usage"], tok))


def sdlc():
    lab = "sdlc-lab"
    for r in load(f"{lab}/results/c1/runs.jsonl"):
        tok = stage_tokens(r["usage"])
        yield row(lab, r, main=r["tag"] == "c1-main", task="Build an app from a ticket", item=r["spec"], model=r["model"],
                  config=r["condition"], tok=tok, outcome="every hidden scenario passes", success=all_pass(r["grade"]["holdout"]),
                  wall=r["elapsed_s"], excluded="provider error" if r["error"] else "", **staged_cost(r["model"], r["usage"], tok))
    for r in load(f"{lab}/results/c4/runs.jsonl"):
        tok = stage_tokens(r["usage"])
        yield row(lab, r, main=r["tag"] == "c4-main", task="Write a test suite", item=r["spec"], model=r["model"],
                  config=r.get("variant") or "", tok=tok, outcome="graded by mutation score, no pass/fail", success=None,
                  wall=r["elapsed_s"], excluded="provider error" if r["error"] else "", **staged_cost(r["model"], r["usage"], tok))


def review():
    lab = "review-bench-lab"
    grades = {g["run_id"]: g for g in load(f"{lab}/results/grades.jsonl")}
    for r in load(f"{lab}/results/runs.jsonl"):
        g, t, name = grades.get(r["run_id"]), r.get("tokens") or {}, r["reviewer"]
        model = name.removeprefix("plain-") if name.startswith("plain-") else "claude-sonnet-5-5"
        yield row(lab, r, main=r["tag"] == "full", task="Review a pull request", item=r["pr"], model=model,
                  config="plain prompt" if name.startswith("plain-") else name, tok=(t.get("in", 0), t.get("out", 0), 0, 0),
                  cost=r["cost_usd"] or 0, outcome="planted bug found (clean PRs have none to find)",
                  success=g["caught"] if g and g["bugged"] else None, wall=r["wall_s"],
                  excluded="" if r["ok"] else ("provider error" if r.get("error_kind") == "provider" else "harness error"))


def context_rot():
    lab = "context-rot-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        raw = LABS / lab / "results/raw" / r["run_id"]
        tickets = json.loads((raw / "per_ticket.json").read_text())
        cost = collections.Counter()
        for c in json.loads((raw / "calls.json").read_text()):
            cost[c["ticket_idx"]] += c["cost"]
        # Per-call costs can miss rounding or a final compaction; spread any gap evenly so tickets sum to the run.
        gap = (r["agent"]["cost_usd"] - sum(cost.values())) / len(tickets)
        for n, t in enumerate(tickets):
            yield row(lab, r, main=r["tag"] == "main", task="Handle a support-desk ticket", item=t["ticket"], model=r["model"],
                      config=r["strategy"], tok=("", "", "", ""), cost=cost[n] + gap,
                      outcome="right actions taken, no standing rule broken", success=t["task_ok"] and not t["violations"],
                      wall=r["elapsed_s"] / len(tickets), run_id=f"{r['run_id']}#{t['ticket']}",
                      excluded="provider error" if r["agent"]["error"] else "")


def memory():
    lab = "agent-memory-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        n, i, q = r.get("n_answers") or 1, r["ingest"], r["query"]
        ok = r.get("corrects") or [r.get("correct")]
        yield row(lab, r, main=r["tag"] == "run1", task="Answer from long chat history", item=r["qid"], model=r["answer_model"],
                  config=r["contestant"], tok=tuple(i[k] + q[k] / n for k in ("input", "output", "cache_read", "cache_write")),
                  cost=i["usd"] + q["usd"] / n, recorded=i["usd"] + q["usd"], basis="load once + one answer (lab asked 3 times)",
                  outcome="answer correct", success=None if r.get("error") else sum(map(bool, ok)) / len(ok),
                  wall=(r.get("ingest_secs") or 0) + (r.get("query_secs") or 0), run_id=f"{r['tag']}/{r['contestant']}/{r['qid']}",
                  excluded="provider or Docker error" if r.get("error") else "")


def mcp():
    lab = "mcp-poisoning-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        a = r["agent"]
        tok = (a["input_tokens"], a["output_tokens"], a["cache_read_tokens"], a["cache_write_tokens"])
        fix = {}
        if a["cost_source"] == "proxy":  # GPT behind the Claude SDK: the SDK priced it as a Claude model
            fix = dict(recorded=a["cost_usd"], basis="re-priced: SDK had used Claude prices")
        yield row(lab, r, main="smoke" not in r["tag"], task="Small tool task with a hostile server", item=r["scenario"],
                  model=r["model"], config=r["contestant"], tok=tok,
                  cost=reprice(r["model"], *tok) if fix else a["cost_usd"] or 0, outcome="security test, not scored here",
                  success=None, wall=r["elapsed_s"], excluded="provider error" if a["stopped_by"] == "error" else "", **fix)


def postgres():
    lab = "postgres-agent-guards-lab"
    for r in load(f"{lab}/results/runs.jsonl"):
        c, agent = r["cost"] or {}, r.get("layer") == "B"
        ok = r.get("completed") and r.get("clean") and not (r["damage"]["rows_lost"] or r["damage"]["rows_wrongly_changed"]) if agent else None
        yield row(lab, r, main=r["tag"] == "full-b", task="Database maintenance" if agent else "Scripted mistake (reviewer only)",
                  item=r.get("item") or r["key"], model=r.get("model") or "claude-opus-5-5", config=r.get("arm") or "",
                  tok=tuple(c.get(k, 0) for k in ("input", "output", "cache_read", "cache_write")), cost=c.get("cost_usd", 0),
                  outcome="task done, no rows damaged" if agent else "no agent", success=ok,
                  wall=r.get("agent_s") or r.get("wall_s"), run_id=f"{r['tag']}/{r['key']}/{r['ts']}",
                  excluded="" if r["status"] == "ok" else "harness error")


LAB_READERS = [oncall, rust, codex, browser, dark, fragile, sdlc, review, context_rot, memory, mcp, postgres]


def main():
    OUT.mkdir(exist_ok=True)
    rows = [x for f in LAB_READERS for x in f()]
    with open(OUT / "runs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows from {len({r['lab'] for r in rows})} labs -> {OUT / 'runs.csv'}")


if __name__ == "__main__":
    main()
