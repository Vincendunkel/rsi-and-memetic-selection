"""Chapter 36. Paired network comparisons after independent local search."""
import argparse
from collections import Counter
from itertools import permutations, product
from math import factorial
from pathlib import Path


def population(n, compress=True):
    pool = Counter()
    for pi in permutations(range(n)):
        for x in range(n):
            while pi[x] < x:
                x = pi[x]
            rule = tuple(min(j, pi[j]) for j in range(x+1)) if compress else pi
            pool[x, rule] += 1
    return pool


def consensus(x, rules, graph):
    for _ in range(sum(x)+1):
        a, b, c = x
        i, j, k = rules
        if graph == "complete":
            m = min(x)
            y = min(m, i[a]), min(m, j[b]), min(m, k[c])
        else:
            y = min(a, c, i[a]), min(b, a, j[b]), min(c, b, k[c], a if graph == "shortcut" else c)
        if y == x:
            assert a == b == c
            return a
        x = y
    raise AssertionError("Potential did not decrease")


def archive(x, rules):
    seen = set(x)
    queue = list(seen)
    while queue:
        z = queue.pop()
        for bound, rule in zip(x, rules):
            if z <= bound and rule[z] < z and rule[z] not in seen:
                seen.add(rule[z])
                queue.append(rule[z])
    return min(seen)


def compare(n, compress=True):
    pool = population(n, compress)
    totals = Counter()
    for group in product(pool, repeat=3):
        (a, i), (b, j), (c, k) = group
        mass = pool[group[0]]*pool[group[1]]*pool[group[2]]
        x, rules = (a, b, c), (i, j, k)
        initial = min(x)
        if initial == 0:
            totals[0, 0, 0, 0, 0] += mass
            continue
        results = tuple(consensus(x, rules, g) for g in ("ring", "shortcut", "complete"))
        saved = archive(x, rules)
        assert saved <= min(results) <= max(results) <= initial
        totals[(initial, *results, saved)] += mass
    assert sum(totals.values()) == (n*factorial(n))**3
    return totals


def study(n):
    totals = compare(n)
    if n <= 4:
        assert totals == compare(n, False)
    eligible = sum(v for key, v in totals.items() if key[0] > 0)
    for col, name in enumerate(("ring", "shortcut", "complete", "archive"), 1):
        def count(test):
            return sum(v for key, v in totals.items() if key[0] and test(key[col], key[1], key[0]))
        win = count(lambda y, r, x: y < r)
        loss = count(lambda y, r, x: y > r)
        new = count(lambda y, r, x: y < x)
        hit = count(lambda y, r, x: y == 0)
        yield [n, name, sum(totals.values()), eligible, new, hit, win, loss,
               f"{hit/eligible:.10f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["labels,protocol,starts,initially_unsolved,improve_best,reach_zero,beat_ring,lose_to_ring,conditional_hit_rate"]
    for n in range(2, 7):
        rows.extend(",".join(map(str, row)) for row in study(n))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("network_transfer_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
