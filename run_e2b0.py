#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""E2b-0：先验一次「按输出推 ℓ」值不值得做。

E2a 的结论是轨迹级幅度不可分离；当时把 7 条单边误报归因于"多输出耦合"，
并计划做 E2b（为 allow 集里每个输出各推一个 ℓ）。本脚本先验这个归因是否成立：

  对 7 条单边误报的 spec，逐输出算正确实现的最大差异段，
  并检查 allow 集里有几个输出、超出 ℓ 的是不是"非主输出"。

若超出集中在非主输出 → E2b 有意义；若主输出本身就超 → 按输出推也救不了。

产物：eval/e2b0_summary.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "eval"))

from stlang import parse                                    # noqa: E402
from engine import run, diff_outputs                        # noqa: E402
from run_rq import load_spec, CYCLE_MS                      # noqa: E402
from magband import blocks                                  # noqa: E402

SPECS = ["pulse_stretch", "gate_hold_1500ms", "gate_hold_1s",
         "tonof_on_1000ms", "tonof_on_1200ms", "tonof_on_1500ms",
         "tonof_delay"]


def main():
    rows = []
    for spec in SPECS:
        ctx = load_spec(spec)
        ell = None
        for r in ctx["reqs"]:
            if "shape" in r:
                ell = int(r["shape"]["len"])
                break
        mod = parse(open(os.path.join(HERE, "corpus_auto", spec, "good.st"),
                         encoding="utf-8").read())
        per, worst = {}, None
        for i, tr in enumerate(ctx["traces"]):
            o1, _ = run(ctx["orig"], tr, CYCLE_MS)
            o2, _ = run(mod, tr, CYCLE_MS)
            b = blocks(diff_outputs(o1, o2))
            for (v, _c), ln in b.items():
                if ln > per.get(v, 0):
                    per[v] = ln
                    if worst is None or ln > worst[0]:
                        worst = (ln, i, v, _c)
        allow = ctx["clauses"][0]["allow"] if ctx["clauses"] else []
        primary = [v for v in per if v in allow]
        exceed = {v: per[v] for v in primary if ell is not None and per[v] > ell}
        rows.append({
            "spec": spec, "ell": ell, "allow": allow,
            "per_output_max_run": per,
            "n_outputs_with_diff": len(per),
            "exceeds_ell": exceed,
            "excess_on_primary_output": bool(exceed),
            "worst": {"run": worst[0], "trace": worst[1], "var": worst[2],
                      "start": worst[3]} if worst else None,
        })
        print(f"{spec:<20} ell={ell:<4} allow={len(allow)} 逐输出={per} 超 ℓ={exceed}")

    summary = {
        "n_specs": len(rows),
        "n_single_output": sum(1 for r in rows if len(r["allow"]) == 1),
        "n_exceed_on_primary": sum(1 for r in rows if r["excess_on_primary_output"]),
        "rows": rows,
    }
    with open(os.path.join(HERE, "eval", "e2b0_summary.json"), "w",
              encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    print(f"\n单输出 spec {summary['n_single_output']}/{len(rows)}；"
          f"主输出本身就超 ℓ 的 {summary['n_exceed_on_primary']}/{len(rows)}")
    print("→ eval/e2b0_summary.json")


if __name__ == "__main__":
    main()
