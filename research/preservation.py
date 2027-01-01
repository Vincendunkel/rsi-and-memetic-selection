"""Chapter 25. Capacity-matched protection of an operation that produced a self-edit."""
import argparse
import csv
import sys
from pathlib import Path
import numpy as np

sys.dont_write_bytecode = True
from editors import SETS, INDEX, MAPS, TOTAL, lookup

POLICIES = ("greedy","protect","other_1","other_2")
LIMIT = 9  # max(3+4+5)-min(0+1+2)


def transitions(ability, menu, best):
    # Start from the same winning proposal for every policy.
    base = best[menu,np.arange(len(SETS))]
    result = {name:base.copy() for name in POLICIES}
    for r,mapping in enumerate(MAPS):
        for i,original in enumerate(SETS):
            j = base[r,i]
            if i==j:
                continue
            z, = set(SETS[j])-set(original)
            producer, = [h for h in original if mapping[h]==z]
            others = sorted((h for h in original if h!=producer),key=lambda h:mapping[h])
            for name,lock in zip(POLICIES[1:],(producer,*others)):
                # Remove the least valuable unprotected action, or decline the edit.
                remove = max(h for h in original if h!=lock)
                candidate = INDEX[tuple(sorted((set(original)-{remove})|{z}))]
                new = candidate if ability[candidate]>ability[i] else i
                assert lock in SETS[new] and len(SETS[new])==3
                result[name][r,i] = new
                if name=="protect":
                    assert z in mapping[list(SETS[new])]
    return result


def study():
    ability,menu,best,meta = lookup()
    move = transitions(ability,menu,best)
    row = np.arange(len(MAPS))[:,None]
    initial = np.broadcast_to(np.arange(len(SETS)),menu.shape)
    # Within every (initial editor, available menu) stratum the three locks have
    # identical distributions of resulting ordinary ability, including rejections.
    for i in range(len(SETS)):
        for q in range(len(SETS)):
            ids = menu[:,i]==q
            assert ids.sum()==36
            scores = [np.sort(ability[move[k][ids,i]]) for k in POLICIES[1:]]
            assert all(np.array_equal(x,scores[0]) for x in scores)
    # Check the two paths printed in the chapter against the actual operator.
    example = np.flatnonzero((MAPS==[0,3,4,5,1,2]).all(axis=1)).item()
    for name, path in {"greedy":[(0,3,5),(0,2,3)],
                       "protect":[(0,3,5),(0,2,5),(0,2,4),(0,1,4),(0,1,3)]}.items():
        assert all(move[name][example,INDEX[left]]==INDEX[right]
                   for left,right in zip(path,path[1:]+path[-1:]))
    yield ["policy","round","cases","repair","target_gain","accepted_this_round",
           "global_optimum","can_still_improve","better_than_greedy_R",
           "worse_than_greedy_R","better_than_greedy_A","worse_than_greedy_A"]
    state = {k:initial for k in POLICIES}
    for t in range(LIMIT+1):
        old = state
        if t:
            state = {k:move[k][row,old[k]] for k in POLICIES}
        g = state["greedy"]
        for name,j in state.items():
            a = ability[j]
            r = meta[menu[row,j]]
            assert np.all(a>=ability[old[name]])
            assert np.array_equal(a>ability[old[name]],j!=old[name])
            changed = np.count_nonzero(j!=old[name])
            future = np.count_nonzero(move[name][row,j]!=j)
            if t==LIMIT:
                assert future==0
            dr = r-meta[menu[row,g]]
            da = a-ability[g]
            yield [name,t,j.size,f"{a.mean()/TOTAL:.9f}",f"{r.mean()/(TOTAL*len(SETS)):.9f}",
                   changed,np.count_nonzero(a==ability.max()),future,
                   np.count_nonzero(dr>0),np.count_nonzero(dr<0),
                   np.count_nonzero(da>0),np.count_nonzero(da<0)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(study())
    for line in rows:
        print(",".join(map(str,line)))
    if args.write:
        with Path(__file__).with_name("preservation_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
