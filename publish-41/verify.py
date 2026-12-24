#!/usr/bin/env python3
"""Exact standard-library verifier for the B_3 witness (Erdos #41 package).

Checks that A is a B_3 set: all C(13+3-1,3) = 455 triple sums with
repetition are pairwise distinct.  Also verifies the previously published
12-mark witness D(12) <= 670 as an external positive control, and negative
controls (perturbed sets with colliding triple sums) are rejected.
"""
import itertools, sys

A = [0, 53, 77, 164, 203, 469, 628, 809, 940, 1159, 1163, 1189, 1200]
A12 = [0, 2, 12, 91, 156, 387, 445, 558, 631, 642, 667, 670]  # D(12) <= 670, 23 Dec 2026

def is_b3(S):
    sums = [a + b + c for a, b, c in itertools.combinations_with_replacement(S, 3)]
    return len(sums) == len(set(sums))

def main():
    assert len(A) == 13 and A[0] == 0 and A[-1] == 1200
    assert is_b3(A), "witness is not B_3"
    print("A = {%s}: 455 triple sums, all distinct -> B_3, D(13) <= 1200"
          % ", ".join(map(str, A)))
    assert is_b3(A12)
    print("positive control: published 12-mark set is B_3, D(12) <= 670")
    # Negative controls: arithmetic progression and a perturbed witness.
    assert not is_b3(list(range(13))), "control: AP not rejected"
    bad = A.copy(); bad[1] = 54
    # find a perturbation that collides, to show the checker detects it
    found = False
    for i in range(1, 12):
        for d in (-2, -1, 1, 2):
            cand = A.copy(); cand[i] += d
            if len(set(cand)) == 13 and not is_b3(cand):
                found = True
    assert found, "control: no colliding perturbation detected"
    print("negative controls: AP and colliding perturbations rejected")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    sys.exit(main())
