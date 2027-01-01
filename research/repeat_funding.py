"""Chapter 31. Two successive funding decisions under a fixed interface."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path

from two_holes import count


def penalty(n, pair):
    def e(i):
        return (n-4)*(i if i < n-2 else 3) + int(i == n-1)
    i, j = pair
    return e(i) + e(j) + 3*int(i == n-2)


def loss(pair, n, t):
    i, j = pair
    if t == n-1:
        return int(j < t)
    return (n-t)*(int(i < t) + int(j < t)) + int(j < t)


def brute(n, r):
    labels = set(range(n))
    first, before, after = Counter(), Counter(), Counter()
    final = Counter()
    for pi in permutations(range(n)):
        for s in combinations(range(n), n-2):
            state = set(s)
            for step in (1, 2):
                menu = {pi[i] for i in state}
                missing = tuple(sorted(labels-menu))
                candidates = menu-state
                success = bool(candidates and min(candidates) < max(state))
                if success:
                    state.remove(max(state))
                    state.add(min(candidates))
                revised = tuple(sorted(labels-{pi[i] for i in state}))
                if step == 1:
                    first[revised] += r if success else 1
                    mass = r if success else 1
                else:
                    final[revised] += mass*r if success else mass
                    if success:
                        before[missing] += 1
                        after[revised] += 1
    assert len(first) == comb(n, 2) and len(set(first.values())) == 1
    return before, after, final


def study(n):
    pairs = list(combinations(range(n), 2))
    m = len(pairs)
    r = F(2*(n-2), n-4)
    starts = factorial(n)*m
    a = 1-F(4, m)+F(6, n*m)
    before, after = Counter(), Counter()
    for c, p, d in permutations(range(n), 3):
        f = count(n, c, p, d)
        before[tuple(sorted((c, p)))] += f
        after[tuple(sorted((c, d)))] += f
    if n <= 7:
        old, new, final = brute(n, r)
        assert (before, after) == (old, new)
    total = sum(after.values())
    assert len({after[b] + factorial(n-3)*penalty(n, b) for b in pairs}) == 1
    gaps = []
    for t in range(1, n):
        costs = {b: loss(b, n, t) for b in pairs}
        if n <= 12:
            labels = set(range(n))
            for b in pairs:
                delivered = 0
                for target in pairs:
                    worst = max(labels-set(target))
                    delivered += int(worst >= t and min(set(target)-set(b), default=n) < t)
                full = sum(max(labels-set(q)) >= t and q[0] < t for q in pairs)
                assert full-delivered == costs[b]
        center = F(sum(costs.values()), m)
        change = sum((before[b]-after[b])*costs[b] for b in pairs)
        signal = sum(after[b]*(center-costs[b]) for b in pairs)
        assert change <= 0
        gaps.append((change, signal))
    assert gaps[0][1] < 0 and (gaps[-1][1] > 0) == (n >= 10)
    assert sum(x[1] for x in gaps) < 0
    if n < 10:
        assert all(x[1] < 0 for x in gaps)
    for profile in ("linear", "last_gap"):
        weights = list(range(n, 0, -1))
        if profile == "last_gap":
            weights[:-1] = [w+10000 for w in weights[:-1]]
        diff = [x-y for x, y in zip(weights, weights[1:])]
        change, signal = (sum(g[j]*w for g, w in zip(gaps, diff)) for j in (0, 1))
        cutoff = 1-F(change, signal) if signal > 0 else "none"
        denom = (starts*(1+(r-1)*a) + r*(r-1)*total)*m*sum(weights)
        drift = r*(change+(r-1)*signal)/denom
        if n <= 7:
            scores = Counter()
            for b in pairs:
                for target in pairs:
                    worst = max(set(range(n))-set(target))
                    scores[b] += max([0]+[weights[j]-weights[worst] for j in set(target)-set(b)])
            funded = sum(final[b]*scores[b] for b in pairs)/sum(final.values())
            assert (funded-F(sum(scores.values()), m))/(m*sum(weights)) == drift
        yield [n, profile, r, sum(s > 0 for _, s in gaps), cutoff,
               f"{float(100*drift):.10f}", f"{float(100*F(signal, total*m*sum(weights))):.10f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["branches,profile,first_multiplier,positive_gaps,second_tie,repeat_drift_pp,success_only_drift_pp"]
    for n in (*range(5, 17), 24, 32, 64):
        rows.extend(",".join(map(str, row)) for row in study(n))
    data = "\n".join(rows) + "\n"
    if args.write:
        Path(__file__).with_name("repeat_funding_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
