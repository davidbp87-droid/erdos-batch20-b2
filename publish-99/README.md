# Erdős #99 — diameter bounds with positive triangle margin, n = 20…26

**Outcome: PARTIAL (quantitative finite relaxation).** No proof, no
counterexample, no prize claim.

## Problem

Let A ⊆ ℝ², |A| = n, minimum distance 1, chosen to minimise diam(A). For
all sufficiently large n, must A contain a unit equilateral triangle?
(erdosproblems.com/99; prize $100 for a counterexample, $50 for a proof
[Er94b]; open; false for n = 4, the unit square.)

## Why a margin is needed

Without a margin the quantity
inf{diam P : min dist = 1, P has no unit equilateral triangle} equals the
ordinary minimum diameter D_n, by generic perturbation. So we bound instead,
for δ = 0.0297,

T_δ(n) = inf{ diam P : |P| = n, min dist ≥ 1,
               every triple has maximum edge ≥ 1 + δ }.

A bound on T_δ(n) says: even forbidding near-unit equilateral triangles
with a fixed positive margin, diameter this small is achievable. It does
not decide #99 for any n, since a diameter-minimiser could still be forced
to contain an exact unit triangle at a smaller diameter.

## Result

Explicit witnesses (integer coordinates in witnesses.json, scale 10⁶),
certified exactly (see Verification):

| n | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|----|----|----|----|----|----|----|
| T_0.0297(n) ≤ | 4.1166 | 4.3409 | 4.3926 | 4.5277 | 4.6300 | 4.8156 | 4.8156 |

The n = 25 witness is a 25-point subset of the n = 26 witness. For context,
Oler's bound gives D_n ≥ √((2√3/π)(n−1) + 3/4) − √3/2 ≈ 3.79 at n = 20,
so these bounds are not claimed optimal or near-optimal.

## Method

Numerical optimisation (search.py): triangular-lattice patch plus jitter,
Adam with smooth penalties for diameter (softmax over pairs), pairs closer
than 1.01, and triples whose maximum edge is below 1.04; then rescale so
the minimum distance is 1. Floating-point output was rounded to integer
coordinates at scale 10⁶; all claims are about the rounded rational points,
not the floating-point ones.

## Verification

verify.py (standard library only, exact integer/rational arithmetic):
for each witness, with mn/mx the min/max squared distances and tr the
minimum over triples of the maximum squared edge, it checks
mx/mn ≤ bound² and tr/mn ≥ 1.0297² as exact fractions. Negative controls
(a near-unit equilateral triangle; a collapsed pair) are rejected.

## Novelty check (24 December 2026)

Searched Erdős Problem a Day, arXiv, Zenodo/DataCite and the web for #99
finite margin bounds. Recent partial work found: closed-form triangle-free
constructions for n = 15 (diameter ≈3.5133, numerical witness 3.492586 with
triple margin > 1.0636) and n = 19 (diameter ≤ √6+√2 ≈ 3.8637), reviewed
21 Dec 2026; a verified quantitative relaxation giving many near-unit
triples in minimisers for large n; structural preprints (Dec 2026). No
published T_δ table for n = 20…26 with a fixed positive margin was found.

## Files

- `search.py` — numerical search. `verify.py` — exact verifier.
- `witnesses.json` — integer coordinates and claimed bounds.
- `SHA256SUMS`, `SUBMISSION.md`.

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) under the direction of
David Balsa, who authorised the work and did not personally check the
mathematics. No peer review. Publication consent: yes.
