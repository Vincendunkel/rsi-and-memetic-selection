"""Exact finite-grid checks for Chapter 10. Standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, log, sqrt


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for rest in compositions(n - i, k - 1):
            yield (i,) + rest


def bounds(p, q):
    if len(p) != 3 or len(q) != 3 or min(*p, *q) < 0 or sum(p) != 1 or sum(q) != 1:
        raise ValueError("Expected two probability triples in order B, missing, A")
    low = sum(abs(x - y) for x, y in zip(p, q)) / 2
    high = 1 - max(0, max(x + y - 1 for x, y in zip(p, q)))
    t = (p[2] - p[0] - q[2] + q[0]) / 2
    return low, high, t


def channel(p, q, error_limit):
    if not 0 <= error_limit < F(1, 2):
        raise ValueError("Error limit must be in [0, 1/2)")
    _, _, t = bounds(p, q)
    m = (p[2] - p[0] + q[2] - q[0]) / 2
    upper = min(t / (1 - 2 * error_limit), 1 - p[1] - abs(m))
    if p[1] != q[1] or t < 0 or upper < t:
        return None
    return t, upper


def check_couplings(n):
    # Exhaust every joint table in integer counts, independently of the formula.
    observed = defaultdict(set)
    for joint in compositions(n, 9):
        p = tuple(sum(joint[i:i + 3]) for i in range(0, 9, 3))
        q = tuple(sum(joint[j::3]) for j in range(3))
        observed[p, q].add(n - sum(joint[::4]))
    assert len(observed) == comb(n + 2, 2) ** 2
    compatible = 0
    for (rows, cols), changes in observed.items():
        p, q = [tuple(F(x, n) for x in v) for v in (rows, cols)]
        low, high, t = bounds(p, q)
        assert (low * n, high * n) == (min(changes), max(changes))
        assert abs(t) <= low
        result = channel(p, q, F(1, 5))
        if result is None:
            assert p[1] != q[1] or t < 0
            continue
        compatible += 1
        for c in (*result, sum(result) / 2):
            e = (1 - t / c) / 2 if c else F(0)
            assert 0 <= e <= F(1, 5)
            residual = (p[0] - c * e, p[1], p[2] - c * (1 - e))
            assert min(residual) >= 0 and sum(residual) == 1 - c
            assert residual == (q[0] - c * (1 - e), q[1], q[2] - c * e)
    print(f"{comb(n+8,8)} joint tables, {len(observed)} marginal pairs, "
          f"{compatible} compatible pairs")


def check_relay():
    # A relay may pass an order, invert it or omit the routine.
    for t1 in (F(0), F(2, 5), F(1)):
        for k in (F(-1, 4), F(0), F(3, 5)):
            for direct in (F(0), F(1, 10)):
                t2 = F(0)
                for z in (-1, 1):
                    for y, prob in [(z, t1), (0, 1 - t1)]:
                        mean = F(1, 10) + k * y + direct * z
                        for outcome in (-1, 1):
                            t2 += F(1, 2) * prob * (1 + outcome * mean) / 2 * z * outcome
                assert t2 == k * t1 + direct


if __name__ == "__main__":
    check_couplings(10)
    check_relay()
    p, q = [tuple(F(k, 10) for k in v) for v in ((1, 2, 7), (5, 2, 3))]
    assert bounds(p, q) == (F(2, 5), 1, F(2, 5))
    assert channel(p, q, F(1, 5)) == (F(2, 5), F(3, 5))
    assert channel(q, p, F(1, 5)) is None
    print(f"95% alignment radius at n=400: {sqrt(log(40)/400):.5f}")
    print("Coupling, channel and relay checks passed.")
