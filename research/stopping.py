"""Chapter 17. Compare the same two question orders at fixed cost and fixed sample size."""
import argparse
import csv
import sys
from pathlib import Path

import numpy as np
sys.dont_write_bytecode = True
from relay_experiment import X, PAIRS, TABLES, ACTIONS, train

SEED = 17003
GROUPS = 4096
BUDGET = 30
COUNT = 20
# For each program and orientation, store the number of queries needed on each input.
COST = np.empty((2,len(X),ACTIONS.shape[1]), dtype=np.int8)
for side in range(2):
    for pair, (a,b) in enumerate(PAIRS):
        first = (a,b)[side]
        values = TABLES.reshape(16,2,2)
        if side:
            values = values.transpose(0,2,1)
        second_needed = values[:,:,0] != values[:,:,1]
        COST[side,:,pair*16:(pair+1)*16] = 1+second_needed[:,X[:,first]].T


def expected_records(b, q):
    return b/(1+q) - (q/(1+q))**2*(1-(-q)**b)


def emit(model, ids, noise, side, fixed):
    costs = COST[side,ids,model]
    length = COUNT if fixed else int(np.searchsorted(np.cumsum(costs),BUDGET,side="right"))
    labels = ACTIONS[ids[:length],model] ^ noise[:length]
    return length, int(costs[:length].sum()), labels


def population(i):
    rng = np.random.default_rng(np.random.SeedSequence([SEED,i]))
    pair = rng.integers(len(PAIRS))
    fast = int(rng.integers(2))
    a,b = PAIRS[pair]
    oracle = pair*16+7  # 0,1,1,1
    # Independent fresh contexts, with replacement. Marginal frequency of 1
    # is higher on the fast relevant bit. All other bits are fair.
    probabilities = np.full(8,.5)
    probabilities[[a,b]] = (.75,.25) if fast == 0 else (.25,.75)
    bits = rng.random((2,BUDGET,8)) < probabilities
    ids = bits @ (2**np.arange(7,-1,-1))
    noise = rng.random((2,BUDGET)) < .10
    ranks = [rng.permutation(ACTIONS.shape[1]) for _ in range(2)]
    # C = fixed count, F and S = fixed budget with fast or slow founder order.
    # The second letter sets the relay's index convention independently.
    out = {}
    fixed_models = []
    for label in ("CC","FF","FS","SF","SS","RR"):
        model = oracle
        stats = []
        for g,letter in enumerate(label):
            side = fast if letter in ("F","C") else 1-fast
            length, cost, y = emit(model, ids[g], noise[g], side, letter=="C")
            if letter=="R":
                # Replay matching labels under either order, dropping the tail
                # down to the common prefix of the two emitted batches.
                alt, _, alt_y = emit(model, ids[g], noise[g], fast, False)
                length = min(length,alt)
                cost = int(COST[fast,ids[g,:length],model].sum())
                y = y[:length]
                assert np.array_equal(y,alt_y[:length])
            model = train(ids[g,:length],y,ranks[g])
            if label=="CC":
                fixed_models.append(model)
            stats += [length,cost,int(model==oracle)]
        stats.append(np.mean(ACTIONS[:,model] == ACTIONS[:,oracle]))
        out[label] = stats
    # Negative control: switching the order on a fixed-length stream leaves labels unchanged.
    model = oracle
    slow = []
    for g in range(2):
        length, cost, y = emit(model,ids[g],noise[g],1-fast,True)
        model = train(ids[g,:length],y,ranks[g])
        assert model == fixed_models[g]
        slow += [length,cost,int(model==oracle)]
    out["CC_slow"] = [*slow,out["CC"][-1]]
    return out


def checks():
    for q in (0,.25,.75,1.):
        x,y = 0.,1-q
        for b in range(2,61):
            x,y = y,1+(1-q)*y+q*x
            assert abs(y-expected_records(b,q))<1.e-10
    for side in (0,1):
        for model in range(ACTIONS.shape[1]):
            second = PAIRS[model//16,1-side]
            # Flipping the unread bit must change the output exactly when it is needed.
            flipped = np.arange(len(X)) ^ (1 << (7-second))
            assert np.array_equal(COST[side,:,model]==2,
                                  ACTIONS[:,model]!=ACTIONS[flipped,model])


def results():
    runs = [population(i) for i in range(GROUPS)]
    data = {label:np.array([run[label] for run in runs]) for label in runs[0]}
    yield ["schedule","examples_1","checks_1","exact_1","examples_2","checks_2",
           "exact_2","uniform_accuracy","difference_vs_SS","paired_se"]
    for label, arr in data.items():
        d = arr[:,5]-data["SS"][:,5]
        vals = [*arr.mean(axis=0),d.mean(),d.std(ddof=1)/np.sqrt(GROUPS)]
        yield [label,*[f"{x:.8f}" for x in vals]]
    contrast = data["FF"][:,5]-data["FS"][:,5]-data["SF"][:,5]+data["SS"][:,5]
    print("interaction and SE",contrast.mean(),contrast.std(ddof=1)/np.sqrt(GROUPS),file=sys.stderr)
    print("predicted first lengths",expected_records(BUDGET,.25),expected_records(BUDGET,.75),file=sys.stderr)
    for name,left,right in [("first","FS","SS"),("second","SF","SS"),("both","FF","SS")]:
        d = data[left][:,5]-data[right][:,5]
        print(name,"paired wins/losses",int((d>0).sum()),int((d<0).sum()),file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    checks()
    rows = list(results())
    for row in rows:
        print(",".join(row))
    if args.write:
        with Path(__file__).with_name("stopping_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
