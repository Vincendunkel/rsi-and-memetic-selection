"""Chapter 39. Success tails and speeds with expanding operation sets."""
import argparse
from fractions import Fraction as F
from math import log, isclose
from pathlib import Path


def survival(m, rounds, refresh):
    # Decompose the failure sequence by the length of its first latent regime.
    tail = [F(1)]
    for t in range(1, rounds+1):
        if not refresh:
            tail.append(F(1, 1+m*t))
            continue
        c = 1-refresh
        tail.append(c**(t-1)*F(1, 1+m*t) + sum(
            c**(j-1)*refresh*tail[t-j]/(1+m*j) for j in range(1, t)))
    return tail


def polynomial_check(m, q, tail):
    # Unnormalized density of difficulty u = 1-p after each failed round.
    # A failure multiplies by u**m, a refresh replaces the density by its mass.
    density = [F(1)]
    for expected in tail[1:]:
        mass = sum(v/(1+m*(j+1)) for j, v in enumerate(density))
        assert mass == expected
        density = [q*mass]+[(1-q)*v for v in density]


def speed(m, q):
    if q == 0:
        return 0.
    if q == 1:
        return m/(m+1)
    q = float(q)
    c = 1-q
    # Truncate only when the geometric upper bound on the omitted sum is small.
    power, j, a = 1., 0, 0.
    while power/q > 1e-14:
        a += power/(1+m*j)
        power *= c
        j += 1
    if m == 1:
        assert isclose(a, -log(q)/c, rel_tol=1e-12)
    return (1-q*a)/(c*a)


def study():
    for m in (1, 2, 4, 8, 16):
        for q in (F(0), F(1, 100), F(1, 10), F(1, 2), F(1)):
            tail = survival(m, 32, q)
            polynomial_check(m, q, tail)
            rate = speed(m, q)
            assert tail[1] == F(1, m+1)
            if q == 1:
                assert all(t == tail[1]**i for i, t in enumerate(tail))
            if q > 0:
                assert 0 < rate <= m/(m+1)
                assert sum(tail) <= 1/rate+1e-12
            for t in (1, 4, 16, 32):
                yield [m, q, t, f"{float(tail[t]):.12g}", f"{float(sum(tail[:t])):.10f}",
                       f"{rate:.10f}", f"{rate/m:.10f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["teams,refresh,rounds,unresolved,mean_rounds_capped,levels_per_round,levels_per_trial"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("frontier_speed_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
