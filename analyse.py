"""Tables from results/runs.csv -> results/summary.md and results/summary.json. Main runs only, errors excluded.

Cost per success = all money spent on the cell (failed runs included) / successful outcomes.
"""
import collections
import csv
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results"


def load():
    rows = []
    for r in csv.DictReader(open(OUT / "runs.csv")):
        r["cost"], r["rec"] = float(r["cost_usd"]), float(r["cost_recorded"])
        r["ok"] = None if r["success"] == "" else float(r["success"])
        r["wall"] = float(r["wall_s"] or 0)
        r["main"] = r["main_run"] == "1"
        rows.append(r)
    return rows


def pct(values, q):
    """Nearest-rank percentile."""
    v = sorted(values)
    return v[max(math.ceil(q * len(v)) - 1, 0)]


def stats(rs):
    cost = [r["cost"] for r in rs]
    graded = [r for r in rs if r["ok"] is not None]
    wins = sum(r["ok"] for r in graded)
    mean = sum(cost) / len(cost)
    return dict(n=len(rs), total=sum(cost), mean=mean, median=pct(cost, .5), p90=pct(cost, .9), max=max(cost),
                graded=len(graded), wins=wins, rate=wins / len(graded) if graded else None,
                per_success=sum(cost) / wins if wins else None, wall_median=pct([r["wall"] for r in rs], .5))


def money(x):
    if x is None:
        return "–"
    return f"${x:.2f}" if x >= 1 else f"${x:.3f}" if x >= .01 else f"${x:.4f}"


def table(groups, names):
    head = names + ["Runs", "Success", "Mean", "Median", "p90", "Max", "Cost per success", "Median s"]
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for k, s in groups:
        rate = "–" if s["rate"] is None else f"{s['wins']:g}/{s['graded']} ({s['rate']:.0%})"
        out.append("| " + " | ".join([*map(str, k), str(s["n"]), rate, *map(money, (s["mean"], s["median"], s["p90"], s["max"], s["per_success"])), f"{s['wall_median']:.0f}"]) + " |")
    return "\n".join(out)


def by(rows, *keys):
    d = collections.defaultdict(list)
    for r in rows:
        d[tuple(r[k] for k in keys)].append(r)
    return sorted((k, stats(v)) for k, v in d.items())


def main():
    rows = load()
    use = [r for r in rows if r["main"] and not r["excluded"]]
    labs = by(rows, "lab")
    errs = collections.Counter((r["lab"], r["excluded"]) for r in rows if r["excluded"])
    md = ["# Cost tables", "", f"All records: {len(rows)} rows, ${sum(r['cost'] for r in rows):.2f} used here, "
          f"${sum(r['rec'] for r in rows):.2f} as the labs recorded it. Main runs after exclusions: {len(use)} rows, "
          f"${sum(r['cost'] for r in use):.2f}. Excluded rows: {sum(errs.values())}.", "", "## Excluded rows", "",
          "| Lab | Reason | Rows |", "|---|---|---|", *[f"| {a} | {b} | {n} |" for (a, b), n in sorted(errs.items())], "",
          "## Spend by lab (all records)", "", "| Lab | Rows | Recorded | Used here |", "|---|---|---|---|"]
    for (lab,), s in labs:
        rec = sum(r["rec"] for r in rows if r["lab"] == lab)
        md.append(f"| {lab} | {s['n']} | ${rec:.2f} | ${s['total']:.2f} |")
    cuts = {"By task type": ("task_type",), "By model": ("model",), "By task type and model": ("task_type", "model"),
            "By task type, model and setup": ("task_type", "model", "config")}
    js = {"rows": len(rows), "spend_used": sum(r["cost"] for r in rows), "spend_recorded": sum(r["rec"] for r in rows),
          "main_rows": len(use), "main_spend": sum(r["cost"] for r in use), "excluded": sum(errs.values())}
    for name, keys in cuts.items():
        g = by(use, *keys)
        md += ["", f"## {name}", "", table(g, [k.replace("_", " ") for k in keys])]
        js[name] = [dict(zip(keys, k)) | s for k, s in g]
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    (OUT / "summary.json").write_text(json.dumps(js, indent=1))


if __name__ == "__main__":
    main()
