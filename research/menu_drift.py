"""Chapter 27. Integer checks of the one-step menu drift identity."""
from itertools import combinations, permutations
from math import comb, factorial
from fractions import Fraction
import argparse
import csv
from pathlib import Path
import numpy as np


def tables(n, k, weights):
    sets = list(combinations(range(n), k))
    ids = {s:i for i,s in enumerate(sets)}
    value = [sum(weights[i] for i in s) for s in sets]
    count = len(sets)
    best = np.empty((count, count), dtype=int)
    adj = np.empty((count,k*(n-k)),dtype=int)
    for q,menu in enumerate(sets):
        adj[q] = [ids[tuple(sorted((set(menu)-{j})|{h}))]
                  for j in menu for h in range(n) if h not in menu]
        for f,target in enumerate(sets):
            z = next((j for j in menu if j not in target),n)
            best[q,f] = ids[tuple(sorted((*target[:-1],z)))] if z<target[-1] else f
    gain = np.array(value)[best]-np.array(value)
    return sets,ids,adj,best,gain


def check(n, k, weights):
    sets,ids,adj,best,gain = tables(n,k,weights)
    m,degree = adj.shape
    assert (m,degree)==(comb(n,k),k*(n-k))
    successes = (gain>0).sum(axis=1)
    # Compare the weighted walk with the edge-pair formula for every gain threshold.
    edge_delta = successes[:,None]-successes[adj]
    thresholds = np.unique(gain[gain>0])
    for cutoff in thresholds:
        tail = (gain>=cutoff).sum(axis=1)
        gaps = tail[:,None]-tail[adj]
        assert np.all(edge_delta*gaps>=0)
        drift = int((successes*(-gaps.sum(axis=1))).sum())
        assert 2*drift == -int((edge_delta*gaps).sum()) and drift<=0
    score = gain.sum(axis=1)
    diff = score[:,None]-score[adj]
    products = edge_delta*diff
    positive = int((products>0).sum())//2
    assert positive and np.all(products>=0)
    raw = -int(products.sum())
    delta = Fraction(raw,2*m**3*degree*sum(weights))
    assert delta<0
    if n<=6:
        # Independent exhaustive interface enumeration, without the walk reduction.
        # Generate the best legal replacement by comparing all enabled possibilities.
        total = 0
        for mapping in permutations(range(n)):
            for s in sets:
                old = tuple(sorted(mapping[i] for i in s))
                retained = set(s)
                optimum = sum(weights[i] for i in s)
                for j in old:
                    if j not in s:
                        proposal = (set(s)-{s[-1]})|{j}
                        value = sum(weights[i] for i in proposal)
                        if value>optimum:
                            optimum,retained = value,proposal
                new = tuple(sorted(mapping[i] for i in retained))
                total += int(score[ids[new]]-score[ids[old]])
        assert Fraction(total,factorial(n)*m*m*sum(weights))==delta
    return [m,len(thresholds),positive, m*degree//2,
            str(Fraction(int(successes.sum()),m*m)),str(delta),f"{float(delta):.10f}"]


def generate():
    yield ["branches","capacity","weight_profile","menus","gain_thresholds",
           "strict_edges","edges","acceptance","drift_fraction","drift"]
    for n in range(2,11):
        for k in range(1,n):
            for profile,w in (("linear",list(range(n,0,-1))),
                              ("geometric",[2**i for i in range(n-1,-1,-1)])):
                row = check(n,k,w)
                if (n,k,profile)==(6,3,"linear"):
                    assert abs(float(row[-1])-(.116812169-.118452381))<1.e-9
                yield [n,k,profile,*row]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(generate())
    for line in rows:
        print(",".join(map(str,line)))
    if args.write:
        with Path(__file__).with_name("menu_drift_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
