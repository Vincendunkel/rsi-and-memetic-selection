"""Chapter 24. Exhaustive finite editors with an editable three-action repertoire."""
from itertools import combinations, permutations
from pathlib import Path
import argparse
import sys
import csv
import numpy as np

BRANCHES = tuple(range(6))
SETS = tuple(combinations(BRANCHES, 3))
INDEX = {s: i for i,s in enumerate(SETS)}
MAPS = np.array(list(permutations(BRANCHES)),dtype=int)
WEIGHTS = np.array([6,5,4,3,2,1],dtype=int)
TOTAL = int(WEIGHTS.sum())


def repair(editor, target, desired):
    """Try three bit-flip patches and retain a strict improvement on a single-bug target."""
    candidates = [target ^ (1 << j) for j in SETS[editor]]
    return desired if desired in candidates else target


def candidate(target, branch):
    """An already enabled action is a no-op. Replace the greatest enabled index."""
    actions = SETS[target]
    if branch in actions:
        return target
    return INDEX[tuple(sorted((*actions[:2],branch)))]


def lookup():
    # A is the unnormalized successful repair count over 21 weighted tests.
    ability = WEIGHTS[np.array(SETS)].sum(axis=1)
    # menu[m,e] is the index of the three insertions available to editor e under m.
    menu = np.array([[INDEX[tuple(sorted(row[list(s)]))] for s in SETS] for row in MAPS])
    # best[q,f] applies the best insertion in menu q to target f, keeping ties unchanged.
    best = np.empty((len(SETS),len(SETS)),dtype=int)
    for q, options in enumerate(SETS):
        for f in range(len(SETS)):
            choices = [f]+[candidate(f,j) for j in options]
            best[q,f] = max(choices,key=lambda x:ability[x])
    # R is the sum of unnormalized improvements over all target editors.
    meta = (ability[best]-ability).sum(axis=1)
    return ability,menu,best,meta


def confirm(ability,menu,best,meta):
    # Exercise the actual repair procedure on every binary output table and fault.
    for f in range(len(SETS)):
        for desired in range(64):
            count = sum(WEIGHTS[j]*int(repair(f,desired^(1<<j),desired)==desired)
                        for j in BRANCHES)
            assert count == ability[f]
        assert np.all(np.bincount(menu[:,f],minlength=len(SETS))==36)
    for q, options in enumerate(SETS):
        # Independent evaluation with a fresh desired output table per menu.
        total = 0
        for f,actions in enumerate(SETS):
            tests = [branch for branch in BRANCHES for _ in range(WEIGHTS[branch])]
            def score(e):
                return sum(repair(e,q^(1<<j),q)==q for j in tests)
            baseline = score(f)
            optimum = max([baseline]+[score(candidate(f,j)) for j in options])
            assert score(best[q,f]) == optimum
            total += optimum-baseline
        assert meta[q] == total


def generate():
    ability,menu,best,meta = lookup()
    confirm(ability,menu,best,meta)
    initial = np.broadcast_to(np.arange(len(SETS)),menu.shape)
    revised = best[menu,initial]
    new_menu = menu[np.arange(len(MAPS))[:,None],revised]
    delta = ability[revised]-ability[initial]
    higher = meta[new_menu]-meta[menu]
    assert (delta>=0).all() and np.array_equal(delta>0,revised!=initial)
    assert (delta[0]==0).all()
    assert (higher[delta==0]==0).all()
    fresh = meta[menu].sum(axis=0)
    assert (fresh == fresh[0]).all()
    # For each pair, average a fresh uniform map over all 720 possibilities.
    assert np.all(fresh[revised]-fresh[initial]==0)
    # Exclude both the initial and revised editor from the common target set.
    old_sum = meta[menu].copy()
    new_sum = meta[new_menu].copy()
    for f in range(len(SETS)):
        skip = (initial==f) | (revised==f)
        old_sum -= (ability[best[menu,f]]-ability[f])*skip
        new_sum -= (ability[best[new_menu,f]]-ability[f])*skip
    distinct = (new_sum-old_sum)/((len(SETS)-1-(delta>0))*TOTAL)
    removed = MAPS[:,np.array(SETS)[:,-1]]
    added = np.array(SETS)[revised].sum(axis=2)-np.array(SETS)[:,:2].sum(axis=1)
    lost = (delta>0)&(removed==added)
    assert 3*lost.sum()==(delta>0).sum()
    for row,col in zip(*np.nonzero(delta)):
        assert added[row,col] in SETS[menu[row,col]]
        assert lost[row,col] == (added[row,col] not in SETS[new_menu[row,col]])
    yield ["scope","cases","ordinary_before","ordinary_after","editor_gain_before",
           "editor_gain_after","meta_increase","meta_equal","meta_decrease","distinct_target_delta"]
    masks = [("all",np.ones_like(delta,dtype=bool)),("accepted",delta>0),
             ("unchanged",delta==0),("winning_move_lost",lost),
             ("winning_move_kept",(delta>0)&~lost),("identity",np.broadcast_to(
                 np.arange(len(MAPS))[:,None]==0,menu.shape))]
    for scope,mask in masks:
        scores = [ability[initial][mask].mean()/TOTAL,ability[revised][mask].mean()/TOTAL,
                  meta[menu][mask].mean()/(TOTAL*len(SETS)),
                  meta[new_menu][mask].mean()/(TOTAL*len(SETS))]
        values = higher[mask]
        yield [scope,len(values),*[f"{x:.9f}" for x in scores],
               int((values>0).sum()),int((values==0).sum()),int((values<0).sum()),f"{distinct[mask].mean():.9f}"]
    for name,cond in (("loss",higher<0),("gain",higher>0)):
        m,e = np.argwhere(cond & (delta>0))[0]
        print(name,"map",MAPS[m],"editor",SETS[e],"->",SETS[revised[m,e]],
              "repair counts",ability[e],ability[revised[m,e]],
              "meta counts",meta[menu[m,e]],meta[new_menu[m,e]],file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(generate())
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with Path(__file__).with_name("editors_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
