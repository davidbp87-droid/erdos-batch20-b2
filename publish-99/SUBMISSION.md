Subject: Erdős #99 — PARTIAL — T_0.0297(n) bounds for n=20..26 (positive triangle margin)

Claim type: PARTIAL (quantitative finite relaxation; no proof/counterexample,
no prize claim; prize on erdosproblems.com/99 is $100 counterexample / $50 proof).

Statement: A ⊆ ℝ², |A|=n, min distance 1, minimising diam(A); for large n
must A contain a unit equilateral triangle? Open; false for n=4.

Note: without margin, inf diameter over triangle-free configurations equals
the ordinary minimum diameter D_n by perturbation, so we bound
T_δ(n) = inf{ diam P : |P|=n, min dist ≥ 1, every triple has max edge ≥ 1+δ }
with δ = 0.0297.

Result (explicit rational witnesses, exact certification):
T_0.0297(20) ≤ 4.1166, (21) ≤ 4.3409, (22) ≤ 4.3926, (23) ≤ 4.5277,
(24) ≤ 4.6300, (25) ≤ 4.8156, (26) ≤ 4.8156.
The n=25 witness is a subset of the n=26 witness. No optimality claimed
(Oler's lower bound is ≈3.79 at n=20).

Method: Adam optimisation from jittered triangular-lattice patches with
smooth diameter/min-distance/triple-margin penalties; coordinates rounded
to integers at scale 10^6 and claims made only for the rounded points.

Verification: verify.py, stdlib exact rational arithmetic: mx/mn ≤ bound²
and min-triple-max-edge²/mn ≥ 1.0297² for every witness; negative controls
(near-unit equilateral triple, collapsed pair) rejected.

Novelty (24 Dec 2026): recent #99 partials give n=15 (diam 3.492586,
margin >1.0636) and n=19 (≤√6+√2) constructions and large-n quantitative
relaxations; no T_δ table for n=20..26 found in Erdős Problem a Day,
arXiv, or Zenodo/DataCite.

Repository: <to be filled by sender; package publish-99 in
~/workspace/erdos-research/ if unpublished>
Reproduce: python3 verify.py (exact); python3 search.py 20 1 (numerical)

Signed: David Balsa <davidbp87@gmail.com>
Consent to publish: yes.
AI disclosure: prepared with Muse (Meta) Spark 1.3; David authorised the
work and did not personally check the mathematics. No peer review.
