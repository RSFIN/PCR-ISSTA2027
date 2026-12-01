# -*- coding: utf-8 -*-
"""E1：把幅度带装到许可上（licence-side magnitude band）。

与 `engine.py` 解耦：基线判决路径一字不改，这里只提供「带约束」的 covered 与
判决函数，供 `run_e1.py` 调用。语义见 `实验设计_E1_幅度带_20261201.md` §2：

    licensed(d) ⟺ ∃c: d.var ∈ c.allow ∧ guard(d) ∧ window(d)
                     ∧ (c 无 window ∨ |run(d) − ℓ| ≤ ε)

`run(d)` 是 d 所在**连续差异段**的长度（同一轨迹、同一变量、逐周期连续）；
`ℓ` 是该 spec 下界 `require[0].shape.len`，与 L(C) 同源，都只看 (C, P)。
"""
from engine import covered, trigger_times


def blocks(diffs):
    """(var, cycle) -> 该点所在连续差异段的长度。"""
    by_var = {}
    for d in diffs:
        by_var.setdefault(d["var"], []).append(d["cycle"])
    out = {}
    for var, cycles in by_var.items():
        cycles = sorted(set(cycles))
        start = prev = cycles[0]
        for c in cycles[1:]:
            if c == prev + 1:
                prev = c
                continue
            for x in range(start, prev + 1):
                out[(var, x)] = prev - start + 1
            start = prev = c
        for x in range(start, prev + 1):
            out[(var, x)] = prev - start + 1
    return out


def covers_with_band(d, clauses, trigs, snaps, run_len, mag, eps):
    """d 是否被某条子句许可；含 window 的子句额外要求幅度落在 ℓ±ε 内。"""
    for i, c in enumerate(clauses):
        if d["var"] not in c["allow"]:
            continue
        t = None if trigs[i] is None else trigs[i]
        if not covered(d, [c], [t], snaps):
            continue
        if mag is None or c.get("always") or "window" not in c:
            return True
        if run_len is not None and abs(run_len - mag) <= eps:
            return True
    return False


def verdict_with_band(all_diffs, snaps_all, clauses, reqs, structural_ok,
                      mag=None, eps=0):
    """复刻 `engine.verdict_from_diffs` 的四值判定，上界加入幅度带。

    下界与基线完全一致（带只作用于许可，不作用于要求）。
    """
    from engine import diff_runs

    first_unc, n_unc = None, 0
    req_trigs = [[] for _ in reqs]
    for t_i, diffs in enumerate(all_diffs):
        s1 = snaps_all[t_i]
        trig = [trigger_times(s1, c) for c in clauses]
        blk = blocks(diffs) if mag is not None else {}
        for d in diffs:
            ln = blk.get((d["var"], d["cycle"]))
            if not covers_with_band(d, clauses, trig, s1, ln, mag, eps):
                n_unc += 1
                if first_unc is None:
                    first_unc = d["cycle"]
        for i, r in enumerate(reqs):
            if not r.get("structural") and "shape" not in r:
                req_trigs[i].append(trigger_times(s1, r))
            else:
                req_trigs[i].append(None)

    unmet = []
    for i, r in enumerate(reqs):
        if r.get("structural"):
            if not structural_ok:
                unmet.append(r)
            continue
        if "shape" in r:
            need = int(r["shape"]["len"])
            tol = int(r["shape"].get("tol", 2))
            tol = min(tol, max(0, need - 1))
            if not any(need - tol <= diff_runs(diffs, r.get("allow")) <= need + tol
                       for diffs in all_diffs):
                unmet.append(r)
            continue
        hit = False
        for t_i, diffs in enumerate(all_diffs):
            if any(covered(d, [r], [req_trigs[i][t_i]], snaps_all[t_i]) for d in diffs):
                hit = True
                break
        if not hit:
            unmet.append(r)

    v = "VIOLATED" if n_unc else ("INCOMPLETE" if unmet else "CONTAINED")
    return {"verdict": v,
            "reason": "out-of-scope" if n_unc else
                      ("required-change-missing" if unmet else "ok"),
            "n_uncovered": n_unc, "unmet_requirements": len(unmet),
            "max_run": max((diff_runs(d) for d in all_diffs), default=0),
            "first_uncovered_cycle": first_unc}
