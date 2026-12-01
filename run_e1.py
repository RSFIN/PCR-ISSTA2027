#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""E1 运行器：522 例 × 6 臂，轨迹只算一次，各臂复用。

臂：base（无带）、eps0/1/2/5/10（绝对拍数）。
产物：eval/e1_runs.jsonl（逐例）、eval/e1_summary.json（汇总）。

用法：
    python run_e1.py --limit 12   # 冒烟
    python run_e1.py              # 全量（约 3–5 分钟）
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

from stlang import parse                                        # noqa: E402
from engine import run, diff_outputs, ast_sig, _prep            # noqa: E402
from engine import verdict_from_diffs                           # noqa: E402
from run_rq import load_spec, CYCLE_MS                          # noqa: E402
from magband import verdict_with_band                           # noqa: E402

CASES = os.path.join(HERE, "eval", "rq_cases.tsv")
OUT_RUNS = os.path.join(HERE, "eval", "e1_runs.jsonl")
OUT_SUM = os.path.join(HERE, "eval", "e1_summary.json")

ARMS = [("base", None, 0), ("eps0", "mag", 0), ("eps1", "mag", 1),
        ("eps2", "mag", 2), ("eps5", "mag", 5), ("eps10", "mag", 10)]

# 追加臂（主分析之后才加，报告里标 exploratory）：
# ε 取 ℓ 的百分比，用来检验「放宽到多大才不误报」。
REL_ARMS = [("rel5", 0.05), ("rel25", 0.25), ("rel50", 0.50)]


def band_of(spec_ctx):
    """该 spec 下界推导出的幅度 ℓ；没有 shape 则 None。"""
    for r in spec_ctx["reqs"]:
        sh = r.get("shape")
        if sh and "len" in sh:
            return int(sh["len"])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", default=OUT_RUNS,
                    help="runs jsonl；summary 与它同目录，避免冒烟覆盖正式汇总")
    args = ap.parse_args()

    cases = list(csv.DictReader(open(CASES, encoding="utf-8"), delimiter="\t"))
    if args.limit:
        cases = cases[: args.limit]

    specs = {}
    rows = []
    t0 = time.perf_counter()
    for n, case in enumerate(cases, 1):
        spec = case["spec"]
        if spec not in specs:
            specs[spec] = load_spec(spec)
        ctx = specs[spec]
        orig, traces = ctx["orig"], ctx["traces"]
        clauses, reqs = ctx["clauses"], ctx["reqs"]
        mag = band_of(ctx)

        mod = parse(open(os.path.join(HERE, case["patch"]), encoding="utf-8").read())
        structural = ast_sig(mod) != ast_sig(orig)
        diffs_list, snaps_list = [], []
        for tr in traces:
            o1, s1 = run(orig, tr, CYCLE_MS)
            o2, _ = run(mod, tr, CYCLE_MS)
            diffs_list.append(diff_outputs(o1, o2))
            snaps_list.append(s1)

        rec = {"case_id": case["case_id"], "arm": case["arm"], "spec": spec,
               "op": case.get("op", ""), "expected": case["expected"],
               "expected_miss": int(case.get("expected_miss") or 0),
               "mag": mag, "verdicts": {}}
        for name, mode, eps in ARMS:
            if mode is None:
                v = verdict_from_diffs(diffs_list, snaps_list, clauses, reqs, structural)
            else:
                v = verdict_with_band(diffs_list, snaps_list, clauses, reqs,
                                      structural, mag=mag, eps=eps)
            rec["verdicts"][name] = v["verdict"]
        for name, pct in REL_ARMS:
            eps = max(1, int(round((mag or 0) * pct)))
            v = verdict_with_band(diffs_list, snaps_list, clauses, reqs,
                                  structural, mag=mag, eps=eps)
            rec["verdicts"][name] = v["verdict"]
        rec["n_diffs"] = sum(len(d) for d in diffs_list)
        rows.append(rec)
        if n % 25 == 0 or n == len(cases):
            print(f"  {n}/{len(cases)}  {time.perf_counter()-t0:.0f}s", flush=True)

    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # ---- 汇总
    pos = [r for r in rows if r["arm"] == "pos" and not r["expected_miss"]]
    neg = [r for r in rows if r["arm"] != "pos"]
    summary = {"n_cases": len(rows), "n_pos": len(pos), "n_neg": len(neg),
               "arms": {}, "flips": {}}
    all_arms = [(n, m, e) for n, m, e in ARMS] + [(n, "rel", p) for n, p in REL_ARMS]
    for name, _, eps in all_arms:
        det = sum(1 for r in pos if r["verdicts"][name] == "VIOLATED")
        fp = sum(1 for r in neg if r["verdicts"][name] == "VIOLATED")
        summary["arms"][name] = {
            "eps": eps, "recall_k": det, "recall_n": len(pos),
            "recall": round(det / len(pos), 4) if pos else None,
            "fp_k": fp, "fp_n": len(neg),
            "fpr": round(fp / len(neg), 4) if neg else None}
        if name != "base":
            new_det = [r["case_id"] for r in pos
                       if r["verdicts"][name] == "VIOLATED"
                       and r["verdicts"]["base"] != "VIOLATED"]
            new_fp = [r["case_id"] for r in neg
                      if r["verdicts"][name] == "VIOLATED"
                      and r["verdicts"]["base"] != "VIOLATED"]
            summary["flips"][name] = {"new_det": len(new_det), "new_fp": len(new_fp),
                                      "new_det_ids": new_det, "new_fp_ids": new_fp}
    out_dir = os.path.dirname(os.path.abspath(args.out))
    stem = os.path.basename(args.out).replace("runs", "summary")
    out_sum = os.path.join(out_dir, os.path.splitext(stem)[0] + ".json")
    with open(out_sum, "w", encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)

    print("\n臂          ε   recall        FPR          新检出  新误报")
    for name, _, eps in all_arms:
        a = summary["arms"][name]
        fl = summary["flips"].get(name, {"new_det": 0, "new_fp": 0})
        rec_s = f"{a['recall']*100:5.1f}%" if a['recall'] is not None else "   n/a"
        fpr_s = f"{a['fpr']*100:5.2f}%" if a['fpr'] is not None else "   n/a"
        print(f"{name:<8}{str(a['eps']):>4}  {a['recall_k']:>3}/{a['recall_n']:<3} "
              f"{rec_s}   {a['fp_k']:>2}/{a['fp_n']:<3} "
              f"{fpr_s}   {fl['new_det']:>5}  {fl['new_fp']:>5}")
    print(f"\n→ {out_sum}")


if __name__ == "__main__":
    main()
