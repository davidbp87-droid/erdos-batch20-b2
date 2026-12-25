# Follow-up Erdős #879

Follow-up (2026-12-25, review): an exact integer upper-bound certificate was added, following the reviewer's hint to price the primes. prices.json lists nonnegative integer prices y_p for primes p<=N at N=20000, 50000, 100000 (880/1987/3026 nonzero). With z_m=max(0, m-sum_{p|m} y_p), exact integer arithmetic gives 1+sum_p y_p+sum_{m>=2} z_m = G(N) at each N (21,825,995 / 123,340,388 / 460,762,887). For any pairwise coprime A, sum_{m in A,m>=2} m <= sum_p y_p+sum_m z_m because each prime divides at most one member of A, so this certifies optimality of the sets in results.json without trusting the ILP solver. verify_prices.py (stdlib) checks it, with a negative control. The LP relaxation is tight at these N and the prices are an integer optimal dual solution.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David authorised the work and publication but has not personally checked the mathematics. Not human peer reviewed.
