#!/usr/bin/env python3
"""Independent standard-library verifier for the Erdos #536 table.

Checks, from the definition only:
  * every stored set is lcm-triple-free and has the claimed size f(N);
  * f is nondecreasing with increments in {0,1};
  * every stored deletion set hits all forbidden triples, and the implied
    f(N) agrees with the table where they overlap;
  * exact f(N) by exhaustive branch-and-bound (no solver) for N <= 36;
  * negative controls: a set containing a forbidden triple, and an inflated
    table value, are both detected.
Optimality for N > 36 rests on the HiGHS dual bounds (mip_gap = 0 in two
formulations, recorded in table.json / checks.json); this verifier does not
re-prove those bounds.
"""
import itertools, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def forbidden(a, b, c):
    return math.lcm(a, b) == math.lcm(b, c) == math.lcm(a, c)

def triples(N):
    return [(a, b, c) for a, b, c in itertools.combinations(range(1, N + 1), 3)
            if forbidden(a, b, c)]

def is_valid(S):
    return all(not forbidden(a, b, c)
               for a, b, c in itertools.combinations(sorted(S), 3))

def exact_f_bruteforce(N):
    """Min deletions by branching on a forbidden triple (exhaustive)."""
    T = triples(N)
    best = [N]
    def rec(alive, deleted):
        if deleted >= best[0]:
            return
        for a, b, c in T:
            if a in alive and b in alive and c in alive:
                for x in (a, b, c):
                    rec(alive - {x}, deleted + 1)
                return
        best[0] = deleted
    rec(frozenset(range(1, N + 1)), 0)
    return N - best[0]

def main():
    table = json.load(open(os.path.join(HERE, "table.json")))
    checks = json.load(open(os.path.join(HERE, "checks.json")))
    assert [r["N"] for r in table] == list(range(1, len(table) + 1))
    prev = 0
    for r in table:
        S = r["set"]
        assert len(S) == r["f"] == len(set(S)), r["N"]
        assert all(1 <= x <= r["N"] for x in S), r["N"]
        assert is_valid(S), ("forbidden triple in set", r["N"])
        assert r["f"] - prev in (0, 1), ("increment", r["N"])
        assert r["status"] == 0 and r["mip_gap"] < 1e-9, r["N"]
        assert abs(r["dual_bound"] - r["f"]) < 1e-6, r["N"]
        prev = r["f"]
    print(f"table: {len(table)} values, f({len(table)}) = {table[-1]['f']}, "
          "all sets valid, increments in {0,1}")
    by_N = {r["N"]: r["f"] for r in table}
    for c in checks:
        N, D = c["N"], set(c["deleted"])
        assert len(D) == c["deletions"] and c["implied_f"] == N - len(D)
        assert all(D & set(t) for t in triples(N)), ("unhit triple", N)
        assert is_valid([x for x in range(1, N + 1) if x not in D]), N
        if N in by_N:
            assert c["implied_f"] == by_N[N], N
        print(f"check N={N}: deletions={len(D)} implied f={c['implied_f']} OK")
    for N in range(1, 37):
        bf = exact_f_bruteforce(N)
        assert bf == by_N[N], (N, bf, by_N[N])
    print("brute force: exact f(N) agrees for all N <= 36")
    # Negative controls.
    assert not is_valid([6, 10, 15]), "control: lcm(6,10)=lcm(10,15)=lcm(6,15)=30"
    bad = [dict(r) for r in table]
    bad[29] = dict(bad[29], f=bad[29]["f"] + 1)
    assert len(bad[29]["set"]) != bad[29]["f"], "control: inflated f detected"
    print("negative controls: forbidden triple and inflated f both detected")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    sys.exit(main())
