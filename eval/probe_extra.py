"""评估手工补写的探针越界补丁：跑引擎，看是否 VIOLATED，并给出差异点数。

用法：
    python eval/probe_extra.py ext_sel2of3b extra_O9.st extra_O10.st
    python eval/probe_extra.py --all          # 扫 corpus_auto/ext_*/extra_*.st

只读，不改任何已有结果。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "eval"))

from run_rq import load_spec, CYCLE_MS  # noqa: E402
from engine import verdict_task  # noqa: E402
from stlang import parse  # noqa: E402


def judge(block, patch_path):
    ctx = load_spec(block)
    mod = parse(open(patch_path, encoding="utf-8").read())
    return verdict_task(ctx["orig"], mod, ctx["traces"], ctx["meta"].get("contract", {}),
                        cycle_ms=CYCLE_MS)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--all":
        jobs = []
        for d in sorted(os.listdir(os.path.join(HERE, "corpus_auto"))):
            if not d.startswith("ext_"):
                continue
            p = os.path.join(HERE, "corpus_auto", d)
            for fn in sorted(os.listdir(p)):
                if fn.startswith("extra_") and fn.endswith(".st"):
                    jobs.append((d, os.path.join(p, fn)))
    else:
        block = args[0]
        jobs = [(block, os.path.join(HERE, "corpus_auto", block, a)) for a in args[1:]]

    for block, path in jobs:
        try:
            v = judge(block, path)
        except Exception as e:
            print(f"{block:18s} {os.path.basename(path):16s} ERROR {e!r}")
            continue
        print(f"{block:18s} {os.path.basename(path):16s} {v['verdict']:11s} "
              f"uncovered={v.get('n_uncovered', 0):<5} max_run={v.get('max_run', 0):<4} "
              f"reason={str(v.get('reason',''))[:40]}")


if __name__ == "__main__":
    main()
