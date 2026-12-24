Subject: Erdős #879 — PARTIAL — exact G(20000), G(50000), G(100000)

Claim type: PARTIAL (finite exact values; no asymptotic/prize claim; no
prize listed in sources consulted 24 Dec 2026).

Statement: G(N) = maximum sum of a pairwise coprime subset of {1..N};
estimate G(N) / its deficit below 1+Σ_{p≤N}p+Nπ(√N). Open asymptotically
(recent Dec 2026 work relates power saving to ζ zero-free regions).

Result: G(20000) = 21,825,995 (deficit 25,197);
G(50000) = 123,340,388 (deficit 72,921);
G(100000) = 460,762,887 (deficit 133,651).
Optimal sets stored; each has max ω ≤ 2, so G(N)=G_{≤2}(N) at these N.
Controls reproduced: G(100)=1356, G(10000)=5,972,790.

Novelty (24 Dec 2026): July 2026 Erdős Problem a Day report has
G=G_{≤2} for n≤5000 and G(10000); no exact 20000/50000/100000 values found
in OEIS, Erdős Problem a Day, arXiv, or Zenodo/DataCite.

Method: ILP (HiGHS), Σ_{p|m}x_m ≤ 1 per prime p, maximise Σm·x_m,
mip_gap = 0. Verification: verify.py (stdlib) checks coprimality, sums,
max ω≤2, known values, brute force N≤22, negative controls. Optimality
rests on HiGHS dual bounds.

Repository: <to be filled by sender; package publish-879 in
~/workspace/erdos-research/ if unpublished>
Reproduce: python3 compute.py && python3 verify.py

Signed: David Balsa <davidbp87@gmail.com>
Consent to publish: yes.
AI disclosure: prepared with Muse (Meta) Spark 1.3; David authorised the
work and did not personally check the mathematics. No peer review.
