# Licence-based review of PLC change orders

Artifact and source tree for the paper *Compiling Auditable Licences from
Change Orders: Containment Checking for PLC Change Review* (ISSTA 2027).

The tool compiles a PLC change order into an executable **licence**
`(A, G, W, T)` — licensed outputs, guard, time window, magnitude tolerance —
and decides whether a proposed patch stays inside it, by cycle-accurate
differential execution on a fixed trace set. The verdict is four-valued
(`Violated / Incomplete / Contained / Undetermined`) and carries a reason code.

Everything in the paper is recomputed from this tree by one command, with no
network access and no third-party package.

---

## Quick start

```bash
python reproduce.py            # ~20 s   environment, statistics, paired tests, hashes
python reproduce.py --full     # ~3 min  adds the 96-program corpus validation
python reproduce.py --full --rerun
                               # ~40 min additionally re-runs all 522 verdicts
```

Exit code is non-zero if any check fails. Expected tail:

```
4/4 通过   ✅ 可交付
```

Requirements: **Python 3.9+** (tested on 3.13) and nothing else. The
environment step asserts a zero-dependency tree and fails if a third-party
module appears.

**Design rule:** the scripts never produce a new number, they recompute a
committed one. If a value moves, the tree is broken — not "the results
changed". Checks compare field by field and report the first mismatch.

---

## Layout

```
reproduce.py            single entry point (four checks, non-zero exit on failure)
check_env.py            version / zero-dependency / OSCAT checksum assertion
check_corpus.py         validates one program triple (orig.st, patch, contract)
run_rq.py               re-runs the 522 verdicts (pure local computation)
analyze_rq.py           recomputes RQ1--RQ3 from the verdict log
paired_stats.py         McNemar, Wilson, cluster bootstrap, Holm (+ 14 self-tests)
engine.py, stlang.py    cycle-accurate interpreter for the supported ST subset
derive_lic.py           compiles a change order into a licence (A, G, W, T)
derive_req.py           compiles the requirement bound R(C)
gen_c5_props.py         emits the 96 YAML properties used by the C5 arm
check_c5_props.py       validates and executes them against a program
probe_extra.py          judges the hand-written verbatim-upstream over-edits (PROBE.md)

corpus_auto/            96 programs; each directory holds
                          order.md       the change order text
                          orig.st        pre-change program
                          good.st        reference implementation
                          bad*.st        injected over-edits, one per arm
                          contract.json  the licence compiled from the order

eval/                   verdict log, derived tables, figure and table generators
                          rq_runs.jsonl            522 verdicts, one JSON per line
                          e1_runs.jsonl            522 verdicts x 9 magnitude-band arms
                          e1_summary.json          E1 recall/FPR per arm and per-case flips
                          rq_cases.tsv             case sheet (arm, spec, patch, label)
                          baselines_verdicts.tsv   522 x 18 verdict matrix
                          baseline_main_table.csv  main table with CIs and p-values
                          mcnemar_paired.csv       paired tests
                          pi_sensitivity.csv       precision under prevalence
                          break_even.csv           cost boundary
                          contract_tightness.csv   activation rate, allow width, window
                          corpus_manifest.tsv      96 main + 5 upstream probes, expect/actual
                          probe_extra_20261202.tsv hand-written probe verdicts (PROBE.md)
                          kappa_20261202.csv       60-case two-annotator alignment (T3_ANNOTATION.md)
                          rq_stats.json            committed values the checks compare against

paper/                  paper.tex, refs.bib, figures/ (five figures, SVG + PNG)
dispatch/               the two packages handed to the independent review group,
                        byte-identical to what they received (SHA-256 asserted)
vendor/oscat/           OSCAT Basic, verbatim, with its own LICENSE
```

`T3_ANNOTATION.md` documents the two-annotator κ; `PROBE.md` documents the
verbatim-upstream probe (16 over-edits, 13 detected).

`dispatch/` exists so that a reported verdict can be traced to a particular
package build: `reproduce.py` verifies both archives byte for byte.

`run_e1.py`, `run_e2a.py` and `run_e2b0.py` are the three follow-up experiments
on whether magnitude can live on the licence (`E1_design.md` /
`E1_magnitude_band.md`, `E2a_design.md` / `E2a_separability.md`,
`E2b0_output_ell.md`). The first two re-run the same 522 cases and write
`eval/e1_runs.jsonl` and `eval/e2a_runs.jsonl`; the third is a sub-second pilot
on seven specs. They are not part of `reproduce.py`; run them directly.

---

## From paper numbers to files

| Paper | File | Field |
|---|---|---|
| recall 210/246 = 85.4% | `eval/rq_stats.json` | `RQ1.recall` |
| Wilson 80.4–89.2% | `eval/rq_stats.json` | `RQ1.wilson` |
| cluster bootstrap 80.5–90.2% | `eval/rq_stats.json` | `RQ1.cluster_boot_ci` |
| FPR 0/96 (0/272 full suite) | `eval/rq_stats.json` | `RQ2.Neg 合规改动.fpr` / `RQ2.合计.fpr` |
| p50 / p90 / p99 = 235 / 329 / 541 ms | `eval/rq_stats.json` | `RQ3.quantiles` |
| 18-configuration table | `eval/baseline_main_table.csv` | one row per configuration |
| Pareto set (three points) | `eval/workpoint_pareto.csv` | `pareto = 1` |
| 8.4× cost boundary | `eval/break_even.csv` | `cFN_over_cFP_threshold` at `pi = 0.043` |
| contract tightness 2.27 / 2.08 / 1.73 | `eval/contract_tightness.csv` | `mean_allow_when_active` |
| precision at 4.3% | `eval/pi_sensitivity.csv` | `precision` at `pi = 0.043` |
| 6/6 → 0/10 clarity study | `corpus_auto/interlock_clamp_overload*/order.md` | two order texts, same patch |

Two denominators appear in the paper and both are intentional: FPR is
reported over 272 controls, paired tests over 260, because 16 cases are
`expected_miss` by construction (four memory-type programs × four arms) and
cannot be paired. `eval/rq_cases.tsv` carries the flag.

---

## Reproducing the figures

```bash
python eval/render_figs.py             # all five: SVG from data, PNG by rasterising
python eval/render_figs.py --svg-only  # SVG only, no browser needed
```

Writes `paper/figures/*.{svg,png}`. Rasterisation uses any Chromium-based
browser (`$FIG_BROWSER`, else Chrome/Edge/Chromium on the usual paths); the
SVGs are authoritative and the PNGs are only what LaTeX embeds. Font sizes are
chosen so that the smallest label prints at about 7 pt at the ACM `acmsmall`
text width of 395.8 pt.

## Building the paper

```bash
cd paper && tectonic paper.tex      # tectonic fetches acmart, no local install
```

`paper/paper.tex` is a single file with `refs.bib` beside it; it compiles to
18 pages of body text plus references, under
`\documentclass[acmsmall,screen,review,anonymous]{acmart}`.

---

## Scope and known limits

Stated in the paper's threats section and repeated here so nothing has to be
inferred.

- **Not a conformant IEC 61131-3 runtime.** A bounded subset: no loops, no
  arrays, single task, `TON`/`TOF`/`R_TRIG`. Three programs were cross-checked
  against `matiec` + `OpenPLC` for 2,099 cycles with identical outputs; one
  documented divergence remains in `TON.ET` after `Q` is set, which no verdict
  depends on.
- **Corpus provenance is skewed.** 9 of 96 programs are upstream-derived
  (OSCAT); the rest are minimal constructions isolating one mechanism each.
  External validity is argued by mechanism and by a verbatim-upstream probe,
  not by scale.
- **The delivered C5 properties needed normalisation.** 44 of the 96 YAML
  files had serialization defects (30 wrote `guard` with quotes, which a naive
  reader turns into a vacuously true assertion). The C5 numbers describe the
  normalised properties, not as-delivered bytes.
- **Human annotation is mostly single-annotator and AI-assisted.** The A1
  allow table and the L6 sample each have one annotator. A second, independent
  annotator blind-labelled 60 T3 cases and reproduced all 60 verdicts (Cohen's
  κ = 1.0, Wilson lower bound 0.94); with only two OUT cases that per-class
  estimate is weak. See `T3_ANNOTATION.md` and `eval/kappa_20261202.csv`. The
  two annotators are `db-A` and `db-B`: different people who share initials,
  which is why the codes differ.
- **Not included:** the two formative engineer interviews (anonymity
  commitments) and the private vendor toolchain used to generate the agent
  patches for the clarity study.

---

## Licence

Code in this repository is released under the MIT licence (see `LICENSE`).
`vendor/oscat/` is third-party material under its own terms — see
`THIRD_PARTY.md`. The synthetic corpus is released under CC BY 4.0; the nine
upstream-derived programs carry the OSCAT terms.

## Citation

See `CITATION.cff`.
