# Erdős #41 — a 13-mark B₃ set of diameter 1200: D(13) ≤ 1200

**Outcome: PARTIAL (finite witness).** No asymptotic claim; the liminf
question of #41 is untouched and no prize is claimed.

## Problem

Let A ⊆ ℕ be infinite with all triple sums a+b+c distinct aside from
trivial coincidences (an infinite B₃ set). Is
liminf |A ∩ {1,…,N}| / N^{1/3} = 0? (erdosproblems.com/41; prize $500;
open; the page notes it cannot be resolved by a finite computation.
Even h is settled by Nash/Chen; h = 3 is open.)

Finite auxiliary quantity: D(k) = min{max A − min A : A a B₃ set, |A| = k}
(OEIS A227358; inverse function A387704). Recent asymptotic partial bounds
for #41 (liminf < 53/46, Voskresenskii, Zenodo 21 Dec 2026; < 1.13855,
Erdős Problem a Day PARTIAL, 22 Dec 2026) are unaffected by finite data.

## Result

A = {0, 53, 77, 164, 203, 469, 628, 809, 940, 1159, 1163, 1189, 1200}
is a B₃ set: its C(15,3) = 455 triple sums with repetition are pairwise
distinct. Hence **D(13) ≤ 1200**, equivalently a B₃ set of 13 marks exists
inside {1,…,1201}. No optimality is claimed; D(13) is certainly smaller.

## Novelty check (24 December 2026)

OEIS A227358 published values end at k = 11, D(11) = 445. A verified Erdős
Problem a Day submission (23/24 Dec 2026, filed under the sibling problem
#241) gave the first published D(12) ≤ 670 witness
{0,2,12,91,156,387,445,558,631,642,667,670}. Searches of OEIS (incl.
b-files), Erdős Problem a Day, arXiv and Zenodo/DataCite on 24 Dec 2026
found no published value or witness for D(13); to our knowledge this is
the first published 13-mark B₃ witness. (The D(12) authors' 30-hour tabu
search suggests D(13) well below 1200 is reachable with more compute.)

## Method

Simulated annealing (search.c) on 13 marks with endpoints fixed at 0 and
D = 1200, cost = number of colliding pairs of triple sums, focused moves
on elements involved in collisions, cyclic reheating, restart-from-best
with perturbation. Found at iteration 18,588,890, seed 777
(`./b3b 13 1200 200000000 777 1.2 0.02`); see search.log. Attempts at
D = 1000 reached cost 2 in the time available and are not claimed.

## Verification

verify.py (standard library): enumerates all 455 triple sums of A and
checks distinctness; verifies the published D(12) ≤ 670 set as an external
positive control; negative controls (13-term AP, colliding perturbations
of A) are rejected.

## Files

- `search.c` — annealing search (gcc -O2 -o b3b search.c -lm).
- `verify.py`, `search.log`, `SHA256SUMS`, `SUBMISSION.md`.

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) under the direction of
David Balsa, who authorised the work and did not personally check the
mathematics. No peer review. Publication consent: yes.
