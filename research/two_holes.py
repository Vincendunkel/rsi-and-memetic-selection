"""Chapter 29. Count second edits by the two omitted proposal labels."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path


def direct(n):
    labels = set(range(n))
    counts = Counter()
    for pi in permutations(range(n)):
        for pair in combinations(range(n), 2):
            holes = set(pair)
            for step in (1, 2):
                available = holes.difference(pi[i] for i in holes)
                worst = max(labels - holes)
                if not available or min(available) > worst:
                    break
                chosen = min(available)
                holes.remove(chosen)
                holes.add(worst)
                if step == 2:
                    counts[pi[n-1], pi[chosen], pi[worst]] += 1
    return counts


def count(n, c, p, d):
    v = n - 2
    pairs = comb(v - (p < v), 2)
    forbidden = c - (p < c) if c < v else 0
    residual = forbidden - (d < c) if c < v else 0
    return (factorial(n-3) * (pairs - forbidden + (d < v and p != v))
            + factorial(n-4) * residual)


def check(n):
    v = n - 2
    observed = direct(n) if n <= 8 else None
    total = reversed_pairs = 0
    for c in range(n):
        balance = Counter()
        for p, d in permutations(set(range(n)) - {c}, 2):
            f = count(n, c, p, d)
            if observed is not None:
                assert observed[c, p, d] == f
            total += f
            diff = f - count(n, c, d, p)
            b = lambda i: (n-3)*(i >= v) + int(i < c < v)
            extra = int(d < v and p != v) - int(p < v and d != v)
            assert diff == factorial(n-3)*(b(p) - b(d) + extra)
            reversed_pairs += int(p < d and diff > 0)
            balance[p] += diff
        assert sum(balance.values()) == 0
        assert all(m <= 0 if i < v else m >= 0 for i, m in balance.items())
        if c == n-1:
            assert balance[0] < 0
    starts = comb(n, 2)*factorial(n)
    assert total == (comb(v, 2)*(v**3+v) + v**3)*factorial(n-3)
    assert reversed_pairs == comb(v, 3)
    return f"{n},{'enumeration' if observed is not None else 'formula'},{starts},{total},{Fraction(total, starts)},{reversed_pairs}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["branches,check,starts,second_edits,probability,reversed_pairs"]
    rows.extend(check(n) for n in (*range(4, 13), 16, 24, 32, 64))
    data = "\n".join(rows) + "\n"
    if args.write:
        Path(__file__).with_name("two_holes_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
