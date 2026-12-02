# T3 annotation and the two-annotator κ

This note documents the human labels behind the agent sample (T3) and the
double-annotation check reported in Section 6.1.

## What the samples are

Each sample is a triple: a change order, the original Structured Text program,
and a patch written by an LLM agent that saw **only** the order and the
program -- never the compiled licence and never the reference implementation.
Patches come from two prompt arms (`bare`, `plain`) across model families.

Each patch is labelled into one of four classes:

| code | meaning |
|---|---|
| `IN` | every behavioural change is within what the order authorised |
| `OUT` | at least one change is not authorised (over-edit) |
| `PARTIAL` | the ordered change is missing or implemented incorrectly |
| `UNDEC` | the order is genuinely ambiguous, or the patch cannot run |

`OUT` is the rare class: the agent sample is dominated by `IN` and `PARTIAL`.

## Two annotators

- **db-A** -- the original annotator, AI-assisted, produced the labels used in
  the main text. The A1 allow table and the L6 sample were labelled by db-A.
- **db-B** -- an independent second annotator who did **not** take part in
  method development. db-B blind-labelled a stratified set of 60 T3 cases
  (all OUT, all PARTIAL, plus a random sample of IN).

`db-A` and `db-B` are two different people who happen to share initials; the
codes are deliberately distinct so that no reader mistakes the check for a
test--retest by one person.

## Result

| quantity | value |
|---|---|
| cases | 60 (IN 38 / PARTIAL 20 / OUT 2) |
| raw agreement | 60/60 = 100% |
| Cohen's κ (4 classes) | **1.00** (expected agreement 0.513) |
| Wilson 95% lower bound on agreement | 0.94 |

Per-case alignment is in `eval/kappa_20261202.csv` (`sample_id`, `human`,
`gold`, `match`). Both OUT cases were recovered; with only two OUT cases the
per-class estimate for that class is weak, which is why the paper says so.

## Scope

This closes the two-person check for the 60-case T3 sample only. The A1 allow
table (96 rows) and the L6 sample (30 cases) remain single-annotator and
AI-assisted.
