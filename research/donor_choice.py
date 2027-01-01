"""Chapter 34. Selecting one donor from an independent panel."""
import argparse
from collections import Counter
from itertools import permutations
from math import comb, factorial, fsum
from pathlib import Path


def endpoints(n):
    counts = Counter()
    for x in range(n):
        for length in range(n-x):
            counts[x, length] = (comb(n-1-x, length)*(n-x-length)
                                 * factorial(n-1-length))
    assert sum(counts.values()) == n*factorial(n)
    return counts


def brute(n, m, nearest):
    def run(x, pi):
        length = 0
        while pi[x] < x:
            x = pi[x]
            length += 1
        return x, length

    pool = [(run(i, pi), pi) for pi in permutations(range(n)) for i in range(n)]
    assert Counter(xl for xl, _ in pool) == endpoints(n)
    freq = Counter(x for (x, _), _ in pool)
    # Enumerate donor endpoint tuples independently of the order-statistic formula.
    panels = Counter({(z,): f for z, f in freq.items()})
    if m == 2:
        panels = Counter({(z, y): f*g for (z,), f in panels.items() for y, g in freq.items()})
    wins = restarts = total_rank = 0
    for (x, _), pi in pool:
        for panel, mass in panels.items():
            z = (max if nearest else min)((j for j in panel if j < x), default=x)
            y, steps = run(z, pi)
            wins += mass*(z < x)
            restarts += mass*(steps > 0)
            total_rank += mass*y
    total = len(pool)**(m+1)
    return wins/total, restarts/total, total_rank/(n*total)


def evaluate(n):
    counts = endpoints(n)
    total = n*factorial(n)
    freq = [sum(counts[x, l] for l in range(n-x)) for x in range(n)]
    cumulative = [0]
    for f in freq:
        cumulative.append(cumulative[-1]+f)
    # Conditional expected terminal rank for an imported z and b unused images.
    end = {}
    for b in range(1, n):
        for z in range(b):
            tails = []
            prob = 1.
            for t in range(1, z+1):
                prob *= (z-t+1)/((b-t+1)*t)
                tails.append(prob*(z+1)/(t+1))
            end[b, z] = z-fsum(tails)
    # Average over recipient histories before applying the panel rule.
    joint = {}
    for x in range(1, n):
        histories = [(n-l-1, counts[x, l]/total) for l in range(n-x)]
        for z in range(x):
            joint[x, z] = (fsum(p*z/b for b, p in histories),
                           fsum(p*(x-end[b, z])/n for b, p in histories))
    base = fsum((f/total)*x/n for x, f in enumerate(freq))
    for m in (1, 2, 4, 8, 16, 64, 256):
        accept = fsum((freq[x]/total)*(1-((total-cumulative[x])/total)**m)
                      for x in range(n))
        for nearest in (False, True):
            restart = direct = gain = 0.
            for (x, z), (p, g) in joint.items():
                excluded = (cumulative[x]-cumulative[z+1] if nearest else cumulative[z])
                mass = ((total-excluded)/total)**m-((total-excluded-freq[z])/total)**m
                restart += mass*p
                direct += mass*(freq[x]/total)*(x-z)/n
                gain += mass*g
            assert 0 <= restart <= accept+1e-12 and 0 <= direct <= gain+1e-12
            if n <= 6 and m <= 2:
                ref = brute(n, m, nearest)
                assert max(abs(a-b) for a, b in zip(ref, (accept, restart, base-gain))) < 1e-11
            yield [n, m, "nearest" if nearest else "best",
                   *(f"{v:.10f}" for v in (accept, restart, direct, gain-direct, base-gain))]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["branches,donors,rule,copy_rate,restart_rate,direct_rank_gain,later_rank_gain,final_rank"]
    for n in (2, 3, 4, 5, 6, 8, 16, 32, 64, 128):
        rows.extend(",".join(map(str, row)) for row in evaluate(n))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("donor_choice_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
