# REVIEW9 — ISSTA 2027 external review (2026-12-14)

## Summary

The paper asks whether a PLC edit is **within the scope the work order granted**, not merely legal. It compiles an NL order into a three-field licence (allowed outputs × guard × window), decides containment by cycle-accurate differential execution over a fixed trace set, and returns Violated / Incomplete / Contained / Undetermined. On 96 programs and 522 cases it reports 85.4% corpus-wide recall (92.3% on the statically expressible layer) at 0/86 false alarms, and argues that the licence — not the engine or the model — is the primary lever on the recall/FPR trade-off.

## Strengths

1. Novel, well-motivated framing: "should this edit have landed here?" as an executable procedure, with the work order as the unit of verification (Table 1).
2. Unusually disciplined methodology: four-valued labels fixed before experiments, three units of analysis, input distribution as part of the method, cluster bootstrap, Holm-corrected tests.
3. Honest negative results: two LLM baselines beat it on accuracy, the lower bound adds no recall, five orthogonality criteria failed, completeness is bounded by k.
4. Reproducible artefact: `reproduce.py --full` recomputes every Section 5 number in ~4 minutes and exits non-zero on drift.

## Weaknesses

1. **Zero-FA oracle is near-tautological.** The 0/86 controls are hand-written from the same sentence the licence is compiled from, so licence and ground truth share a source. Relabel the claim ("the compiler does not under-read the order") and report how many controls would flip under an independently written reference.
2. **External validity argued by mechanism.** 87/96 programs are self-built; 9% upstream. The OSCAT probe (9 units, 13/16) is too small. Scale the probe or downgrade C2 to "observed in this corpus".
3. **Cost boundary rests on a point estimate.** 4.3% prevalence (17/395) drives Table 4/Fig. 4; 8 of 17 are clean, and the Wilson bound spans 1.9–18.5×. Lead with the range; state the boundary is illustrative.
4. **Magnitude dimension is unenforced** and is the largest miss source (23 trigger, 13 always). Enforcing it buys 11 detections for 24 false alarms. Report a documented magnitude-enforced configuration on the 31 event-window programs.
5. **Human element thin.** Two interviews; A1 (96 rows) and L6 (30 cases) each single AI-assisted annotator. Add a second annotator for L6 and report agreement.

## Questions

1. For the 13 always-contract misses, what change to the licence formalism captures them without new false alarms — a fourth field or a different R(C)?
2. If an independent engineer rewrote the 86 references without seeing the licence, how many would be flagged Violated?
3. Where will prevalence sit in deployment, and is 8.4× robust to the agent-sample uncertainty?
4. Are B_TRIG-style no-number orders common in the interviews, and does the 92.3% claim layer over-represent real orders?
5. Do the 5/80 comment/rename patches that pass rename a variable the dependency closure should have caught?

## Minor

- `UndeteRmined` / `be havioural` / `re port` etc. are PDF text-layer/hyphenation artefacts; verify source.
- §6.4 "may ship either version" — state which version ships.
- Table 3 caption "8 members" vs 10 rows — add a one-line note on the reference arm.
- §5.9.2 "no configuration reaches 95% at 1% FPR" — name the sub-1% points.
- References [2,4,9,29,37] dated 2026 — verify at camera-ready.
- Fig. 4 x-axis arrow at ~32× — consider log scale/inset.

## Overall

Strong, unusually honest, reproducible; the central claim is real but narrower than "zero false alarms" suggests. Weaknesses concentrate in external validity and oracle construction, both addressable in rebuttal or with modest ablations.

---

## Triage (author side)

- **W1 / W2 / W3 / W5**: already disclosed in §6.1 (0/86 bounds narrowness, not width), §6.3 (9/96, 5/9 port accounting), §5.9.4 (1.9–18.5×; "a choice, not a claim of superiority"), §6.1 (single annotator). The review asks for stronger framing / new human data, not corrections.
- **W4**: the counterfactual (11 detections / 24 false alarms) is already priced in §7.1; a "documented configuration" would be a new Table 3 row, not a new experiment.
- **Q5**: answered from existing data. The five passing comment/rename patches are all refactor/rewrite orders (`conveyor_fault_rewrite`, `indexer_edge_refactor`, `pump_valve_rewrite`, `refactor`, `stardelta_stage_rewrite`), renaming timer instances (`tonDb`, `rtPart`, `tonSoft`, `tonTrans`). For those orders R(C) requires a structural change, and a comment+rename is exactly that — correct releases, not gaps. This is now stated in §5.5.
- **Q1–Q4**: rebuttal material; Q2 and Q4 would need human data / a search-protocol paragraph.
