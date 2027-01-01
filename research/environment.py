"""Chapter 18. A paired intervention on transfer after an environmental change."""
import argparse
import csv
from pathlib import Path
import sys

import numpy as np
sys.dont_write_bytecode = True
from stopping import ACTIONS, BUDGET, COST, PAIRS, emit, train

SEED = 18035
GROUPS = 8192
PILOTS = (1, 2, 4)
POLICIES = ["inherit", "reverse"] + [
    name for k in PILOTS for name in (f"pilot{k}", f"discard{k}")
]


def contexts(uniforms, pair, fast):
    probabilities = np.full(8, .5)
    probabilities[PAIRS[pair]] = (.75, .25) if fast == 0 else (.25, .75)
    return (uniforms < probabilities) @ (2**np.arange(7, -1, -1))


def choose(model, inherited, pilot):
    # Reading both fitted bits allows evaluation of both query orders.
    cost = COST[:, pilot, model].sum(axis=1)
    return 1-inherited if cost[1-inherited] < cost[inherited] else inherited


def population(i):
    rng = np.random.default_rng(np.random.SeedSequence([SEED, i]))
    pair = rng.integers(len(PAIRS))
    inherited = int(rng.integers(2))
    truth = pair*16+7
    stream = rng.random((2, BUDGET, 8))
    calibration = rng.random((max(PILOTS), 8))
    ranks = [rng.permutation(ACTIONS.shape[1]) for _ in range(2)]
    noise = rng.random((2, BUDGET)) < .1
    first = contexts(stream[0], pair, inherited)
    n, _, y = emit(truth, first, noise[0], inherited, False)
    model = train(first[:n], y, ranks[0])
    out = np.empty((2, len(POLICIES), 5))
    for change in (0, 1):
        local = inherited ^ change
        ids = contexts(stream[1], pair, local)
        pilot = contexts(calibration, pair, local)
        costs = np.cumsum(COST[:, ids, model], axis=1)
        y = ACTIONS[ids, model] ^ noise[1]
        fits = {}
        policies = [(inherited, 0), (1-inherited, 0)]
        for k in PILOTS:
            policies.extend([(choose(model, inherited, pilot[:k]), k), (inherited, k)])
        for j, (side, k) in enumerate(policies):
            available = BUDGET - 2*k
            m = int(np.searchsorted(costs[side], available, side="right"))
            assert costs[side,m-1] <= available and (m == BUDGET or costs[side,m] > available)
            if m not in fits:
                fits[m] = train(ids[:m], y[:m], ranks[1])
            student = fits[m]
            out[change,j] = (m, side != inherited, student == truth,
                             np.mean(ACTIONS[:,student] == ACTIONS[:,truth]), model == truth)
    return out


def results():
    data = np.stack([population(i) for i in range(GROUPS)])
    assert np.all(data[:,:,0,4] == data[:,0:1,0,4])
    yield ["environment", "policy", "groups", "records", "switch_rate", "exact",
           "uniform_accuracy", "first_exact", "delta_inherit", "se_inherit",
           "delta_paid_control", "se_paid_control"]
    for change, label in enumerate(("stable","reversed")):
        for j, policy in enumerate(POLICIES):
            arr = data[:,change,j]
            diff = arr[:,2]-data[:,change,0,2]
            values = [*arr.mean(axis=0), diff.mean(), diff.std(ddof=1)/np.sqrt(GROUPS)]
            if policy.startswith("pilot"):
                paid = arr[:,2]-data[:,change,j+1,2]
                values.extend([paid.mean(),paid.std(ddof=1)/np.sqrt(GROUPS)])
            line = [label,policy,GROUPS]+[f"{x:.8f}" for x in values]
            yield line + [""]*(12-len(line))
    # Use the paired influence function across independent population blocks.
    contrast = data[:,:,1,2]-data[:,:,0,2]
    stable, changed = contrast.mean(axis=0)
    crossing = -stable/(changed-stable)
    influence = ((-changed)*contrast[:,0]+stable*contrast[:,1])/(changed-stable)**2
    print("Reversal break-even and paired delta-method SE:",
          crossing,influence.std(ddof=1)/np.sqrt(GROUPS), file=sys.stderr)


def check():
    # With the correct OR rule, a one-record pilot switches only on (0,1)
    # when the inherited order checks bit 0 first.
    for pair in range(len(PAIRS)):
        for side in (0,1):
            for x in (0,1):
                for y in (0,1):
                    bits = np.zeros(8, dtype=int)
                    bits[PAIRS[pair][side]] = x
                    bits[PAIRS[pair][1-side]] = y
                    idx = bits @ (2**np.arange(7,-1,-1))
                    assert (choose(pair*16+7, side, [idx]) != side) == (x==0 and y==1)
    # Force all four relevant-bit patterns and confirm the environmental swap.
    u = np.array([[a,b]+[.5]*6 for a in (.1,.5,.9) for b in (.1,.5,.9)])
    a,b = contexts(u,0,0), contexts(u,0,1)
    assert np.all((a>>7) >= (b>>7)) and np.all(((a>>6)&1) <= ((b>>6)&1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    check()
    rows = list(results())
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with Path(__file__).with_name("environment_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
