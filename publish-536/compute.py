#!/usr/bin/env python3
"""Exact f(N) for Erdos #536 via integer programming (HiGHS through SciPy).

f(N) = largest |A|, A subset of {1..N}, with no distinct a,b,c in A such that
lcm(a,b) = lcm(b,c) = lcm(a,c).

Two formulations are used:
  1. max sum x_i subject to x_a+x_b+x_c <= 2 for every forbidden triple;
  2. min deletions hitting every forbidden triple (spot checks).
Both are solved to mip_gap = 0.  Usage: python3 compute.py 160
Writes table.json and checks.json next to this file.
"""
import itertools, math, time, sys, json, os
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

HERE = os.path.dirname(os.path.abspath(__file__))

def triples(N):
    return [(a, b, c) for a, b, c in itertools.combinations(range(1, N + 1), 3)
            if math.lcm(a, b) == math.lcm(b, c) == math.lcm(a, c)]

def _matrix(T, N):
    A = lil_matrix((len(T), N))
    for i, (a, b, c) in enumerate(T):
        A[i, a - 1] = 1; A[i, b - 1] = 1; A[i, c - 1] = 1
    return A.tocsr()

def solve_max(N):
    T = triples(N)
    res = milp(c=-np.ones(N),
               constraints=LinearConstraint(_matrix(T, N), -np.inf, 2 * np.ones(len(T))),
               bounds=Bounds(0, 1), integrality=np.ones(N),
               options={'time_limit': 600, 'mip_rel_gap': 0})
    S = [i + 1 for i in range(N) if res.x[i] > 0.5]
    return {"N": N, "f": len(S), "set": S, "triples": len(T),
            "status": int(res.status), "mip_gap": float(res.mip_gap),
            "dual_bound": float(-res.mip_dual_bound)}

def solve_min_deletions(N):
    T = triples(N)
    res = milp(c=np.ones(N),
               constraints=LinearConstraint(_matrix(T, N), np.ones(len(T)), np.inf),
               bounds=Bounds(0, 1), integrality=np.ones(N),
               options={'time_limit': 600, 'mip_rel_gap': 0})
    D = [i + 1 for i in range(N) if res.x[i] > 0.5]
    return {"N": N, "deletions": len(D), "deleted": D,
            "status": int(res.status), "mip_gap": float(res.mip_gap),
            "dual_bound": float(res.mip_dual_bound)}

if __name__ == "__main__":
    upto = int(sys.argv[1]) if len(sys.argv) > 1 else 160
    out = []
    for N in range(1, upto + 1):
        t0 = time.time(); r = solve_max(N); r["seconds"] = round(time.time() - t0, 3)
        assert r["status"] == 0 and r["mip_gap"] == 0.0, r
        out.append(r)
        print(N, r["f"], f"{r['seconds']}s", flush=True)
        json.dump(out, open(os.path.join(HERE, "table.json"), "w"))
    checks = []
    for N in [30, 50, 80, 100, 120, 150, 200, 250, 300]:
        t0 = time.time(); c = solve_min_deletions(N)
        c["seconds"] = round(time.time() - t0, 3)
        c["implied_f"] = N - c["deletions"]
        assert c["status"] == 0 and c["mip_gap"] == 0.0, c
        checks.append(c)
        print("check", N, c["implied_f"], f"{c['seconds']}s", flush=True)
        json.dump(checks, open(os.path.join(HERE, "checks.json"), "w"))
