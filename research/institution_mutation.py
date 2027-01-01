"""Chapter 55. Symmetric errors when a successor copies an institutional rule."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import numpy as np

from institution_mix import q_pair


def params(h):
    c, i = q_pair(h)
    k = F(3, 100)*h*c/i
    t = (F(1, 20)-(c-i)/(h*c))/F(3, 100)
    return float(k), float(t)


def fold(k, t):
    # Minimize the strictly convex reciprocal mutation curve.
    a, b = sorted((0. if t < .5 else 1., t))
    A, B, C = 1/(k*t)-1, 1/(k*(1-t)), (2*t-1)/(k*t*(1-t))
    for _ in range(56):
        y = (a+b)/2
        if -A/y**2 + B/(1-y)**2 - C/(y-t)**2 < 0:
            a = y
        else:
            b = y
    y = (a+b)/2
    mu = 1/(2+A/y+B/(1-y)+C/(y-t))
    assert abs(mu-k*y*(1-y)*(y-t)/((2*y-1)*(1+k*(1-y)*(y-t)))) < 1e-14
    return y, mu


def roots(k, t, mu):
    # Ascending coefficients, independently verified by the completion map.
    v = 1-2*mu
    coeff = [mu*(1-k*t), -2*mu+k*(mu*(1+t)-v*t),
             k*(v*(1+t)-mu), -k*v]
    solutions = sorted(z.real for z in np.polynomial.polynomial.polyroots(coeff)
                       if abs(z.imag) < 1e-9 and 0 < z.real < 1)
    for y in solutions:
        x = mu+v*y
        c = x*(1+k*(y-t))
        assert abs(c/(c+1-x)-y) < 1e-12
    return solutions


def study():
    for h in map(F, (".1", ".15", ".2", ".25", ".3")):
        k, t = params(h)
        assert 0 < k < .01 and 0 < t < 1 and (t < .5 or t > .5+2*k)
        y, critical = fold(k, t)
        assert len(roots(k, t, critical*.99999)) == 3
        assert len(roots(k, t, critical*1.00001)) == 1
        for mu in (1e-6, .00005, .0001, .0002, .0003, .0004, .001, .01, .1, .5):
            sol = roots(k, t, mu)
            assert len(sol) == (3 if mu < critical else 1)
            assert (sol[-1] > .5 if t < .5 else sol[0] < .5)
            yield [str(float(h)), f"{k:.12f}", f"{t:.12f}", f"{y:.12f}",
                   f"{critical:.12f}", str(mu), len(sol),
                   *[f"{v:.10f}" for v in sol], *([""]*(3-len(sol)))]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["handoff,k,t,fold_completion_share,critical_flip,flip,roots,share_1,share_2,share_3"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("institution_mutation_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
