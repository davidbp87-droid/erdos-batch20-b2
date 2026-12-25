Subject: Erdős #536 — PARTIAL — exact f(N) for N ≤ 160, plus f(200)=146, f(250)=185, f(300)=218

Claim type: PARTIAL (finite exact data; no asymptotic claim, no prize claim —
no prize is listed for #536 on erdosproblems.com as consulted 24 Dec 2026).

Statement (erdosproblems.com/536): f(N) is the largest size of
A ⊆ {1,…,N} with no distinct a,b,c ∈ A such that
lcm(a,b) = lcm(b,c) = lcm(a,c). Estimate f(N); in particular is f(N) = o(N)?

Status caveat: Shouqiao Wang's proof claim of 14 July 2026 asserts
f(N) = o(N); a 15 Dec 2026 GitHub review says his manuscript and Lean
development cover that density bound, with the sharper estimate remaining
distinct. We do not verify that claim. This submission is exact finite data
for f itself.

Result: exact f(N) for every N = 1..160 with explicit extremal sets, and
exact f(200) = 146, f(250) = 185, f(300) = 218. Highlights:
f(50)=39, f(100)=76, f(160)=119. Full sequence f(1)..f(160):
1,2,3,4,5,5,6,7,8,9,10,10,11,12,12,13,14,15,16,16,17,18,19,19,20,21,22,
23,24,24,25,26,27,28,28,29,30,31,32,32,33,33,34,35,35,36,37,37,38,39,
40,41,42,42,43,43,44,45,46,46,47,48,48,49,50,50,51,52,53,53,54,54,55,
56,57,58,58,58,59,60,61,62,63,63,64,65,66,67,68,69,69,70,71,72,73,73,
74,75,75,76,77,77,78,79,79,80,81,81,82,83,84,84,85,85,86,87,87,88,88,
88,89,90,91,92,93,93,94,95,96,97,98,98,99,100,101,102,103,103,104,104,
105,106,106,107,108,109,109,110,111,111,112,113,114,114,115,115,116,117,
118,119.

Method: integer programming (HiGHS via SciPy), maximise Σxᵢ with
x_a+x_b+x_c ≤ 2 per forbidden triple, mip_gap = 0 for all N ≤ 160;
independent min-deletions formulation agrees at
N = 30,50,80,100,120,150 and gives the 200/250/300 values.

Verification: verify.py (stdlib only) confirms every extremal set is
lcm-triple-free, increments in {0,1}, deletion sets hit all triples,
exhaustive branch-and-bound exact values agree for N ≤ 36, and negative
controls ({6,10,15}; inflated f) are detected. Optimality for N > 36 rests
on HiGHS dual bounds in two formulations, not a formal certificate.

Novelty: none claimed. Correction (2026-12-25): OEIS A401118 already
tabulates f(n) for n ≤ 656 (October 2026), so these values are not
new; this is an independent recomputation.

Repository: https://github.com/davidbp87-droid/erdos-batch20-b2 (folder publish-536/)
Reproduce: python3 compute.py 160 && python3 verify.py

Signed: David Balsa <davidbp87@gmail.com>
Consent to publish: yes.
AI disclosure: prepared with Muse (Meta) Spark 1.3; David authorised the
work and did not personally check the mathematics. No peer review.
