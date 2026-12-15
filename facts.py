"""Every derived number the post quotes that is not a plain cell of summary.md."""
import collections
from analyse import load, stats, pct, by

rows = load()
use = [r for r in rows if r["main"] and not r["excluded"]]
f = lambda **k: [r for r in use if all(r[a] in b if isinstance(b, (set, list, tuple)) else r[a] == b for a, b in k.items())]
def show(n, rs):
    s = stats(rs); ps = s["per_success"]
    print(f"{n}: n={s['n']} wins={s['wins']:g}/{s['graded']} mean={s['mean']:.4f} med={s['median']:.4f} p90={s['p90']:.4f} per_success={ps and round(ps,4)} total={s['total']:.2f} p90/med={s['p90']/s['median']:.1f}")
show("ALL main", use)
units = [r for r in use if r["lab"] != "context-rot-lab"]; show("ALL main without tickets", units)
print("share of units under 10c", sum(r["cost"] < .1 for r in use) / len(use), "without tickets", sum(r["cost"] < .1 for r in units) / len(units), "over $1:", sum(r["cost"] > 1 for r in use))
c = sorted((r["cost"] for r in units), reverse=True); print("top 10% of runs carry share of spend", sum(c[:len(c)//10]) / sum(c))
arms = {"arm A", "arm C", "arm D"}
show("rust sonnet A/C/D", f(task_type="Port a service to Rust", model="claude-sonnet-5-5", config=arms))
show("rust sol A/C/D", f(task_type="Port a service to Rust", model="gpt-6.2-sol", config=arms))
show("ticket build", f(task_type="Build an app from a ticket")); show("ticket build, ask", f(task_type="Build an app from a ticket", config="ask"))
show("spec build", f(task_type="Build an app from a full spec"))
for sp in ("Build an app from a ticket", "Build an app from a full spec"):
    show("dark-factory only " + sp, f(task_type=sp, lab="dark-factory-lab"))
    show("  same designs, no ask " + sp, f(task_type=sp, lab="dark-factory-lab", config={"oneshot", "loop", "pce"}))
for m in ("claude-haiku-5-5", "claude-sonnet-5-5"):
    show("tickets " + m, f(task_type="Handle a support-desk ticket", model=m))
for (t,), _ in by(use, "task_type"):
    cells = [(k, s) for k, s in by(f(task_type=t), "model", "config") if s["graded"] >= 5 and s["rate"] >= .9]
    if cells:
        lo, hi = min(cells, key=lambda x: x[1]["per_success"]), max(cells, key=lambda x: x[1]["per_success"])
        print(f"{t}: cheapest >=90% {lo[0]} ${lo[1]['per_success']:.4f} ({lo[1]['wins']:g}/{lo[1]['graded']}); dearest >=90% {hi[0]} ${hi[1]['per_success']:.4f} ({hi[1]['wins']:g}/{hi[1]['graded']}); {hi[1]['per_success']/lo[1]['per_success']:.0f}x")
print("fragile plain chains, recorded vs re-priced")
for m in ("claude-haiku-5-5", "gpt-6-luna"):
    rs = f(lab="fragile-codebase-lab", model=m, config="step/plain"); print(" ", m, len(rs), round(sum(r["rec"] for r in rs), 2), round(sum(r["cost"] for r in rs), 2))
rs = [r for r in f(lab="sdlc-lab") if r["task_type"] == "Write a test suite"]
for m in sorted({r["model"] for r in rs}): x = [r for r in rs if r["model"] == m]; print("  tests", m, len(x), "rec/run", round(sum(r["rec"] for r in x)/len(x), 4), "used", round(sum(r["cost"] for r in x)/len(x), 4))
tot = collections.Counter()
for r in rows: tot[r["provider"]] += r["cost"]
print(tot)
print("--- by model within task (chart)")
rs_rust = f(task_type="Port a service to Rust", config=arms)
for (t,), _ in by(use, "task_type"):
    src = rs_rust if t.startswith("Port") else f(task_type=t)
    for (m,), s in by(src, "model"):
        if s["per_success"]: print(f"{t} | {m} | {s['wins']:g}/{s['graded']} | mean {s['mean']:.4f} | per success {s['per_success']:.4f}")
import random
tk = [r for r in use if r["lab"] == "context-rot-lab"]
print("--- tickets vs market"); 
for m in ("claude-haiku-5-5", "claude-sonnet-5-5"):
    p = stats([r for r in tk if r["model"] == m])["per_success"]; print(m, round(p, 4), {v: f"{p/v:.1%}" for v in (.5, .99, 1.5, 2)})
fails = [r for r in use if r["ok"] is not None and r["ok"] < 1 and r["lab"] != "agent-memory-lab"]
print("spend on failed runs", round(sum(r["cost"] for r in fails), 2), "of graded", round(sum(r["cost"] for r in use if r["ok"] is not None), 2))
g = [r for r in use if r["ok"] is not None and r["lab"] != "agent-memory-lab"]
print("failed-run share, memory lab left out", round(sum(r["cost"] for r in g if r["ok"] < 1) / sum(r["cost"] for r in g), 3), round(sum(r["cost"] for r in g), 2))
print("--- pooled, as charted on the cover and in the post's main table")
T = collections.defaultdict(list)
for r in use:
    if r["task_type"] not in ("Write a test suite", "Small tool task with a hostile server"):
        T["Build or change an app from a short ticket" if "from a ticket" in r["task_type"] else r["task_type"]].append(r)
for s, t in sorted((stats(v)["per_success"], k) for k, v in T.items()): show(t, T[t])
