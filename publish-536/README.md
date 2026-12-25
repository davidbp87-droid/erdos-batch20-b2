# Erdős #536 — exact values of f(N) for N ≤ 160, and f(200), f(250), f(300)

**Correction (2026-12-25):** OEIS A401118 already tabulates f(n)
for n ≤ 656 (October 2026), so the exact values below (N ≤ 160 and
200/250/300) are **not new**; this table is an independent
recomputation with explicit extremal sets.

**Outcome: PARTIAL (finite exact data).** This does not estimate f(N)
asymptotically and does not resolve Erdős #536.

## Problem

Let f(N) be the largest size of A ⊆ {1, …, N} with no distinct a, b, c ∈ A
such that lcm(a,b) = lcm(b,c) = lcm(a,c). Erdős #536 asks to estimate f(N),
in particular whether f(N) = o(N) (erdosproblems.com/536, last edited
29 April 2026; no prize is listed on the page consulted on 24 December 2026).

**Status caveat.** A proof claim by Shouqiao Wang, submitted 14 July 2026,
asserts f(N) = o(N) via cap sets in an F₃ cube; a GitHub review dated
15 December 2026 states that Wang's manuscript and a later Lean development
cover the same density bound, while the broader request for a sharper
estimate remains distinct. We do not verify that claim here. The finite
table below is exact data for the function itself, independent of the
asymptotic question.

## Result

Exact values f(N) for every N = 1, …, 160, each with an explicit extremal
set (table.json), plus exact spot values f(200) = 146, f(250) = 185,
f(300) = 218 (checks.json). Highlights:

| N | 10 | 20 | 30 | 40 | 50 | 60 | 80 | 100 | 120 | 140 | 160 | 200 | 250 | 300 |
|---|----|----|----|----|----|----|----|-----|-----|-----|-----|-----|-----|-----|
| f(N) | 9 | 16 | 24 | 32 | 39 | 46 | 60 | 76 | 88 | 104 | 119 | 146 | 185 | 218 |

Full sequence f(1), …, f(160):
1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10, 10, 11, 12, 12, 13, 14, 15, 16, 16, 17,
18, 19, 19, 20, 21, 22, 23, 24, 24, 25, 26, 27, 28, 28, 29, 30, 31, 32,
32, 33, 33, 34, 35, 35, 36, 37, 37, 38, 39, 40, 41, 42, 42, 43, 43, 44,
45, 46, 46, 47, 48, 48, 49, 50, 50, 51, 52, 53, 53, 54, 54, 55, 56, 57,
58, 58, 58, 59, 60, 61, 62, 63, 63, 64, 65, 66, 67, 68, 69, 69, 70, 71,
72, 73, 73, 74, 75, 75, 76, 77, 77, 78, 79, 79, 80, 81, 81, 82, 83, 84,
84, 85, 85, 86, 87, 87, 88, 88, 88, 89, 90, 91, 92, 93, 93, 94, 95, 96,
97, 98, 98, 99, 100, 101, 102, 103, 103, 104, 104, 105, 106, 106, 107,
108, 109, 109, 110, 111, 111, 112, 113, 114, 114, 115, 115, 116, 117,
118, 119.

## Method

Integer programming (HiGHS via SciPy `milp`), two formulations:

1. Maximise Σxᵢ subject to x_a + x_b + x_c ≤ 2 for every forbidden triple
   (distinct a, b, c ≤ N with equal pairwise lcms). Solved for all
   N ≤ 160 to mip_gap = 0 (three rows record gap ≈ 3–7×10⁻¹⁶, floating
   point zero, with dual bound exactly f(N)).
2. Minimise deletions hitting every forbidden triple, for
   N ∈ {30, 50, 80, 100, 120, 150, 200, 250, 300}; implied f(N) agrees
   with formulation 1 wherever both were run.

`compute.py` regenerates table.json and checks.json; `compute.log` is the
log of the run that produced the shipped data (24 December 2026).

## Verification

`verify.py` (Python standard library only, ~20 s) checks from the definition:
every stored set is lcm-triple-free with the claimed size; increments of f
lie in {0, 1}; every deletion set hits all forbidden triples and the
remaining set is valid; **exact f(N) by exhaustive branch-and-bound agrees
for all N ≤ 36**; negative controls (the triple {6, 10, 15}, whose pairwise
lcm is 30, and an inflated table value) are detected.

Honest limitation: optimality for N > 36 rests on the HiGHS dual bounds
(mip_gap = 0 in both formulations), not on a formal certificate.

## Novelty check (24 December 2026)

Correction (2026-12-25): OEIS A401118 already gives f(n) for
n ≤ 656 (October 2026); the original search by initial values missed
it. The values here are therefore not new and no novelty is claimed:
this is an independent recomputation. Known context: Abbott–Gardner
lower bound (1−o(1))(log log N)N/log N; comment-thread upper bounds down to
≈0.7845N (computer-assisted); Wang's f(N) = o(N) claim above.

## Files

- `compute.py`, `verify.py` — regeneration and independent verification.
- `table.json`, `checks.json` — values, extremal/deletion sets, solver bounds.
- `compute.log` — run log. `SHA256SUMS` — hashes. `SUBMISSION.md` — text
  prepared for Erdős Problem a Day.

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) under the direction of
David Balsa, who authorised the work and did not personally check the
mathematics. No peer review. Publication consent: yes.
