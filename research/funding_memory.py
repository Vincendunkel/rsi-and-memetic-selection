"""Exact finite checks and deterministic founder contrasts for Chapter 14."""
from fractions import Fraction as F
from math import comb
import numpy as np


def update(p, e, r):
    return e + (1-2*e)*r*p/(1-p+r*p)


def kernel(n, e, r, exact=False):
    """None means that any available A receives absolute priority."""
    one = F(1) if exact else 1.
    P = np.empty((n+1, n+1), dtype=object if exact else float)
    for i in range(n+1):
        p = (1-e if i else e) if r is None else update(one*i/n, e, r)
        for j in range(n+1):
            P[i,j] = comb(n,j)*p**j*(one-p)**(n-j)
    return P


def measurements(n, e, r, rounds, exact=False):
    P = kernel(n, e, r, exact)
    one = F(1) if exact else 1.
    u, v = P[-1], P[0]
    scores = np.array([one*i/n for i in range(n+1)])
    for _ in range(rounds):
        tv = sum(abs(u-v))/2
        yield ((u+v)@scores/2, (u-v)@scores, (one+tv)/2)
        u, v = u@P, v@P


def deterministic():
    checks = 0
    for e in (F(1,100), F(1,10), F(2,5)):
        baseline = {}
        for r in (F(1), F(5,4), F(2), F(5), F(20)):
            hi, lo = F(1), F(0)
            mat = np.array([[r*(1-e),e],[r*e,1-e]], dtype=object)
            power = np.eye(2, dtype=object)
            for t in range(1, 11):
                hi, lo = update(hi,e,r), update(lo,e,r)
                power = mat@power
                a, b = power.sum(axis=0)
                assert hi-lo == (r*(1-2*e))**t/(a*b)
                if r > 1 and t > 1:
                    assert hi-lo < baseline[t][0] and hi+lo > baseline[t][1]
                baseline[t] = (hi-lo, hi+lo)
                checks += 1
    return checks


def finite():
    checks = 0
    for n in range(1, 10):
        for e in (F(1,20), F(1,5), F(2,5)):
            k = (1-e)**n-e**n
            original = None
            prior = None
            for r in (F(1), F(2), F(8), None):
                seq = list(measurements(n,e,r,6,True))
                for t, (share, gap, acc) in enumerate(seq, 1):
                    assert 0 <= gap <= 2*acc-1 <= 1
                    if prior is not None:
                        assert share >= prior[t-1][0]
                    if r == 1:
                        assert share == F(1,2) and gap == (1-2*e)**t
                    if r is None:
                        assert gap == (1-2*e)*k**(t-1)
                        assert acc-F(1,2) == (seq[0][2]-F(1,2))*k**(t-1)
                    if t == 1:
                        if original is None:
                            original = seq[0]
                        assert original == seq[0]
                    checks += 1
                prior = seq
    return checks


if __name__ == "__main__":
    print(f"{deterministic()} matrix and {finite()} finite-state checks passed.")
    print("r, average A share, single-project contrast, cohort accuracy at t=5")
    for r in (1, 1.25, 2, 4, 16, None):
        share, gap, acc = list(measurements(32,.1,r,5))[-1]
        print(r, f"{share:.8f} {gap:.8f} {acc:.8f}")
