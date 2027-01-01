"""Chapter 22. Finite-population fixation under synchronized changes."""
import argparse
import csv
import sys
from fractions import Fraction as F
from math import comb, log
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent


def rates():
    with (HERE/"validation_results.csv").open(encoding="utf8") as f:
        values = {(row["scope"],row["policy"]): round(float(row["exact_or_difference"])*32768)
                  for row in csv.DictReader(f) if not row["reference"]}
    return tuple(F(values[env,"reuse"],values[env,"inherit"]) for env in ("stable","reversed"))


def transition(n,r):
    i = np.arange(1,n)[:,None]
    j = np.arange(n+1)
    p = i*float(r)/(n-i+i*float(r))
    return np.array([comb(n,k) for k in j],dtype=float)*p**j*(1-p)**(n-j)


def solve(P):
    n = len(P)+1
    Q = P[:,1:n]
    ans = np.linalg.solve(np.eye(n-1)-Q, np.column_stack((P[:,n],np.ones(n-1))))
    u = np.r_[0.,ans[:,0],1.]
    t = np.r_[0.,ans[:,1],0.]
    assert np.min(np.diff(u)) > -1.e-12 and np.all(t>=0)
    np.testing.assert_allclose(P@u,u[1:-1],atol=2.e-12,rtol=0.)
    np.testing.assert_allclose(1+P@t,t[1:-1],atol=2.e-10,rtol=0.)
    return u,t


def root(A,B,i):
    n = len(A)+1
    lo,hi = 0.,1.
    for _ in range(42):
        mid = (lo+hi)/2
        u,_ = solve(A*(1-mid)+B*mid)
        if u[i] > i/n:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def checks(a,b):
    for n in (2,3,4,8,16,32,64):
        neutral = transition(n,1)
        np.testing.assert_allclose(neutral.sum(axis=1),1.,atol=1.e-13)
        np.testing.assert_allclose(solve(neutral)[0],np.arange(n+1)/n,atol=1.e-13)
        for s in (.05,.16,.23):
            u,_ = solve((1-s)*transition(n,a)+s*transition(n,b))
            v,_ = solve((1-s)*transition(n,1/a)+s*transition(n,1/b))
            np.testing.assert_allclose(u,1-v[::-1],atol=1.e-12)
            if n==2:
                # One transient state, solved separately using exact fractions.
                q = F(str(s))
                win = (1-q)*(a/(1+a))**2 + q*(b/(1+b))**2
                loss = (1-q)/(1+a)**2 + q/(1+b)**2
                assert abs(u[1]-float(win/(win+loss))) < 1.e-13


def generate():
    a,b = rates()
    checks(a,b)
    s0 = float((1-a)/(b-a))
    s1 = float(b*(1-a)/(b-a))
    slog = -log(a)/log(b/a)
    print("Drift endpoints and log crossing:",s0,s1,slog, file=sys.stderr)
    assert s0<slog<s1
    yield ["projects","initial_reuse","neutral","break_even","fix_at_016",
           "fix_at_log_crossing","fix_at_017","fix_at_020","rounds_at_020"]
    for n in (2,4,8,16,32,64,128):
        A,B = transition(n,a),transition(n,b)
        values = [solve((1-s)*A+s*B) for s in (.16,slog,.17,.20)]
        for i in sorted({1,n//2,n-1}):
            crossing = root(A,B,i)
            assert s0 < crossing < s1
            # Independent identity: the crossing is a weighted mean of drift thresholds.
            Q = ((1-crossing)*A+crossing*B)[:,1:n]
            x = np.arange(1,n)/n
            weights = x*(1-x)*float(b-a)/((1+x*float(a-1))*(1+x*float(b-1)))
            visits = np.linalg.solve((np.eye(n-1)-Q).T,np.eye(n-1)[i-1])
            mean = np.average(s0+(s1-s0)*x,weights=visits*weights)
            assert abs(mean-crossing) < 1.e-11
            row = [i/n,crossing,*[u[i] for u,t in values],values[-1][1][i]]
            yield [n,i,*[f"{x:.9f}" for x in row]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(generate())
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with (HERE/"fixation_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
