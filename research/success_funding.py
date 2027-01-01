"""Chapter 30. Can a bonus for self-editing offset loss on independent targets?"""
import argparse
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations
import numpy as np

from menu_drift import tables


def study(n, k, profile, weights):
    sets, ids, adj, _, gain = tables(n, k, weights)
    m, degree = adj.shape
    h = (gain > 0).sum(axis=1)
    incoming = h[adj].sum(axis=1)
    score = gain.sum(axis=1)
    scale = m**3 * degree * sum(weights)
    rate = F(int(h.sum()), m*m)
    baseline = F(int(score.sum()), m*m*sum(weights))
    loss = F(int((degree*h - incoming) @ score), scale)
    bonus = F(int(incoming @ score), scale) - rate*baseline
    assert loss > 0
    if k in (1, n-1, n-2):
        eigen = F(degree-n, degree)
        assert all(F(int(a), degree*m)-rate == eigen*(F(int(b), m)-rate)
                   for a, b in zip(incoming, h))
        assert bonus == eigen*loss/(1-eigen)
    if n <= 6:
        # Directly weight each revised editor by three for success and one otherwise.
        numerator = denominator = 0
        for pi in permutations(range(n)):
            for s in sets:
                new = set(s)
                proposed = set(pi[i] for i in s) - new
                if proposed and min(proposed) < max(s):
                    new.remove(max(s))
                    new.add(min(proposed))
                weight = 3 if new != set(s) else 1
                numerator += weight*int(score[ids[tuple(sorted(pi[i] for i in new))]])
                denominator += weight
        assert F(numerator, denominator*m*sum(weights)) == baseline + (2*bonus-loss)/(1+2*rate)
    cutoff = str(1+loss/bonus) if bonus > 0 else "none"
    return [n, k, profile, rate, baseline, loss, bonus, cutoff,
            f"{float(100*(2*bonus-loss)/(1+2*rate)):.8f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["branches,capacity,profile,success,baseline,loss,bonus_covariance,tie_multiplier,drift_at_three_pp"]
    for n in range(2, 11):
        for k in range(1, n):
            for profile, weights in [("linear", list(range(n, 0, -1))),
                                     ("geometric", [2**j for j in reversed(range(n))])]:
                rows.append(",".join(map(str, study(n, k, profile, weights))))
    data = "\n".join(rows) + "\n"
    if args.write:
        Path(__file__).with_name("success_funding_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
