"""Chapter 33. One copied operation between independently stalled editors."""
import argparse
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path


def step(s, pi):
    z = min((pi[i] for i in s if pi[i] not in s), default=len(pi))
    return tuple(sorted((*s[:-1], z))) if z < s[-1] else s


def stop(s, pi):
    length = 0
    while (t := step(s, pi)) != s:
        s = t
        length += 1
    return s, length


def study(n, k):
    states = list(combinations(range(n), k))
    starts = comb(n, k)*factorial(n)
    donors = Counter()
    recipients = Counter()
    for pi in permutations(range(n)):
        for s in states:
            t, length = stop(s, pi)
            assert length <= n-k
            donors[t] += 1
            recipients[t, pi, length] += 1
    assert sum(donors.values()) == sum(recipients.values()) == starts
    accepted = resumed = outside = superior = ceiling = transfers = followups = 0
    for (s, pi, length), freq in recipients.items():
        assert step(s, pi) == s
        for d, copies in donors.items():
            z = min((j for j in d if j not in s), default=n)
            if z >= s[-1]:
                continue
            mass = freq*copies
            accepted += mass
            t = tuple(sorted((*s[:-1], z)))
            assert (step(t, pi) != t) == (pi[z] < t[-1] and pi[z] not in t)
            end, more = stop(t, pi)
            assert length+1+more <= n-k
            union = set(s).union(d)
            benchmark = sorted(union)[:k]
            resumed += mass*int(more > 0)
            outside += mass*int(bool(set(end)-union))
            superior += mass*int(sum(end) < sum(benchmark))
            ceiling += mass*int(end == states[0] and s != states[0] and d != states[0])
            transfers += mass*(sum(s)-sum(t))
            followups += mass*(sum(t)-sum(end))
    total = starts**2
    assert 0 <= superior <= outside <= resumed <= accepted <= total
    assert (resumed > 0) == (n-k >= 2)
    assert (superior > 0) == (n-k >= 2)
    if n <= 4:
        # Independent pair scan using sets and explicit candidate scores.
        def optimize(s, pi):
            while True:
                options = [s]+[(s-{max(s)})|{pi[i]} for i in s if pi[i] not in s]
                best = min(options, key=sum)
                if best == s:
                    return s
                s = best

        pool = [(optimize(set(s), pi), pi) for pi in permutations(range(n)) for s in states]
        audit = Counter()
        for s, pi in pool:
            for d, _ in pool:
                options = [s]+[(s-{max(s)})|{j} for j in d-s]
                t = min(options, key=sum)
                result = optimize(t, pi)
                audit[t != s, result != t, sum(result) < sum(sorted(s|d)[:k])] += 1
        for col, expected in enumerate((accepted, resumed, superior)):
            assert sum(v for key, v in audit.items() if key[col]) == expected
    scale = total*n*(n+1)//2
    return [n, k, total, accepted, resumed, outside, superior, ceiling,
            f"{100*transfers/scale:.9f}", f"{100*followups/scale:.9f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["branches,capacity,pairs,accepted,resumed,outside_union,beat_union,both_suboptimal_to_optimal,copy_gain_pp,autonomous_gain_pp"]
    for n in range(2, 7):
        for k in range(1, n):
            rows.append(",".join(map(str, study(n, k))))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("horizontal_transfer_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
