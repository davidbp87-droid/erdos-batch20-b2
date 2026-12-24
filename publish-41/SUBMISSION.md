Subject: Erdős #41 — PARTIAL — first published 13-mark B₃ witness, D(13) ≤ 1200

Claim type: PARTIAL (finite witness; liminf question untouched, no prize
claim; prize for #41 is $500 per erdosproblems.com/41).

Statement: infinite B₃ set A ⊆ ℕ (triple sums a+b+c distinct up to
permutation); is liminf |A∩[1,N]|/N^{1/3} = 0? Open, even h settled
(Nash/Chen). Finite auxiliary: D(k) = min diameter of a k-mark B₃ set
(OEIS A227358).

Result: A = {0,53,77,164,203,469,628,809,940,1159,1163,1189,1200} is B₃
(all 455 triple sums with repetition distinct), so D(13) ≤ 1200.
No optimality claimed.

Novelty (checked 24 Dec 2026): A227358 ends at D(11)=445; first published
D(12) ≤ 670 witness appeared 23/24 Dec 2026 (Erdős Problem a Day, under
#241). No D(13) value/witness found in OEIS incl. b-files, Erdős Problem
a Day, arXiv, or Zenodo/DataCite. Recent asymptotic bounds for #41
(liminf < 53/46; < 1.13855) are unaffected by this finite datum.

Method: simulated annealing with focused collision moves, reheating and
restart-from-best (search.c), seed 777, found at iteration 18,588,890.

Verification: verify.py (stdlib) enumerates the 455 sums; published
D(12)≤670 set as positive control; AP and colliding perturbations as
negative controls.

Repository: <to be filled by sender; package publish-41 in
~/workspace/erdos-research/ if unpublished>
Reproduce: python3 verify.py; gcc -O2 -o b3b search.c -lm &&
./b3b 13 1200 200000000 777 1.2 0.02

Signed: David Balsa <davidbp87@gmail.com>
Consent to publish: yes.
AI disclosure: prepared with Muse (Meta) Spark 1.3; David authorised the
work and did not personally check the mathematics. No peer review.
