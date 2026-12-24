#!/usr/bin/env python3
"""Exact standard-library verifier for the Erdos #99 margin witnesses.

Each witness is stored as integer coordinates (true coordinates are
points_int / scale).  All checks are exact integer/rational arithmetic:
after rescaling so the minimum distance is exactly 1,
  * diameter <= claimed bound, and
  * every triple has maximum edge >= 1.0297
    (in particular no unit equilateral triangle, with margin 0.0297).
Equivalently, with mn = min squared distance, mx = max squared distance and
tr = min over triples of the max squared edge, we check
mx/mn <= bound^2 and tr/mn >= 1.0297^2 as exact fractions.
Negative controls: a near-unit equilateral triangle and a collapsed pair
must both be rejected.
"""
import itertools, json, os, sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
MARGIN = Fraction(10297, 10000)  # 1.0297

def ratios(P):
    n = len(P)
    def d2(i, j):
        return (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2
    pairs = [d2(i, j) for i, j in itertools.combinations(range(n), 2)]
    mn, mx = min(pairs), max(pairs)
    tr = min(max(d2(i, j), d2(i, k), d2(j, k))
             for i, j, k in itertools.combinations(range(n), 3))
    return mn, mx, tr

def check(P, bound):
    mn, mx, tr = ratios(P)
    if mn <= 0:
        return False
    return (Fraction(mx, mn) <= Fraction(bound) ** 2
            and Fraction(tr, mn) >= MARGIN ** 2)

def main():
    data = json.load(open(os.path.join(HERE, "witnesses.json")))
    for w in data:
        P = [tuple(p) for p in w["points_int"]]
        assert len(P) == w["n"] == len(set(P))
        mn, mx, tr = ratios(P)
        assert check(P, w["diam_bound"]), w["n"]
        print(f"n={w['n']}: diam^2/min^2={mx}/{mn} <= {w['diam_bound']}^2, "
              f"trip^2/min^2={tr}/{mn} >= 1.0297^2  OK")
    # n=25 bound also follows from the n=26 witness by deleting one point.
    w26 = [w for w in data if w["n"] == 26][0]
    P26 = [tuple(p) for p in w26["points_int"]]
    assert check(P26[1:], "4.8156")
    print("n=25: bound 4.8156 also certified by a 25-point subset of n=26 witness")
    # Negative controls.
    tri = [(0, 0), (1000000, 0), (500000, 866025)]  # ~unit equilateral
    assert not check(tri, "4.8156"), "control: equilateral triple not rejected"
    collapsed = [(0, 0), (1, 0), (1000000, 0), (0, 1000000)]
    assert not check(collapsed, "4.8156"), "control: collapsed pair not rejected"
    print("negative controls: equilateral triple and collapsed pair rejected")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    sys.exit(main())
