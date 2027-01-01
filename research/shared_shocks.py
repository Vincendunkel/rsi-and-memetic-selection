"""Chapter 21. Recompute paired outcomes, compare environment models, bootstrap thresholds."""
import argparse
import csv
from pathlib import Path
import sys
import numpy as np

sys.dont_write_bytecode = True
from validation import GROUPS, POLICIES, block

HERE = Path(__file__).parent
BOOT = 4000
FRONTIER = ("inherit","reuse","reverse")


def switches(left, right):
    """Final axis: stable and reversed payoffs. Vectorized over bootstrap draws."""
    a,b = left[...,0],left[...,1]
    c,d = right[...,0],right[...,1]
    u,v = a-c,d-b
    if not np.all((u>0)&(v>0)&(b>0)&(c>0)):
        raise ValueError("These endpoints do not trade off in the expected direction.")
    return np.stack((u/(u+v), np.log(a/c)/(np.log(a/c)+np.log(d/b)),
                     u*b/(u*b+v*a), u*d/(u*d+v*c)),axis=-1)


def log_payoff(rates,s):
    return (1-s)*np.log(rates[...,0])+s*np.log(rates[...,1])


def validate_frontier(p):
    a,b,c = p
    assert a[0] > b[0] > c[0] and a[1] < b[1] < c[1]
    assert switches(a,b)[0] < switches(b,c)[0]
    grid = np.linspace(0.,1.,2001)
    for l,r in [(a,b),(b,c)]:
        u,v = l[0]-r[0],r[1]-l[1]
        thresholds = switches(l,r)
        assert thresholds[2]<thresholds[1]<thresholds[3]
        assert abs(log_payoff(l,thresholds[1])-log_payoff(r,thresholds[1]))<1.e-12
        for s in np.linspace(0,1,101):
            w = np.clip((1-s)*r[1]/v - s*r[0]/u,0.,1.)
            maximum = log_payoff(w*l+(1-w)*r,s)
            brute = log_payoff(grid[:,None]*l+(1-grid[:,None])*r,s)
            assert maximum >= brute.max()-1.e-12
            assert maximum-brute.max() < 1.e-7


def run():
    original = np.stack([block(i)[:,:,0].T for i in range(GROUPS)])
    means = original.mean(axis=0)
    with (HERE/"validation_results.csv").open(encoding="utf8") as f:
        checked = 0
        for row in csv.DictReader(f):
            if not row["reference"] and row["scope"] != "mixture":
                i = POLICIES.index(row["policy"])
                j = int(row["scope"]=="reversed")
                assert abs(means[i,j]-float(row["exact_or_difference"]))<5.1e-10
                checked += 1
    assert checked == 12
    select = [POLICIES.index(name) for name in FRONTIER]
    values = original[:,select,:]
    p = values.mean(axis=0)
    validate_frontier(p)
    for name in set(POLICIES)-set(FRONTIER):
        assert np.any(np.all(p>means[POLICIES.index(name)],axis=1))

    # Multinomial counts of distinct six-bit patterns implement the paired bootstrap.
    patterns,counts = np.unique(values.reshape(GROUPS,6),axis=0,return_counts=True)
    assert np.array_equal(counts@patterns/GROUPS,p.reshape(-1))
    rng = np.random.default_rng(21077)
    sampled = rng.multinomial(GROUPS,counts/GROUPS,size=BOOT)
    draws = (sampled@patterns/GROUPS).reshape(BOOT,3,2)
    rows = [["comparison","quantity","estimate","p025","p975"]]
    def record(name,metric,estimate,samples):
        vals = [estimate,*np.quantile(samples,[.025,.975])]
        rows.append([name,metric,*[f"{x:.9f}" for x in vals]])

    for i in (0,1):
        name = FRONTIER[i]+"_to_"+FRONTIER[i+1]
        point = switches(p[i],p[i+1])
        draws_s = switches(draws[:,i],draws[:,i+1])
        for j,label in enumerate(("independent","shared","mix_start","mix_end")):
            record(name,label,point[j],draws_s[:,j])
        record(name,"shared_minus_independent",point[1]-point[0],draws_s[:,1]-draws_s[:,0])
    for s in (.2,.4666,.65):
        linear = lambda x: x[...,0]*(1-s)+x[...,1]*s
        geometric = lambda x: np.exp(log_payoff(x,s))
        for f,name in ((linear,"independent"),(geometric,"shared")):
            metric = lambda x: x[...,1]-np.maximum(x[...,0],x[...,2])
            record(f"reversal_{s}",name+"_reuse_minus_best_fixed",
                   metric(f(p)),metric(f(draws)))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = run()
    for row in rows:
        print(",".join(row))
    if args.write:
        with (HERE/"shared_shocks_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
