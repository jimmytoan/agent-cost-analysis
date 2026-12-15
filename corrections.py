"""Figures two published posts quoted at the inflated GPT/Gemini cached price: recorded vs corrected. Same medians and groups as the posts."""
import json
from statistics import mean, median
from normalise import LABS, load, stage_tokens, staged_cost

def cost(r):
    c = staged_cost(r["model"], r["usage"], stage_tokens(r["usage"]))
    return r["usage"]["cost_usd"], c["cost"]

def show(name, rs, agg=median):
    v = [cost(r) for r in rs]
    print(f"{name}: n={len(rs)} recorded {agg([a for a, _ in v]):.4f} corrected {agg([b for _, b in v]):.4f}")

R = [r for r in load("fragile-codebase-lab/results/runs.jsonl") if r["tag"] == "full"]
print("codebase lab total", [round(sum(x), 2) for x in zip(*map(cost, R))])
L, H = "gpt-6-luna", "claude-haiku-5-5"
S = [r for r in R if r["kind"] == "step"]
for m in (H, L):
    for st in (0, 5, 20, 40):
        show(f"{m} plain step {st}", [r for r in S if r["model"] == m and r["arm"] == "plain" and r["step"] == st])
    for arm in ("plain", "quality"):
        ch = {}
        for r in S:
            if r["model"] == m and r["arm"] == arm: ch.setdefault(r["chain_id"], []).append(r)
        for last in (20, 40):
            t = [tuple(map(sum, zip(*[cost(r) for r in c if r["step"] <= last]))) for c in ch.values() if max(r["step"] for r in c) >= last]
            if t: print(f"{m} {arm} chain to step {last}: n={len(t)} mean recorded {mean(a for a,_ in t):.3f} corrected {mean(b for _,b in t):.3f} median {median(a for a,_ in t):.3f} {median(b for _,b in t):.3f}")
    P = [r for r in R if r["kind"] == "probe" and r["model"] == m]
    for pr in ("P1", "P2", "P3"):
        for st in (20, 40):
            for lab, fn in (("reference", lambda r: r["start"].startswith("reference")), ("grown plain, own code", lambda r: ":plain:" in r["start"] and ("luna" in r["start"]) == (m == L)), ("grown plain, other model's", lambda r: ":plain:" in r["start"] and ("luna" in r["start"]) != (m == L))):
                g = [r for r in P if r["probe"] == pr and r["step"] == st and r["start"].startswith(("step", "reference")) and fn(r)]
                if g: show(f"{m} {pr}@{st} {lab}", g)
    for nm, fn in (("grown plain all", lambda r: ":plain:" in r["start"] and r["start"].startswith("step")), ("reference all", lambda r: r["start"].startswith("reference"))):
        show(f"{m} P3 {nm}", [r for r in P if r["probe"] == "P3" and fn(r)])
T = [r for r in load("sdlc-lab/results/c4/runs.jsonl") if r["tag"] == "c4-main"]
print("tests lab total", [round(sum(x), 2) for x in zip(*map(cost, T))])
for m in sorted({r["model"] for r in T}):
    for v in ("whitebox", "blackbox"):
        g = [r for r in T if r["model"] == m and r.get("variant") == v]
        if g: show(f"suites {m} {v}", g, mean)
