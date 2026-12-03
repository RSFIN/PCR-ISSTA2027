# Order-wording study (negative result)

The paper reports a boundary, not a lever. This note records the experiment
behind that sentence so the claim can be checked rather than taken on trust.

## Design

Three order pairs. In each pair the **change is held fixed** and only the
wording is degraded (object / condition / exception named or not). Both arms
are judged against the same compiled licence, with the same traces and the same
three models, ten samples per arm: 3 pairs x 2 arms x 3 models x 10 = 180
calls, plus 60 for the protection pair below.

## Result

| pair | change | amb VIOLATED | clear VIOLATED |
|---|---|---|---|
| gate_hold | timer constant | 0/30 | 0/30 |
| pump_softstart | soft-start delay | 0/30 | 0/30 |
| clamp_only | relax `yClamp`, hold `yPress`/`yAlarm` | 0/30 | 1/30 |
| interlock_clamp | **different branches** | 29/30 | 0/30 |

## Why the last row is not a clarity effect

The two orders compile to the same `(A,G,W)` but authorise different branches:
the ambiguous order licenses the **manual** branch, the clarified one the
**automatic** branch with the manual branch unchanged. Models follow each
literally, and the licence flags the manual branch when it fires outside the
guard. The 6/6 -> 0/10 contrast in the paper is this semantic difference, not a
wording effect; a three-model replication gives 29/30 -> 0/30.

## Files

- `eval/clarity_20261203.tsv` - per-pair counts.
- `eval/clarity_runs_20261203.jsonl` - one row per call (pair, arm, model,
  sample, verdict, tokens).
- `_t3/clarity/` (working tree) - the order texts, rubric, and raw responses.

## What the experiment supports

Wording selects *which* reading the model implements; the licence decides
whether that reading is in scope. When the change was held fixed, three pairs
(including one with sibling protection outputs) showed no effect on the
over-edit rate. The paper therefore withdraws the claim that order clarity is a
lever on over-edit rate.
