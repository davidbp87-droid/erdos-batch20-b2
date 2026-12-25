#!/usr/bin/env python3
"""Exact integer upper-bound certificate for G(N), N=20000,50000,100000
(added 2026-12-25, reviewer hint: price the primes).

prices.json gives nonnegative integers y_p (only nonzero listed) for
primes p<=N.  Put cover(m)=sum_{p|m} y_p and z_m=max(0, m-cover(m)), so
m <= cover(m)+z_m for every m.  For any pairwise coprime A subset of
{1..N}: sum_{m in A, m>=2} m <= sum_{m in A} cover(m) + sum_{m in A} z_m
<= sum_p y_p + sum_{m=2}^N z_m, because each prime divides at most one
member of A and z_m>=0.  Hence G(N) <= 1 + sum_p y_p + sum_m z_m.
This script checks in exact integer arithmetic that the right side
equals the claimed G(N); together with the optimal sets in
results.json (checked by verify.py) that certifies optimality without
trusting the ILP solver.  (The prices are an integer optimal solution
of the LP dual; the LP relaxation is tight at these N.)"""
import json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
def primes(n):
    s=bytearray(b"\x01")*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return set(i for i in range(n+1) if s[i])
def main():
    data=json.load(open(os.path.join(HERE,"prices.json")))
    for Ns,entry in sorted(data.items(),key=lambda kv:int(kv[0])):
        N=int(Ns); G=entry["G"]; prices={int(p):y for p,y in entry["prices"].items()}
        P=primes(N)
        assert all(p in P and isinstance(y,int) and y>0 for p,y in prices.items())
        cover=[0]*(N+1)
        for p,y in prices.items():
            for m in range(p,N+1,p): cover[m]+=y
        total=1+sum(prices.values())+sum(max(0,m-cover[m]) for m in range(2,N+1))
        assert total==G,(N,total,G)
        print(f"N={N}: {len(prices)} nonzero prime prices, exact dual bound = {total} = G(N)  OK")
    # negative control: dropping a price must break the bound at N=20000
    entry=data["20000"]; prices={int(p):y for p,y in entry["prices"].items()}
    p0=min(prices); prices[p0]-=1
    if prices[p0]==0: del prices[p0]
    cover=[0]*20001
    for p,y in prices.items():
        for m in range(p,20001,p): cover[m]+=y
    total=1+sum(prices.values())+sum(max(0,m-cover[m]) for m in range(2,20001))
    assert total!=entry["G"], "negative control failed"
    print("negative control (one price lowered) correctly breaks equality")
    print("ALL PRICE CERTIFICATES PASS")
if __name__=="__main__": sys.exit(main())
