"""Chapter 15. Fixed-depth scaling of optimal founder classification."""
from math import log, log1p, sqrt
from statistics import NormalDist
import sys
sys.dont_write_bytecode = True

import numpy as np


def share(p, e, r):
    return e + (1-2*e)*r*p/(1-p+r*p)


def paths(t, e, r):
    # The factored difference avoids subtracting nearly identical shares.
    a, b, gap = 1., 0., 1.
    for _ in range(t):
        gap *= (1-2*e)*r/((1+(r-1)*a)*(1+(r-1)*b))
        a, b = share(a,e,r), share(b,e,r)
    return a, b, gap


def constant(t, e):
    return (1-2*e)**t/(e*(1-e)**(2*t-3))


def limit(t, e, c):
    return NormalDist().cdf(constant(t,e)/(2*c**(t-1)*sqrt(e*(1-e))))


def binomial(n, p):
    """Normalize relative weights around the mode. Avoid factorial overflow."""
    j = np.arange(1,n+1, dtype=float)
    logs = np.empty(n+1)
    logs[0] = 0
    logs[1:] = np.cumsum(np.log((n-j+1)/j)+log(p)-log1p(-p))
    weights = np.exp(logs-logs.max())
    return weights / weights.sum()


def finite(n, t, e, r):
    p = np.array([binomial(n,1-e),binomial(n,e)])
    grid = np.arange(n+1)/n
    matrix = np.array([binomial(n,share(x,e,r)) for x in grid])
    for _ in range(t-1):
        p = p@matrix
    a,b,gap = paths(t,e,r)
    approx = np.array([binomial(n,a),binomial(n,b)])
    tv = np.abs(p-approx).sum(axis=1)/2
    accuracy = .5+np.abs(p[0]-p[1]).sum()/4
    proxy = .5+np.abs(approx[0]-approx[1]).sum()/4
    assert abs(accuracy-proxy) <= tv.mean()+1e-12
    np.testing.assert_allclose(p.sum(axis=1),1,atol=1e-12)
    return accuracy, proxy, tv.max()


def check():
    from funding_memory import measurements
    for t in (2,3,4,5):
        for e in (.1,.25,.4):
            for r in (1,2,10):
                acc, _, _ = finite(24,t,e,r)
                direct = list(measurements(24,e,r,t))[-1][2]
                assert abs(acc-direct)<1.e-12
            r = 1.e8
            gap = paths(t,e,r)[2]
            assert abs(gap*r**(t-1)/constant(t,e)-1)<2.e-6
    print("36 direct distribution comparisons and 12 leading constants checked.")


def experiment():
    print("N, r, exact-model accuracy, binomial proxy, largest arm TV error")
    for n in (64,256,1024,2048):
        r = n**.25
        a, b, err = finite(n,3,.25,r)
        print(n, f"{r:.6f} {a:.7f} {b:.7f} {err:.7f}")
    print("Critical limit",limit(3,.25,1))
    print("Large-N simulation of a prespecified count rule, not the optimal rule")
    rng = np.random.default_rng(14573)
    for n in (10**4,10**6,10**8,10**10):
        r = n**.25
        a,b,_ = paths(3,.25,r)
        nrep = 100000
        x = np.repeat(np.array([[1.],[0.]]),nrep,axis=1)
        for _ in range(3):
            x = rng.binomial(n,share(x,.25,r))/n
        guess = x > (a+b)/2
        score = (guess[0].mean()+1-guess[1].mean())/2
        print(n, r, f"{score:.5f}")


if __name__ == "__main__":
    check()
    experiment()
