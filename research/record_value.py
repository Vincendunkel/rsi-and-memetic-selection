"""Chapter 20. Cross the diagnostic used to choose an order with the record transmitted."""
import argparse
import csv
import sys
from pathlib import Path
import numpy as np

sys.dont_write_bytecode = True
from environment import contexts, choose
from stopping import ACTIONS, BUDGET, COST, PAIRS, emit, train

SEED = 20083
GROUPS = 24576
REVERSAL = .4666
NAMES = ("same", "fresh", "mismatch", "omit", "reuse_full", "fresh_early")
PAIRS_TO_REPORT = ((0,1),(0,2),(0,3),(1,3),(2,3),(4,0),(4,1),(4,5),(5,1))


def evaluate(i):
    rng = np.random.default_rng(np.random.SeedSequence([SEED,i]))
    pair = rng.integers(len(PAIRS))
    inherited = int(rng.integers(2))
    truth = pair*16+7
    streams = rng.random((2,BUDGET,8))
    diagnostics = rng.random((2,8))
    noise = rng.random((2,BUDGET)) < .10
    diagnostic_errors = rng.random(2) < .10
    ranks = [rng.permutation(ACTIONS.shape[1]) for _ in range(2)]
    first = contexts(streams[0],pair,inherited)
    length, _, first_y = emit(truth,first,noise[0],inherited,False)
    teacher = train(first[:length],first_y,ranks[0])
    result = np.empty((2,len(NAMES),3))
    indicators = np.empty((2,3))
    for change in (0,1):
        local = inherited ^ change
        ids = contexts(streams[1],pair,local)
        probes = contexts(diagnostics,pair,local)
        directions = [choose(teacher,inherited,probes[d:d+1]) for d in range(2)]
        costs = np.cumsum(COST[:,ids,teacher],axis=1)
        labels = ACTIONS[ids,teacher] ^ noise[1]
        dy = ACTIONS[probes,teacher] ^ diagnostic_errors
        # Cache prefix losses, then charge one extra row where appropriate.
        losses = np.cumsum(ACTIONS[ids] != labels[:,None],axis=0,dtype=np.int16)
        cache = {}

        def test(m, x=None, y=None):
            key = (m,x,y)
            if key not in cache:
                scores = losses[m-1]
                if x is not None:
                    scores = scores + (ACTIONS[probes[x]] != dy[y])
                model = int(ranks[1][np.argmin(scores[ranks[1]])])
                if i < 32:
                    rows = ids[:m] if x is None else np.append(ids[:m],probes[x])
                    values = labels[:m] if y is None else np.append(labels[:m],dy[y])
                    assert model == train(rows,values,ranks[1])
                cache[key] = (int(model==truth),m+int(x is not None),
                              np.mean(ACTIONS[:,model]==ACTIONS[:,truth]))
            return cache[key]

        arms = np.empty((2,len(NAMES),3))
        common_lengths = []
        for d,side in enumerate(directions):
            u = 1-d
            m = int(np.searchsorted(costs[side],BUDGET-4,side="right"))
            common_lengths.append(m)
            m_full = int(np.searchsorted(costs[side],BUDGET-2,side="right"))
            extra = int(COST[side,probes[u],teacher])
            m_early = int(np.searchsorted(costs[side],BUDGET-2-extra,side="right"))
            assert m <= m_early <= m_full
            arms[d] = [test(m,d,d),test(m,u,u),test(m,d,u),test(m),
                       test(m_full,d,d),test(m_early,u,u)]
        avg = arms.mean(axis=0)
        assert avg[0,1] == avg[1,1] == avg[2,1] == avg[3,1]+1
        if common_lengths[0]==common_lengths[1]:
            assert np.array_equal(avg[0],avg[1])
        result[change] = avg
        indicators[change] = (directions[0]!=directions[1],
                              common_lengths[0]!=common_lengths[1],
                              avg[0,0]!=avg[1,0])
    return result, indicators


def summarize(runs):
    data, events = map(np.stack,zip(*runs))
    yield ["scope","policy","reference","exact","se_difference","records",
           "uniform_accuracy","orders_differ","lengths_differ","exact_contrast_nonzero"]
    for scope, s in (("stable",0.),("reversed",1.),("mixture",REVERSAL)):
        mix = (1-s)*data[:,0] + s*data[:,1]
        ev = ((1-s)*events[:,0] + s*events[:,1]).mean(axis=0)
        for j,name in enumerate(NAMES):
            a,b,c = mix[:,j].mean(axis=0)
            yield [scope,name,"",a,"",b,c,*ev]
        for l,r in PAIRS_TO_REPORT:
            diff = mix[:,l]-mix[:,r]
            a,b,c = diff.mean(axis=0)
            yield [scope,NAMES[l],NAMES[r],a,diff[:,0].std(ddof=1)/np.sqrt(len(diff)),b,c,"","",""]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    runs = [evaluate(i) for i in range(GROUPS)]
    rows = [[x if isinstance(x,str) else f"{x:.9f}" for x in row]
            for row in summarize(runs)]
    for row in rows:
        print(",".join(row))
    if args.write:
        with Path(__file__).with_name("record_value_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
