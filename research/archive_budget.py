"""Chapter 37. Live replay and archive scheduling under equal round budgets."""
import argparse
from collections import Counter
from itertools import combinations_with_replacement
from math import factorial, prod
from pathlib import Path

from network_transfer import archive, consensus, population


def run(seeds, rules, mode):
    """Record the best label and cumulative fresh tests after each round."""
    shared = set(seeds)
    live = (min(shared),)*len(seeds)
    tried = [{s} for s in seeds]
    records = []
    tests = 0
    for _ in range(sum(seeds)+1):
        known = min(live)
        results = []
        messages = set()
        for i, (x, rule) in enumerate(zip(live, rules)):
            if mode in ("live", "replay") and x not in tried[i]:
                z = x
            elif mode == "live":
                z = None
            else:
                options = [j for j in shared if j < seeds[i] and j not in tried[i]]
                z = (min if mode == "lowest" else max)(options, default=None)
            if z is not None:
                tried[i].add(z)
                tests += 1
                if rule[z] < z:
                    messages.add(rule[z])
            if mode in ("live", "replay"):
                assert x in tried[i]
                results.append(min(known, rule[x]))
        if mode in ("live", "replay"):
            live = tuple(results)
        shared.update(messages)
        best = min(live) if mode == "live" else min(shared)
        records.append((best, tests))
        if mode == "live":
            done = len(set(live)) == 1 and all(
                x in seen and rule[x] >= x for x, seen, rule in zip(live, tried, rules))
        else:
            backlog = [sum(z < s and z not in seen for z in shared)
                       for s, seen in zip(seeds, tried)]
            largest = seeds.index(max(seeds))
            assert backlog[largest] == max(backlog)
            done = not any(backlog)
        if best == 0 or done:
            break
    else:
        raise AssertionError("Search did not finish")
    return records


def study(n):
    pool = {key: v for key, v in population(n).items() if key[0] > 0}
    modes = ("live", "replay", "lowest", "highest")
    rounds = (1, 2, 3, 4, 6, 12)
    hits, trials, gains, losses = Counter(), Counter(), Counter(), Counter()
    total = 0
    for group in combinations_with_replacement(pool, 3):
        seeds, rules = zip(*group)
        mass = prod(pool[g] for g in group)*6//prod(factorial(f) for f in Counter(group).values())
        total += mass
        traces = {mode: run(seeds, rules, mode) for mode in modes}
        assert traces["live"][-1][0] == consensus(seeds, rules, "complete")
        target = archive(seeds, rules)
        assert all(traces[m][-1][0] == target for m in modes[1:])
        for m in modes[1:]:
            assert len(traces[m]) <= max(1, max(seeds)-1)
        for t in rounds:
            baseline = traces["live"][min(t, len(traces["live"]))-1][0]
            for m, path in traces.items():
                y, used = path[min(t, len(path))-1]
                assert used <= 3*t
                if m == "replay":
                    assert y <= baseline
                hits[t, m] += mass*(y == 0)
                trials[t, m] += mass*used
                gains[t, m] += mass*(y == 0 < baseline)
                losses[t, m] += mass*(baseline == 0 < y)
    assert total == sum(pool.values())**3
    for t in rounds:
        for m in modes:
            key = t, m
            yield [n, t, m, total, hits[key], gains[key], losses[key],
                   f"{hits[key]/total:.10f}", f"{trials[key]/total:.8f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["labels,rounds,policy,eligible,hits,extra_hits,lost_hits,hit_rate,mean_fresh_tests"]
    for n in range(3, 7):
        rows.extend(",".join(map(str, row)) for row in study(n))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("archive_budget_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
