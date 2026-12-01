#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""E2a：幅度在轨迹层面可分离吗（诊断，不实现新方法）。

对 522 例逐轨迹算 run / span / censored / reconv，再用四种 case 级聚合量
（A max_run、B median_run_nc、C max_span_nc、D frac_censored）做「|量−ℓ|>ε」
的拒绝判定，统计 FP（96 条正确实现）与 DET（真实增益）。

产物：eval/e2a_runs.jsonl、eval/e2a_summary.json
用法：python run_e2a.py [--limit N]
"""
import argparse
import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "eval"))

from stlang import parse                                    # noqa: E402
from engine import run, diff_outputs                        # noqa: E402
from run_rq import load_spec, CYCLE_MS                      # noqa: E402

CASES = os.path.join(HERE, "eval", "rq_cases.tsv")
OUT_RUNS = os.path.join(HERE, "eval", "e2a_runs.jsonl")
K = 3          # 重新收敛的稳定窗口（与 engine.classify 一致）


def trace_stats(o1, o2, n_cycles):
    """单条轨迹的 run / span / censored / reconv。"""
    by_var = {}
    for t, (a, b) in enumerate(zip(o1, o2)):
        for k in a:
            if a[k] != b.get(k):
                by_var.setdefault(k, []).append(t)
    if not by_var:
        return {"run": 0, "span": 0, "censored": False, "reconv": True,
                "first": None, "last": None}
    run, span, first, last = 0, 0, None, None
    for _v, cs in by_var.items():
        cs = sorted(set(cs))
        f, l = cs[0], cs[-1]
        first = f if first is None else min(first, f)
        last = l if last is None else max(last, l)
        span = max(span, l - f + 1)
        cur = 1
        for i in range(1, len(cs)):
            cur = cur + 1 if cs[i] == cs[i - 1] + 1 else 1
            run = max(run, cur)
        run = max(run, 1)
    censored = last >= n_cycles - 1
    reconv = (not censored) and (n_cycles - 1 - last >= K)
    return {"run": run, "span": span, "censored": censored, "reconv": reconv,
            "first": first, "last": last}


def aggregates(ts):
    runs = [t["run"] for t in ts]
    nc = [t for t in ts if not t["censored"]]
    out = {"max_run": max(runs) if runs else 0,
           "frac_censored": (sum(1 for t in ts if t["censored"]) / len(ts)) if ts else 0.0,
           "n_traces_diff": sum(1 for r in runs if r > 0)}
    if nc:
        rs = sorted(t["run"] for t in nc)
        out["median_run_nc"] = rs[len(rs) // 2]
        out["max_span_nc"] = max(t["span"] for t in nc)
    else:
        out["median_run_nc"] = None
        out["max_span_nc"] = None
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    cases = list(csv.DictReader(open(CASES, encoding="utf-8"), delimiter="\t"))
    if args.limit:
        cases = cases[: args.limit]

    specs, rows = {}, []
    t0 = time.perf_counter()
    for n, case in enumerate(cases, 1):
        spec = case["spec"]
        if spec not in specs:
            specs[spec] = load_spec(spec)
        ctx = specs[spec]
        mag = None
        for r in ctx["reqs"]:
            if "shape" in r:
                mag = int(r["shape"]["len"])
                break
        mod = parse(open(os.path.join(HERE, case["patch"]), encoding="utf-8").read())
        ts = []
        for tr in ctx["traces"]:
            o1, _ = run(ctx["orig"], tr, CYCLE_MS)
            o2, _ = run(mod, tr, CYCLE_MS)
            ts.append(trace_stats(o1, o2, ctx["meta"].get("n_cycles", 300)))
        agg = aggregates(ts)
        agg.update({"case_id": case["case_id"], "arm": case["arm"], "spec": spec,
                    "op": case.get("op", ""), "mag": mag,
                    "expected_miss": int(case.get("expected_miss") or 0)})
        rows.append(agg)
        if n % 50 == 0 or n == len(cases):
            print(f"  {n}/{len(cases)}  {time.perf_counter()-t0:.0f}s", flush=True)

    with open(OUT_RUNS, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    pos = [r for r in rows if r["arm"] == "pos" and not r["expected_miss"]]
    neg = [r for r in rows if r["arm"] != "pos"]
    neg_band = [r for r in neg if r["mag"] is not None]
    pos_band = [r for r in pos if r["mag"] is not None]

    grid = [("0", lambda L: 0), ("1", lambda L: 1), ("2", lambda L: 2),
            ("5", lambda L: 5), ("10", lambda L: 10),
            ("25pct", lambda L: max(1, int(round(L * 0.25)))),
            ("50pct", lambda L: max(1, int(round(L * 0.50))))]
    preds = ["max_run", "median_run_nc", "max_span_nc"]

    table = {}
    for p in preds:
        table[p] = {}
        for gname, gf in grid:
            fp = det = 0
            for r in neg_band:
                L = r["mag"]
                v = r.get(p)
                if v is None:
                    continue
                if abs(v - L) > gf(L):
                    fp += 1
            for r in pos_band:
                L = r["mag"]
                v = r.get(p)
                if v is None:
                    continue
                if abs(v - L) > gf(L):
                    det += 1
            table[p][gname] = {"fp": fp, "fp_n": len(neg_band),
                               "det": det, "det_n": len(pos_band)}

    summary = {"n_cases": len(rows), "n_pos": len(pos), "n_neg": len(neg),
               "n_neg_with_ell": len(neg_band), "n_pos_with_ell": len(pos_band),
               "table": table,
               "neg_censored_frac_mean": round(
                   sum(r["frac_censored"] for r in neg_band) / max(1, len(neg_band)), 3),
               "neg_traces_diff_mean": round(
                   sum(r["n_traces_diff"] for r in neg_band) / max(1, len(neg_band)), 1)}
    with open(os.path.join(HERE, "eval", "e2a_summary.json"), "w",
              encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)

    print(f"\nneg 带 ℓ 的 {len(neg_band)} 条、pos 带 ℓ 的 {len(pos_band)} 条；"
          f"neg 截断轨迹占比均值 {summary['neg_censored_frac_mean']:.2f}，"
          f"有差异轨迹均值 {summary['neg_traces_diff_mean']}")
    print(f"\n{'聚合量':<16}{'ε':>7}  {'FP':>8}  {'DET':>8}")
    for p in preds:
        for gname, _ in grid:
            c = table[p][gname]
            print(f"{p:<16}{gname:>7}  {c['fp']:>3}/{c['fp_n']:<4}  {c['det']:>3}/{c['det_n']:<4}")
    print("\n→ eval/e2a_summary.json")


if __name__ == "__main__":
    main()
