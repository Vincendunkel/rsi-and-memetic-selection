"""Chapter 35. Optimal choice for terminal repair value after one import."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial
from pathlib import Path

from donor_choice import endpoints


def values(w, horizon):
    n = len(w)
    table = [list(map(F, w[:b])) for b in range(n)]
    for _ in range(horizon):
        table = [[((b-z)*w[z]+sum(table[b-1][:z], F(0)))/b
                  for z in range(b)] for b in range(n)]
    return table


def direct(w, horizon, table):
    for b in range(1, len(w)):
        totals = [0]*b
        for pi in permutations(range(b)):
            for z in range(b):
                i = z
                for _ in range(horizon):
                    if pi[i] >= i:
                        break
                    i = pi[i]
                totals[z] += w[i]
        assert [F(t, factorial(b)) for t in totals] == table[b]


def study(w, profile, horizon):
    n = len(w)
    table = values(w, horizon)
    if n <= 8:
        direct(w, horizon, table)
    if profile == "uneven":
        assert table[5][2:] == [F(73, 5), F(223, 15), F(847, 60)]
    counts = endpoints(n)
    freq = Counter()
    for (x, length), c in counts.items():
        freq[x] += c
    pair_mass = advantage = 0
    interior = 0
    for (x, length), c in counts.items():
        b = n-length-1
        v = table[b]
        if profile != "uneven":
            for i, j, k in combinations(range(x), 3):
                assert v[j] <= max(v[i], v[k])
        else:
            for i, j, k in combinations(range(x), 3):
                interior += int(v[j] > max(v[i], v[k]))
        for i, j in combinations(range(x), 2):
            if v[j] > v[i]:
                weight = 2*c*freq[i]*freq[j]
                pair_mass += weight
                advantage += weight*(v[j]-v[i])
    denom = sum(freq.values())**3
    assert bool(interior) == (profile == "uneven")
    assert 0 <= pair_mass <= denom
    return [n, profile, horizon, interior, f"{pair_mass/denom:.12g}",
            f"{float(100*advantage/(denom*sum(w))):.12g}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["branches,weights,followup_budget,interior_wins,choose_weaker_share,optimal_bonus_pp"]
    for n in (4, 5, 6, 7, 8, 12, 16, 24):
        for name, w in (("linear", list(range(n, 0, -1))),
                        ("geometric", [2**j for j in reversed(range(n))])):
            for h in sorted({0, 1, 2, n-2}):
                rows.append(",".join(map(str, study(w, name, h))))
    rows.append(",".join(map(str, study([20, 16, 12, 11, 2, 1], "uneven", 4))))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("donor_policy_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
