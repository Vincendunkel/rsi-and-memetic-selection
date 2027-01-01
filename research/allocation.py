"""Chapter 13. Exact budget allocation checks using the Chapter 12 kernel."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import sys
sys.dont_write_bytecode = True
from finite_memory import kernel


def optimize(n, rounds, budget, e):
    """Minimize terminal pair correlation. First transition costs one slot."""
    if rounds < 1 or not rounds <= budget <= 1+n*(rounds-1):
        raise ValueError("Budget must be feasible with one initial teacher.")
    d = (1-2*e)**2

    @lru_cache(None)
    def solve(t, b):
        if t == 1:
            return d, (1,)
        choices = []
        for k in range(max(1, b-1-n*(t-2)), min(n, b-t+1)+1):
            old, schedule = solve(t-1, b-k)
            choices.append((d*(F(1, k)+(1-F(1, k))*old), schedule+(k,)))
        return min(choices)

    return solve(rounds, budget)


def enumerate_schedules(n, rounds, e, budget=None):
    matrices = {k: kernel(n, k, e, exact=True) for k in range(1, n+1)}
    for tail in product(range(1, n+1), repeat=rounds-1):
        if budget is not None and 1+sum(tail) != budget:
            continue
        p = matrices[1][n]
        for k in tail:
            p = p @ matrices[k]
        moment = sum(v*F(2*i-n, n)**2 for i, v in enumerate(p))
        corr = (n*moment-1)/(n-1)
        accuracy = F(1, 2) + sum(abs(p-p[::-1]))/4
        yield (1,)+tail, (corr, accuracy)


def check():
    comparisons = schedules = 0
    for n in (2, 3, 4, 5):
        for e in (F(1, 20), F(1, 5), F(2, 5)):
            records = dict(enumerate_schedules(n, 5, e))
            schedules += len(records)
            for b in set(map(sum, records)):
                corr, ks = optimize(n, 5, b, e)
                assert corr == min(v[0] for s, v in records.items() if sum(s)==b)
                assert records[ks][0] == corr
                comparisons += 1
            baseline = records[(1,)*5][1]
            for ks, (corr, acc) in records.items():
                if ks[-1] <= 2:
                    assert acc == baseline
                assert records[tuple(sorted(ks))][0] <= corr
    print(f"{schedules} schedules and {comparisons} budget optima verified.")
    n, e, budget = 12, F(1, 20), 7
    records = dict(enumerate_schedules(n, 5, e, budget))
    assert len(records) == 10
    opt = optimize(n, 5, budget, e)[1]
    best = max(records, key=lambda s: records[s][1])
    assert opt == (1,1,1,2,2) and best == (1,1,1,1,3)
    for ks, (corr, acc) in sorted(records.items()):
        moment = (1+(n-1)*corr)/n
        print(ks, f"E[M^2]={float(moment):.9f}, accuracy={float(acc):.9f}")
    assert records[best][1] > records[opt][1]
    assert records[best][0] > records[opt][0]


if __name__ == "__main__":
    check()
