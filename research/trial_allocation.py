"""Chapter 38. Optimal serial archive search using exact conditional probabilities."""
import argparse
from functools import cache
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import prod, factorial
from pathlib import Path

from donor_choice import endpoints


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask -= bit


def initial(group):
    seeds = sum(1 << s for s in set(s for s, b in group))
    teams = tuple(sorted((b, (1 << s)-2, (1 << s)-2) for s, b in group))
    return seeds, teams


def choices(seeds, teams):
    for i, (b, inputs, images) in enumerate(teams):
        if i and teams[i] == teams[i-1]:
            continue
        for z in bits(inputs & seeds):
            yield b, z, i


@cache
def value(seeds, teams, budget, mode):
    if not budget:
        return F(0)
    actions = list(choices(seeds, teams))
    if not actions:
        return F(0)
    if budget == 1:
        return F(1, min(actions)[0])
    if mode != "optimal":
        actions = [min(actions, key=lambda a: (a[0], -a[1] if mode == "high" else a[1], a[2]))]
    return max(action_value(seeds, teams, budget, mode, a) for a in actions)


def action_value(seeds, teams, budget, mode, action):
    b, z, i = action
    _, inputs, images = teams[i]
    others = teams[:i]+teams[i+1:]
    def future(pool, left):
        team = b-1, inputs ^ (1 << z), left
        return value(pool, tuple(sorted(others+(team,))), budget-1, mode)
    score = F(1)
    high = b-1-images.bit_count()
    if high:
        score += high*future(seeds, images)
    for y in bits(images):
        pool = seeds | (1 << y) if y < z else seeds
        score += future(pool, images ^ (1 << y))
    return score/b


def check_example():
    """Replay the two policies on all 3! 4! 4! hidden completions."""
    seeds0, teams0 = initial(((3, 3), (4, 4), (4, 4)))
    for mode, expected in (("optimal", F(215, 288)), ("high", F(71, 96))):
        assert value(seeds0, teams0, 4, mode) == expected
        hits = 0
        for maps in product(permutations(range(3)), permutations(range(4)), permutations(range(4))):
            seeds = seeds0
            sites = list(zip(teams0, maps))
            for h in range(4, 0, -1):
                teams = tuple(t for t, pi in sites)
                actions = list(choices(seeds, teams))
                if not actions:
                    break
                if mode == "optimal":
                    a = max(actions, key=lambda a: action_value(seeds, teams, h, mode, a))
                else:
                    a = min(actions, key=lambda a: (a[0], -a[1], a[2]))
                b, z, i = a
                (_, inputs, images), pi = sites[i]
                y = pi[z]
                if y == 0:
                    hits += 1
                    break
                if y < z:
                    seeds |= 1 << y
                sites[i] = ((b-1, inputs ^ (1 << z), images ^ (1 << y)), pi)
                sites.sort(key=lambda pair: pair[0])
        assert F(hits, 3456) == expected
    for remaining in (1, 2):
        teams = ((2, 4, 1 << remaining), (3, 6, 12), (4, 14, 14))
        assert action_value(26, teams, 2, "optimal", (3, 1, 1)) == F(1, 2)
        assert action_value(26, teams, 2, "optimal", (4, 3, 2)) == F(13, 24)


def study(n):
    counts = {(s, n-l-1): c for (s, l), c in endpoints(n).items() if s}
    total = sum(counts.values())**3
    groups = []
    for group in combinations_with_replacement(counts, 3):
        mass = 6*prod(counts[g] for g in group)//prod(factorial(v) for v in Counter(group).values())
        groups.append((*initial(group), mass))
    assert sum(g[2] for g in groups) == total
    last = 0
    for budget in range(1, 5):
        sums = Counter()
        skip = 0
        for seeds, teams, mass in groups:
            scores = [value(seeds, teams, budget, mode) for mode in ("optimal", "high", "low")]
            assert scores[0] >= max(scores[1:])
            if budget == 1:
                assert len(set(scores)) == 1
            for i, v in enumerate(scores):
                sums[i] += mass*v
            if scores[0] > max(scores[1:]):
                acts = list(choices(seeds, teams))
                best = min(acts)[0]
                if all(action_value(seeds, teams, budget, "optimal", a) < scores[0]
                       for a in acts if a[0] == best):
                    skip += mass
        assert sums[0] >= last
        last = sums[0]
        yield [n, budget, total, *(str(sums[i]/total) for i in range(3)), skip]
    value.cache_clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    check_example()
    rows = ["labels,trials,groups,optimal,greedy_high,greedy_low,strictly_prefer_lower_hit_chance"]
    for n in range(3, 7):
        rows.extend(",".join(map(str, row)) for row in study(n))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("trial_allocation_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
