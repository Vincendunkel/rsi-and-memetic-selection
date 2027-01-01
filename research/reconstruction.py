"""Chapter 11. Exact enumeration of terminal observations on small trees."""
from fractions import Fraction as F
from itertools import product


def bounds(schedule):
    p = F(1)
    second = F(1)
    inverse = F(0)
    for b, lam in schedule:
        if b < 2 or not 0 < lam <= 1:
            raise ValueError("Use b >= 2 and positive correlations <= 1")
        inverse += 1 / (b * b * p)
        p *= b * lam**2
        second += (1 - lam**2) / p
    return 1 / second, min(F(1), 1 / (inverse + 1 / p)), second


def observations(schedule):
    # Each entry stores the two conditional probabilities of an ordered leaf
    # pattern given + and - at the current node, plus the leaf sum.
    law = [(F(1), F(0), 1), (F(0), F(1), -1)]
    for b, lam in reversed(schedule):
        keep = (1 + lam) / 2
        flip = 1 - keep
        child = [(keep*p + flip*q, flip*p + keep*q, s) for p, q, s in law]
        law = [(F(1), F(1), 0)]
        for _ in range(b):
            law = [(p*u, q*v, s+w) for p, q, s in law for u, v, w in child
                   if p*u or q*v]
    return law


def check(schedule):
    law = observations(schedule)
    assert sum(p for p, q, s in law) == sum(q for p, q, s in law) == 1
    scale = F(1)
    for b, lam in schedule:
        scale *= b*lam
    moment = sum((p-q)**2 / (2*(p+q)) for p, q, s in law)
    accuracy = sum(max(p, q) for p, q, s in law) / 2
    second = sum((p+q)*s*s for p, q, s in law) / (2*scale**2)
    lower, upper, predicted = bounds(schedule)
    assert predicted == second
    assert lower <= moment <= upper
    assert moment <= 2*accuracy-1 and (2*accuracy-1)**2 <= moment
    return moment, accuracy


if __name__ == "__main__":
    count = 0
    for branching in [(2,), (3,), (4,), (2, 2), (2, 3), (3, 2), (2, 2, 2)]:
        for correlations in product((F(1, 4), F(3, 5), F(9, 10), F(1)),
                                    repeat=len(branching)):
            check(list(zip(branching, correlations)))
            count += 1
    print(f"{count} finite schedules checked using exact fractions.")
    for b, lam in [(2, F(3, 5)), (3, F(3, 5)), (4, F(1, 2))]:
        low, high, _ = bounds([(b, lam)] * 20)
        print(f"b={b}, correlation={float(lam**20):.8f}, "
              f"information bounds [{float(low):.6f}, {float(high):.6f}]")
    for gamma in (1, 2):
        p = F(1)
        for k in range(1, 101):
            lam_squared = F(k+1, k)**gamma / 4
            assert 0 < lam_squared <= 1
            p *= 4*lam_squared
            assert p == (k+1)**gamma
    print("Variable schedules checked through level 100.")
