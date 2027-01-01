"""Two-generation synthetic learning experiment, Chapter 16.

Run with --write to regenerate the aggregate CSV. No network or model API.
"""
from itertools import combinations, product
from pathlib import Path
from math import comb
import argparse
import csv
import numpy as np

SEED = 16025
GROUPS = 2048
X = np.array(list(product((0,1), repeat=8)), dtype=np.int8)
PAIRS = np.array(list(combinations(range(8),2)))
CODES = 2*X[:, PAIRS[:,0]] + X[:, PAIRS[:,1]]
TABLES = np.array(list(product((0,1), repeat=4)), dtype=np.int8)
ACTIONS = TABLES[:, CODES].transpose(1,2,0).reshape(len(X),-1)
CHANNELS = ("actions_only", "complete_log", "noisy_log", "shuffled_actions")


def train(rows, labels, ranks):
    # Exact empirical risk minimization over 28 pairs times 16 truth tables.
    # ranks is an independent random permutation fixed across paired arms.
    errors = np.count_nonzero(ACTIONS[rows] != labels[:,None], axis=0)
    return int(ranks[np.argmin(errors[ranks])])


def order(readings, fallback):
    if readings is None or readings.sum() == 0:
        return fallback
    return int(np.sign(readings.sum()))


def simulate(size, groups=GROUPS):
    data = np.zeros((groups, len(CHANNELS), 2, 5))
    for i in range(groups):
        rng = np.random.default_rng(np.random.SeedSequence([SEED,size,i]))
        relevant = rng.integers(len(PAIRS))
        # One of four contexts is unsafe to retry. Other contexts permit retry.
        blocked = rng.integers(4)
        truth = (CODES[:,relevant] != blocked).astype(np.int8)
        oracle = relevant*16 + int(np.flatnonzero((TABLES == (np.arange(4)!=blocked)).all(1))[0])
        assert np.array_equal(ACTIONS[:,oracle],truth)
        rows = rng.permutation(len(X))
        train_rows = (rows[:size],rows[size:2*size])
        test = rows[2*size:]
        assert len(test) and len(np.unique(CODES[test,relevant])) == 4
        ranks = [rng.permutation(ACTIONS.shape[1]) for _ in range(2)]
        action_noise = rng.random((2,size)) < .10
        order_noise = np.where(rng.random((2,size)) < .40,-1,1)
        fallback = rng.choice([-1,1],size=2)
        shuffle = rng.permutation(size)
        for ch,name in enumerate(CHANNELS):
            model = oracle
            # Run both founder orders with common random numbers.
            signs = np.array([1,-1])
            for g,idx in enumerate(train_rows):
                y = ACTIONS[idx,model] ^ action_noise[g]
                if name == "shuffled_actions" and g == 0:
                    y = y[shuffle]
                model = train(idx,y,ranks[g])
                if name in ("complete_log","noisy_log"):
                    noise = order_noise[g] if name=="noisy_log" else np.ones(size,dtype=int)
                    signs = np.array([order(z*noise,fallback[g]) for z in signs])
                else:
                    signs = np.repeat(order(None,fallback[g]),2)
                correct = ACTIONS[test,model] == truth[test]
                exact = int(model == oracle)
                assert exact == int(np.array_equal(ACTIONS[:,model], truth))
                # These endpoints are diagnostic only. Students never see test scores.
                score = np.mean([correct[truth[test]==a].mean() for a in (0,1)])
                match = (signs[0]-signs[1])/2
                data[i,ch,g] = (score, exact, match, exact*match, model//16 == relevant)
    # The first three channels differ only in order availability.
    assert np.array_equal(data[:,0,:,:2],data[:,1,:,:2])
    assert np.array_equal(data[:,0,:,:2],data[:,2,:,:2])
    assert (data[:,0,:,2:4]==0).all()
    assert (data[:,1,:,2]==1).all()
    return data


def expected_alignment(size):
    # A strict majority preserves the sign, a tie has expected alignment zero.
    return sum(int(np.sign(2*k-size))*comb(size,k)*.6**k*.4**(size-k)
               for k in range(size+1))


def summary():
    for size in (12,24,48):
        data = simulate(size)
        for g in range(2):
            for ch,name in enumerate(CHANNELS):
                x = data[:,ch,g]
                delta = x[:,1] - data[:,3,g,1]
                first = data[:,ch,0,1]
                retained = np.mean(first*x[:,1])
                recovered = np.mean((1-first)*x[:,1])
                assert retained+recovered == x[:,1].mean()
                theory = {"actions_only":0., "complete_log":1., "shuffled_actions":0.,
                          "noisy_log":expected_alignment(size)**(g+1)}[name]
                yield [size,g+1,name,GROUPS,*x.mean(axis=0),retained,recovered,theory,delta.mean(),
                       delta.std(ddof=1)/np.sqrt(GROUPS)]


def self_test():
    assert np.unique(ACTIONS,axis=1).shape[1] == 1+1+16+28*10
    ranks = np.arange(ACTIONS.shape[1])
    for i in range(len(PAIRS)):
        for blocked in range(4):
            y = (CODES[:,i] != blocked).astype(np.int8)
            fit = train(np.arange(len(X)),y,ranks)
            assert fit//16 == i and np.array_equal(ACTIONS[:,fit],y)
    assert order(None,-1) == -1 and order(np.array([-1,1]),1) == 1
    assert order(np.array([-1,1,-1]),1) == -1
    # Independent enumeration of losses on a small training subset.
    rows = np.arange(0,256,17)
    y = np.arange(len(rows)) % 2
    losses = [sum(int(table[2*X[j,a]+X[j,b]] != label)
                  for j,label in zip(rows,y)) for a,b in PAIRS for table in TABLES]
    assert train(rows,y,ranks) == np.argmin(losses)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    self_test()
    header = ["examples","generation","channel","groups","balanced_accuracy",
              "exact_rule","order_alignment","joint_alignment","correct_pair",
              "exact_both","exact_after_miss","order_theory","exact_minus_shuffled","paired_se"]
    rows = [header]
    for row in summary():
        rows.append(row[:4]+[f"{val:.8f}" for val in row[4:]])
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with Path(__file__).with_name("relay_results.csv").open("w",newline="",encoding="utf8") as out:
            csv.writer(out,lineterminator="\n").writerows(rows)
