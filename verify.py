"""Check that the table reproduces numbers the labs already published. Fails loudly if a reader is wrong."""
from analyse import load

rows = load()


def cell(**kw):
    rs = [r for r in rows if not r["excluded"] and all(r[k] == v for k, v in kw.items())]
    return rs, sum(r["cost"] for r in rs), sum(r["rec"] for r in rs), sum(r["ok"] or 0 for r in rs)


def check(name, got, want, tol=0.006):
    ok = abs(got - want) <= tol * max(1, abs(want))
    print("ok  " if ok else "FAIL", name, round(got, 4), "published", want)
    return ok


res = []
for model, fixed, per in [("gpt-6.1-terra", 24, .049), ("claude-sonnet-5-5", 24, .037), ("claude-haiku-5-5", 24, .007),
                          ("gpt-6-luna", 24, .006), ("gemini-3.5-flash-lite", 19, .045)]:
    _, c, _, w = cell(lab="agent-oncall-showdown", tag="ladder-r1", model=model)
    res += [check(f"on-call {model} fixed", w, fixed), check(f"on-call {model} $/fixed", c / w, per, .001)]
res.append(check("rust full spend", cell(lab="rust-port-lab", tag="full")[1], 7.89))
res.append(check("rust full passes", cell(lab="rust-port-lab", tag="full")[3], 4))
res.append(check("rust sol spend", cell(lab="rust-port-lab", tag="sol")[1], 4.63))
res.append(check("rust sol passes", cell(lab="rust-port-lab", tag="sol")[3], 9))
res.append(check("browser total spend", sum(r["cost"] for r in rows if r["lab"] == "browser-agents-lab"), 28.62))
res.append(check("context-rot main spend", cell(lab="context-rot-lab", tag="main")[1], 37.90))
res.append(check("context-rot main tickets", len(cell(lab="context-rot-lab", tag="main")[0]), 2640))
res.append(check("memory run1 spend", cell(lab="agent-memory-lab", tag="run1")[2], 34.87))
res.append(check("dark-factory main spend", cell(lab="dark-factory-lab", tag="main")[1], 18.04))
res.append(check("fragile full spend, as recorded", cell(lab="fragile-codebase-lab", tag="full")[2], 15.75))
res.append(check("codex terra lower bound", cell(lab="codex-practices-lab", tag="full-terra")[1], 21.60))
res.append(check("codex terra upper bound", cell(lab="codex-practices-lab", tag="full-terra")[2], 35.40))
res.append(check("postgres full-b spend", cell(lab="postgres-agent-guards-lab", tag="full-b")[1], 67.40))
res.append(check("review catches, /code-review", cell(lab="review-bench-lab", tag="full", config="claude-code-review")[3], 126))
raise SystemExit(0 if all(res) else 1)
