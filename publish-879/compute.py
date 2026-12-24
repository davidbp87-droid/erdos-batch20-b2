#!/usr/bin/env python3
"""Exact G(N) for Erdos #879 via integer programming (HiGHS through SciPy).

G(N) = maximum sum of a pairwise coprime subset of {1,...,N}.
Variables x_m (2<=m<=N); for each prime p<=N, sum_{p|m} x_m <= 1;
maximise sum m x_m.  The element 1 is always included, adding 1.
Solved to mip_gap = 0.  Writes results.json next to this file.
"""
import json, os, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

HERE = os.path.dirname(os.path.abspath(__file__))

def primes(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

def solve(N):
    P = primes(N)
    M = lil_matrix((len(P), N - 1))
    for i, p in enumerate(P):
        for m in range(p, N + 1, p):
            M[i, m - 2] = 1
    t0 = time.time()
    res = milp(c=-np.arange(2, N + 1, dtype=float),
               constraints=LinearConstraint(M.tocsr(), -np.inf, np.ones(len(P))),
               bounds=Bounds(0, 1), integrality=np.ones(N - 1),
               options={'time_limit': 600, 'mip_rel_gap': 0})
    assert res.status == 0 and res.mip_gap == 0.0, (N, res.status, res.mip_gap)
    S = [i + 2 for i in range(N - 1) if res.x[i] > 0.5]
    return {"N": N, "G": 1 + sum(S), "set": [1] + S,
            "status": int(res.status), "mip_gap": float(res.mip_gap),
            "dual_bound": float(1 - res.mip_dual_bound),
            "seconds": round(time.time() - t0, 2)}

if __name__ == "__main__":
    out = []
    for N in [10, 30, 100, 1000, 5000, 10000, 20000, 50000, 100000]:
        r = solve(N)
        out.append(r)
        print(N, r["G"], f"{r['seconds']}s", flush=True)
        json.dump(out, open(os.path.join(HERE, "results.json"), "w"))
