"""Chapter 32. Steady success rates with replacement by independent founders."""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path
from math import comb, factorial


def tails():
    path = Path(__file__).with_name("lineage_drift_results.csv")
    data = {}
    with path.open(encoding="utf8") as f:
        for row in csv.DictReader(f):
            n, k = int(row["branches"]), int(row["capacity"])
            assert int(row["starts"]) == comb(n, k)*factorial(n)
            a = data.setdefault((n, k), [])
            assert int(row["round"]) == len(a)+1
            a.append(F(int(row["accepted"]), int(row["starts"])))
    assert len(data) == 28
    for (n, k), a in data.items():
        assert len(a) == n-k and 1 >= a[0] and a[-1] > 0
        assert a == sorted(a, reverse=True)
        if k == n-2 and n >= 4:
            v = n-2
            assert a[1] == F((comb(v, 2)*(v**3+v)+v**3)*factorial(n-3),
                             comb(n, 2)*factorial(n))
        yield n, k, list(map(float, a))


def equilibrium(a, x, reward):
    def rhs(p):
        q = (1-x)/(p if reward is None else p+(1-p)/reward)
        return x*sum(t*q**i for i, t in enumerate(a))

    lo, hi = x*a[0], 1.
    for _ in range(90):
        mid = (lo+hi)/2
        if rhs(mid) > mid:
            lo = mid
        else:
            hi = mid
    p = (lo+hi)/2
    assert abs(rhs(p)-p) < 1e-12
    # Independent iteration on exact remaining-success classes.
    if reward is not None:
        entrants = [s-t for s, t in zip([1.]+a, a+[0.])]
        state = entrants.copy()
        for step in range(10000):
            out = [x*t for t in entrants]
            scale = (1-x)/(state[0]+reward*sum(state[1:]))
            for i, share in enumerate(state):
                out[max(i-1, 0)] += scale*share*(reward if i else 1)
            if max(abs(y-z) for y, z in zip(state, out)) < 1e-14:
                break
            state = out
        else:
            raise ArithmeticError("Class iteration failed to converge")
        assert abs(sum(out)-1) < 1e-12 and abs(sum(out[1:])-p) < 1e-11
    return p


def generate():
    yield "branches,capacity,max_edits,reset_share,reward,success_share,entrant_fraction_of_successes"
    for n, k, a in tails():
        for x in (.001, .01, .1):
            last = 0.
            points = []
            for r in (1, 4, 20, None):
                p = equilibrium(a, x, r)
                assert p >= last-1e-13
                last = p
                if len(a) == 1:
                    assert abs(p-x*a[0]) < 1e-12
                if len(a) == 2 and r is not None:
                    points.append(((1-x)*r/(1+(r-1)*p), p/x))
                if len(a) == 2 and r is None:
                    (q0, y0), (q1, y1), (q2, y2) = points
                    slope = (y1-y0)/(q1-q0)
                    intercept = y0-slope*q0
                    assert abs(slope-a[1]) < 1e-12 and abs(intercept-a[0]) < 1e-12
                    assert abs(intercept+slope*q2-y2) < 1e-12
                    assert abs(p*p-x*a[0]*p-x*(1-x)*a[1]) < 1e-12
                yield f"{n},{k},{n-k},{x},{r or 'limit'},{p:.12f},{x*a[0]/p:.12f}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = "\n".join(generate())+"\n"
    if args.write:
        Path(__file__).with_name("renewal_selection_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
