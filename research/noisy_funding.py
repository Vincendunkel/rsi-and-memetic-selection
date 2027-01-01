"""Chapter 23. Evaluate random allocation scores before resampling successors."""
import argparse
import csv
from math import comb
from pathlib import Path
import sys
import numpy as np

sys.dont_write_bytecode = True
from fixation import solve, transition

HERE = Path(__file__).parent
RULES = ("hold","lottery","incumbent")


def binom(n,p):
    k = np.arange(n+1)
    return np.array([comb(n,j) for j in range(n+1)],float)*p[...,None]**k*(1-p[...,None])**(n-k)


def rates():
    with (HERE/"validation_results.csv").open(encoding="utf8") as f:
        src = {(row["scope"],row["policy"]):round(float(row["exact_or_difference"])*32768)/32768
               for row in csv.DictReader(f) if not row["reference"]}
    return [(src[state,"reuse"],src[state,"inherit"]) for state in ("stable","reversed")]


def matrices(n,m,p,q):
    """Return interior rows. Compute all three fallbacks on the same score distribution."""
    if m is None:
        return {rule:transition(n,p/q) for rule in RULES}
    base = np.empty((n-1,n+1))
    zeros = np.empty(n-1)
    # Gaussian quadrature integrates the polynomial mean-drift formula exactly in real arithmetic.
    points, weights = np.polynomial.legendre.leggauss((m*n+1)//2)
    x = (points+1)/2
    for i in range(1,n):
        a,b = i*m,(n-i)*m
        prob = np.outer(binom(a,np.array(p)),binom(b,np.array(q)))
        zeros[i-1] = prob[0,0]
        prob[0,0] = 0
        k,l = np.indices(prob.shape)
        shares = k/np.maximum(k+l,1)
        base[i-1] = prob.ravel() @ binom(n,shares.ravel())
        integral = weights @ ((1-p+p*x)**(a-1)*(1-q+q*x)**(b-1))/2
        predicted = m*i*(n-i)/n*(p-q)*integral
        observed = (base[i-1] @ np.arange(n+1) + i*zeros[i-1] - i)/n
        assert abs(predicted-observed)<1.e-12
    fallback = {"hold":np.eye(n+1)[1:-1], "lottery":transition(n,1.),
                "incumbent":np.eye(n+1)[[0]*(n-1)]}
    P = {k:base+zeros[:,None]*f for k,f in fallback.items()}
    for matrix in P.values():
        np.testing.assert_allclose(matrix.sum(axis=1),1.,atol=1.e-12,rtol=0.)
    return P


def checks():
    for n in (2,4,8):
        for m in (1,3):
            a = matrices(n,m,.25,.25)
            for rule in ("hold","lottery"):
                np.testing.assert_allclose(solve(a[rule])[0],np.arange(n+1)/n,atol=1.e-12)
            assert solve(a["incumbent"])[0][1] < 1/n
    for p,q in ((.1,.8),(.2,.2),(.4,.3)):
        a = matrices(2,1,p,q)
        for rule in RULES:
            u,t = solve(a[rule])
            f = (1-p)*(1-q)
            win = p*(1-q)+p*q/4+f*(.25 if rule=="lottery" else 0.)
            loss = q*(1-p)+p*q/4+f*{"lottery":.25,"incumbent":1.,"hold":0.}[rule]
            assert abs(u[1]-win/(win+loss)) < 1.e-12
            assert abs(t[1]-1/(win+loss)) < 1.e-12


def generate():
    checks()
    r = rates()
    yield ["projects","trials_each","fallback","reversal","empty_one","fix_one",
           "rounds_one","fix_half","rounds_half","equal_payoff_fix_one","effect_one"]
    for n in (2,8,32):
        for m in (1,2,4,8,None):
            ends = [matrices(n,m,*pair) for pair in r]
            equal = [matrices(n,m,q,q) for p,q in r]
            for rule in RULES if m else ["known"]:
                key = rule if m else "hold"
                for s in (.2,.4666):
                    u,t = solve((1-s)*ends[0][key]+s*ends[1][key])
                    baseline = solve((1-s)*equal[0][key]+s*equal[1][key])[0][1]
                    empty = (sum(w*(1-p)**m*(1-q)**((n-1)*m)
                                 for w,(p,q) in zip((1-s,s),r)) if m else 0.)
                    yield [n,m or "known",rule,s,*[f"{v:.9f}" for v in
                           (empty,u[1],t[1],u[n//2],t[n//2],baseline,u[1]-baseline)]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(generate())
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with (HERE/"noisy_funding_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
