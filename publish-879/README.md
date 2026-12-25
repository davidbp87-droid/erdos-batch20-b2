# Erdős #879 — exact G(N) at N = 20000, 50000, 100000

**Outcome: PARTIAL (finite exact values).** No asymptotic claim.

## Problem

Let G(N) be the maximum sum of a pairwise coprime subset of {1, …, N}.
Erdős #879 asks for the size of G(N) / its deficit below the benchmark
1 + Σ_{p≤N} p + N·π(√N) (erdosproblems.com/879; no prize was listed in the
sources consulted on 24 December 2026). Recent work (Chen, Dec 2026)
relates a power saving in the deficit to zero-free regions for ζ; the
asymptotic question is open.

## Result

Exact values (optimal sets in results.json), all solved to mip_gap = 0:

| N | G(N) | deficit Δ(N) = 1+Σ_{p≤N}p+Nπ(√N) − G(N) |
|---|------|--------------------------------------------|
| 1000 | 85,685 | 1,443 |
| 5000 | 1,636,901 | 6,236 |
| 10000 | 5,972,790 | 13,607 |
| **20000** | **21,825,995** | **25,197** |
| **50000** | **123,340,388** | **72,921** |
| **100000** | **460,762,887** | **133,651** |

At each of these N some optimal set contains no integer with ≥3 distinct
prime factors, i.e. G(N) = G_{≤2}(N) at N ∈ {20000, 50000, 100000} as well.

## Novelty check (24 December 2026)

Classical values G(10)=30, G(30)=193, G(100)=1356 (Project Euler 355
statement). An Erdős Problem a Day working report (July 2026) proved
G(n) = G_{≤2}(n) for all n ≤ 5000 and tabulated G(10000) = 5,972,790,
which our computation reproduces exactly. Searches of OEIS, Erdős Problem
a Day, arXiv and Zenodo/DataCite on 24 Dec 2026 found no published exact
values at N = 20000, 50000 or 100000. (Project Euler 355 asks for
Co(200000); we make no claim there.)

## Method

Integer programming (HiGHS via SciPy): variables x_m for 2 ≤ m ≤ N,
constraint Σ_{p|m} x_m ≤ 1 for every prime p ≤ N, maximise Σ m·x_m, plus
the element 1. compute.py regenerates results.json; compute.log is the
shipped run (24 Dec 2026, ≤10 s per value).

## Verification

verify.py (standard library): every stored set is pairwise coprime
(disjoint prime supports), sums to G(N), and has max ω ≤ 2; agreement with
G(10), G(30), G(100), G(10000) above; exhaustive subset search exact for
N ≤ 22; negative controls (non-coprime set, inflated G) detected.
Optimality at N = 20000, 50000, 100000 is now certified exactly
(2026-12-25, reviewer hint): `prices.json` gives nonnegative integer
prices y_p for primes p <= N (880 / 1987 / 3026 nonzero) such that,
with z_m = max(0, m - sum_{p|m} y_p), one has
1 + sum_p y_p + sum_{m>=2} z_m = G(N) exactly. For any pairwise coprime
A, sum_{m in A, m>=2} m <= sum_{m in A} (sum_{p|m} y_p + z_m)
<= sum_p y_p + sum_m z_m, since each prime divides at most one member
of A. `verify_prices.py` (stdlib, exact integer arithmetic, negative
control included) checks the equality; combined with the optimal sets
this certifies G(N) without trusting HiGHS. The prices are an integer
optimal LP-dual solution (the LP relaxation is tight at these N).

## Files

- `compute.py`, `verify.py`, `results.json`, `compute.log`,
  `prices.json`, `verify_prices.py` (exact optimality certificate),
  `SHA256SUMS`, `SUBMISSION.md`.

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) under the direction of
David Balsa, who authorised the work and did not personally check the
mathematics. No peer review. Publication consent: yes.
