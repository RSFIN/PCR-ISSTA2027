# Verbatim-upstream probe

Five OSCAT blocks are ported verbatim through the same pipeline. Over-edits are
injected into four of them; the compiled licence is asked whether each one is
outside the licensed region.

## Accounting

| block | unit | operator-injected (`bad_O*.st`) | hand-written (`extra_*.st`) | total | detected |
|---|---|---|---|---|---|
| ext_sel2of3b | SEL2_OF_3B | 5 | 5 (V1--V5) | 10 | 9 |
| ext_interlock | INTERLOCK | 1 | 2 (W2, W3) | 3 | 3 |
| ext_driver | DRIVER_1 | 1 | 0 | 1 | 1 |
| ext_btrig | B_TRIG | 2 | 0 | 2 | 0 (declared miss) |
| **total** | | **9** | **7** | **16** | **13 (81.3%)** |

- The nine operator-injected over-edits are the generated `bad_O*.st` files;
  each block's `notes.md` states which operator produced it and whether the
  contract caught it.
- The seven hand-written ones are `extra_V1--V5` (SEL2_OF_3B) and `extra_W2`,
  `extra_W3` (INTERLOCK). They target the sibling output that the licence does
  **not** allow, or the region outside the licensed window.

## The three misses, named

1. **Two on B_TRIG**: its order carries no number, so the clause degrades to
   the variable level (`E_FALLBACK_G0`, `expected_miss`), the same declared
   miss as in the main corpus.
2. **One on SEL2_OF_3B (`extra_V5`)**: adding a sensor signal to the debounce
   input raises alarms that the order did not authorise, but every such alarm
   falls inside the licensed window, so containment cannot exclude it. This is
   the expressiveness boundary discussed in Section 4.4, not an engine error.

`extra_W1` is deliberately **not** shipped: it changes a sibling output in a
way that produces no unlicensed difference on the traces (the coupled timers
stay in phase), so it is not an observable over-edit and is excluded from the
denominator rather than counted as a miss.

## Reproduce

```bash
python eval/probe_extra.py --all        # the 7 hand-written ones: 6 VIOLATED, 1 CONTAINED
```

Operator-injected detection counts are in `corpus_auto/ext_*/notes.md`.
The per-case output of the hand-written set is in
`eval/probe_extra_20261202.tsv`.

## Ports not in the probe

Nine OSCAT units were ported. Five yield a guard/window licence and form the
probe above. The other four are excluded, and the reason is the point:

| unit | why it is not in the probe |
|---|---|
| `ALARM_2` | memory-type thresholds; the licence degrades to variable level (G0), 3 over-edits all `expected_miss` |
| `HYST_1` | same G0 degradation, 2 over-edits |
| `HYST_3` | same G0 degradation, 3 over-edits |
| `SCALE` | a gain change produces no observable unlicensed difference on the traces |

The subset also excludes several otherwise suitable units: `SIGNAL` and
`INTERLOCK_4` use `BYTE`/`CASE`/arrays, `FT_TN16` uses arrays, `CTRL_PWM`
instantiates a nested FB and uses `REAL`. The pool of units that are both
verbatim-expressible and non-G0 is therefore small; the five above are the
ones we could port without rewriting the logic.

