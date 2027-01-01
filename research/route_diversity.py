"""Chapter 40. Shared and independent barriers at matched marginal difficulty."""
import argparse
from fractions import Fraction as F
from math import comb, prod
from pathlib import Path


def multiply(left, right):
    result = [0]*(len(left)+len(right)-1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i+j] += x*y
    return result


def moments(a, n):
    result = [F(1)]
    for k in range(1, n+1):
        result.append(result[-1]*k/(a+k))
    return result


def probability(sizes, t, mu, shared):
    factors = [[1]*(s*t+1) for s in sizes]
    if not shared:
        return prod(sum(mu[:len(f)])/len(f) for f in factors)
    poly = [1]
    for f in factors:
        poly = multiply(poly, f)
    return sum(v*p for v, p in zip(poly, mu))/sum(poly)


def signed_check(sizes, t, a, shared):
    # Direct expansion in q rather than 1-q.
    factors = [[F((-1)**j*comb(s*t, j), j+1) for j in range(s*t+1)]
               for s in sizes]
    def integrate(poly):
        return sum(v*a/(a+j) for j, v in enumerate(poly))
    if not shared:
        return prod(integrate(f) for f in factors)
    poly = [1]
    for f in factors:
        poly = multiply(poly, f)
    return integrate(poly)


def study():
    layouts = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
    for a in (F(1, 2), F(1), F(3, 2), F(3)):
        mu = moments(a, 128)
        values = {}
        for sizes in layouts:
            for shared in (False, True):
                d = len(sizes)
                positive = (a > 1 and d > 1) if shared else d*min(a, 1) > 1
                tail = [probability(sizes, t, mu, shared) for t in range(33)]
                assert tail[0] == 1
                assert all(x > y for x, y in zip(tail, tail[1:]))
                for t in range(5):
                    assert tail[t] == signed_check(sizes, t, a, shared)
                values[sizes, shared] = tail
                if shared:
                    independent = values[sizes, False]
                    assert all((x == y if d == 1 else x > y)
                               for x, y in zip(tail[1:], independent[1:]))
                for t in (1, 4, 16, 32):
                    yield [str(a), "+".join(map(str, sizes)), "shared" if shared else "private",
                           t, f"{float(tail[t]):.10g}", f"{float(sum(tail[:t])):.9f}",
                           "positive" if positive else "zero"]
        for shared in (False, True):
            for t in range(1, 33):
                seq = [values[layout, shared][t] for layout in layouts]
                assert all(x > y for x, y in zip(seq, seq[1:]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["shape,teams_per_route,barrier,rounds,unresolved,mean_rounds_capped,long_run_speed"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("route_diversity_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
