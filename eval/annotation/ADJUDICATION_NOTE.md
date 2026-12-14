# C02–C04 correction: effect on the saved baseline matrix

Three controls were narrowed after adjudication (`guard_comp_unload_oil`,
`guard_pack_index_film`, `guard_stack_clamp_zone`). The old broad reference is
kept as `good_wide.st`.

## The corrected diff set is a subset

On the full 43-trace set (3 directed + 40 seeded random), for every trace the
set of `(cycle, output)` differences of the corrected reference is a subset of
the old one:

| spec | traces | subset violations | old diff points | new diff points |
|---|---|---|---|---|
| guard_comp_unload_oil | 43 | 0 | 7225 | 1687 |
| guard_pack_index_film | 43 | 0 | 7559 | 1956 |
| guard_stack_clamp_zone | 43 | 0 | 7572 | 1829 |

## What this implies for the saved baseline matrix

For any licence-based containment checker, `old diff ⊆ L` implies
`new diff ⊆ L`. Therefore a control that was CONTAINED under the old reference
is still CONTAINED under the corrected one. The saved FPRs for C1a, C1b, C2,
C3–C7 and C-SD on these three controls are **upper bounds**; the correction
cannot increase them. No re-run of those rows is needed.

The LLM rows (C-LS and the six L5 configurations) are not monotone: they read
the order and the patch, so a narrower patch can be judged differently for
reasons unrelated to the diff set. Their saved verdicts predate the correction;
any shift is bounded by 3/86 ≈ 3.5 points. They are marked as
"predicted on pre-adjudication patches" unless re-run.

## OURS

The three controls remain CONTAINED under the corrected references; the 40-patch
annotation probe is 40/40 CONTAINED. `reproduce.py --full` still reports
recall 85.37%.

## Re-run attempt (2026-12-14)

L5-QW-line was re-run on the three controls with the corrected patches
(qwen3.8-max, 3 trials per case). Three passes (initial, retry, and a retry
with timeout raised from 45 s to 180 s) still left 6 of 9 trials at
TRANSPORT_ERROR---78 HTTP attempts in total---so a majority could not be
formed for c0194 and c0403. The valid trials were all CONTAINED
(c0460: 2/2; c0403: 1/1); none was VIOLATED. A one-line ping to the same
endpoint returns 200, so this is request-specific, not a key or quota failure.

Because the UNDETERMINED cells are transport failures rather than model
abstentions, they are **not** written into the matrix: doing so would charge
the baseline with an error it did not make. The pre-adjudication verdicts for
the three rows are retained, with the 3/86 bound stated above.

C-LS was not re-run (same endpoint; the transport failures make a second
15-minute attempt unlikely to complete).
