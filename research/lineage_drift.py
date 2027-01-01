"""Chapter 28. Fixed-map enumeration and integer transport certificates."""
import argparse
from collections import deque
import csv
from itertools import permutations, islice
from math import factorial
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np

sys.dont_write_bytecode = True
from menu_drift import tables


def transport(sets, before, after):
    """Route excess mass along single-index increases. Check the resulting flow."""
    m = len(sets)
    source,sink = m,m+1
    delta = before-after
    assert sum(delta)==0
    required = int(delta[delta>0].sum())
    ids = {s:i for i,s in enumerate(sets)}
    capacity = np.zeros((m+2,m+2),dtype=np.int64)
    capacity[source,:m] = np.maximum(delta,0)
    capacity[:m,sink] = np.maximum(-delta,0)
    for i,s in enumerate(sets):
        for a in s:
            b = a+1
            if b not in s:
                t = tuple(sorted((set(s)-{a})|{b}))
                if t in ids:
                    capacity[i,ids[t]] = required
    residual = capacity.copy()
    sent = 0
    while sent<required:
        parent = {source:None}
        todo = deque([source])
        while todo and sink not in parent:
            v = todo.popleft()
            for w in np.flatnonzero(residual[v]):
                if w not in parent:
                    parent[w]=v
                    todo.append(w)
        if sink not in parent:
            raise ValueError(f"Unrouted units: {required-sent} of {required}")
        route = []
        w = sink
        while w!=source:
            route.append((parent[w],w))
            w = parent[w]
        amount = min(residual[i,j] for i,j in route)
        for i,j in route:
            residual[i,j]-=amount
            residual[j,i]+=amount
        sent+=amount
    flow = np.maximum((capacity-residual)[:m,:m],0)
    assert np.array_equal(flow.sum(axis=1)-flow.sum(axis=0),delta)
    for i,j in zip(*np.nonzero(flow)):
        assert all(a<=b for a,b in zip(sets[i],sets[j]))
        assert sum(sets[j])-sum(sets[i])==1
    return required, int(flow.sum())


def counts(n,k):
    sets,_,_,best,gain = tables(n,k,list(range(n,0,-1)))
    m = len(sets)
    ids = np.full(1<<n,-1)
    ids[(1<<np.array(sets)).sum(axis=1)] = np.arange(m)
    flows = np.zeros((n-k,m,m),dtype=np.int64)
    iterator = permutations(range(n))
    while batch:=list(islice(iterator,2048)):
        maps = np.array(batch)
        menus = ids[(1<<maps[:,np.array(sets)]).sum(axis=2)]
        assert menus.min()>=0
        rows = np.arange(len(maps))[:,None]
        current = np.broadcast_to(np.arange(m),menus.shape)
        for matrix in flows:
            q = menus[rows,current]
            nxt = best[q,current]
            p = menus[rows,nxt]
            matrix += np.bincount((m*q+p).ravel(),minlength=m*m).reshape(m,m)
            current = nxt
        assert np.array_equal(current,best[menus[rows,current],current])
    if k==1:
        # Check the mean ordinary rank change separately from the menu histogram.
        for t in range(1,n):
            numerator = 0
            for perm in permutations(range(n)):
                for i in range(n):
                    x = i
                    for _ in range(t-1):
                        x = min(x,perm[x])
                    numerator += max(0,x-perm[x])
            assert F(numerator,n*factorial(n)) == F((n-t)*(n+1),n*factorial(t+2))
    for t,f in enumerate(flows,1):
        before,after = f.sum(axis=1),f.sum(axis=0)
        assert f.sum()==factorial(n)*m
        if t>1:
            assert np.array_equal(before,flows[t-2].sum(axis=0))
        else:
            assert np.all(before==factorial(n))
        if k==1:
            assert f.sum()-np.trace(f)==(n-t)*factorial(n)//factorial(t+1)
            drift = F(int((after-before)@np.arange(n)),int(f.sum()))
            assert drift == F((n-t+1)*t*(n+1),2*n*factorial(t+2))
        mass,hops = transport(sets,before,after)
        changes = (after-before)@gain.sum(axis=1)
        assert changes<0
        if (n,k,t)==(5,2,2):
            i,j = sets.index((0,3)),sets.index((2,3))
            assert f[i,j]==3 and f[j,i]==4
        reversed_edges = int(np.count_nonzero(np.triu(f-f.T,1)<0))
        yield [n,k,t,int(f.sum()),int(f.sum()-np.trace(f)),reversed_edges,mass,hops,
               f"{changes/(n*(n+1)//2*m*f.sum()):.12f}"]


def generate():
    yield ["branches","capacity","round","starts","accepted","reversed_edges",
           "transport_units","unit_steps","mean_drift_linear"]
    for n in range(2,9):
        for k in range(1,n):
            yield from counts(n,k)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(generate())
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with Path(__file__).with_name("lineage_drift_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
