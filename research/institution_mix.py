"""Chapter 50. Invasion and a certified interior stationary assignment."""
import argparse
import sys
from fractions import Fraction as F
from functools import cache
from pathlib import Path

from route_lottery import mixed, tail

SCALE = 10**24
TERMS = 1400
ERROR = F(1, 10**14)


@cache
def scaled_tails():
    return tuple((int(SCALE*tail(t, 2)), int(SCALE*mixed(t))) for t in range(1, TERMS+1))


@cache
def q_pair(rate):
    """Research-only completion chances. The deficit uses positive summands."""
    assert F(1, 40) <= rate <= 1
    num, den = rate.numerator, rate.denominator
    power = SCALE
    c = i = 0
    for sc, si in scaled_tails():
        c += sc*power
        i += si*power
        power = power*(den-num)//den
    # The remaining weighted tail is bounded by the next power.
    assert (power+TERMS+TERMS*(TERMS+1)) * ERROR.denominator < SCALE
    return 1-rate*F(c, SCALE**2), 1-rate*F(i, SCALE**2)


def metrics(h, rho, x):
    delta = h/20
    a = 1-delta*x
    d = rho+(1-rho)*a
    c, i = q_pair(h)
    qc, qi = q_pair(rho*h/d)
    j = (x*qc+(1-x)*qi)/d - (x*c+(1-x)*i)
    f_c, f_i = (1-delta)*(c+j), i+j
    return f_c-f_i, f_c/f_i


def certificate():
    h, rho = F(614, 10000), F(1, 2)
    delta = h/20
    l = delta*(1-rho)
    curvature = delta*(2*l/(1-delta)**2+2*l*l/(1-delta)**3)
    assert curvature < F(1, 100000)
    gap = lambda x: metrics(h, rho, x)[0]
    mesh = [gap(F(j, 16)) for j in range(17)]
    # Each endpoint error is at most 3*ERROR. Bound every derivative via a secant.
    assert all(16*(b-a+6*ERROR) < -F(1, 1000000) for a, b in zip(mesh, mesh[1:]))
    assert curvature/16 < F(1, 1000000)
    lo, hi = F(58, 100), F(59, 100)
    assert gap(lo) > 3*ERROR and gap(hi) < -3*ERROR
    for _ in range(12):
        x = (lo+hi)/2
        g = gap(x)
        assert abs(g) > 3*ERROR
        if g > 0:
            lo = x
        else:
            hi = x
    return lo, hi


def density_check():
    """Independent quadrature over y = -log(1-p) in the selected example."""
    import numpy as np
    nodes, weights = np.polynomial.legendre.leggauss(40)
    y = (np.arange(800)[:, None]+.5+.5*nodes)*.2
    weights = weights*.1
    # With k incumbent users, y is k times one unit exponential plus
    # 4-k independent unit exponentials. Zero and one incumbent give the same law.
    f0 = y**3*np.exp(-y)/6
    f2 = 2*np.exp(-y/2)-(y+2)*np.exp(-y)
    f3 = .5*(np.exp(-y/3)-np.exp(-y))
    f4 = .25*np.exp(-y/4)
    lottery = (5*f0+6*f2+4*f3+f4)/16
    for density in (f0, f2, f3, f4, lottery):
        assert abs((weights*density).sum()-1) < 1e-13
    h = .0614
    u = -np.expm1(-y)/(1-(1-h)*np.exp(-y))
    for share in (0, .5, .586883, 1):
        fresh = share*f2+(1-share)*lottery
        inherited = fresh/(.5+.5*(1-share*h*.05)*u)-fresh
        c = ((inherited+f2)*weights*u).sum()*(1-h*.05)
        i = ((inherited+lottery)*weights*u).sum()
        reference = metrics(F("0.0614"), F(1, 2), F(str(share)))[0]
        assert abs(c-i-float(reference)) < 2e-14


def study():
    density_check()
    lo, hi = certificate()
    print(f"Certified share in [{lo}, {hi}]", file=sys.stderr)
    for h in (F(5, 100), F(6, 100), F(614, 10000), F(62, 1000), F(1, 10)):
        for rho in (F(1, 2), F(3, 4), F(1)):
            for x in (F(0), F(1, 4), F(1, 2), F(58, 100), F(59, 100), F(3, 4), F(1)):
                g, ratio = metrics(h, rho, x)
                assert abs(g) > 3*ERROR
                if rho == 1:
                    assert metrics(h, rho, 0) == (g, ratio)
                yield [float(h), float(rho), float(x), f"{float(g):.13f}", f"{float(ratio):.13f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["handoff,fresh_probability,C_share,C_minus_I_scaled,C_to_I_completion_ratio"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("institution_mix_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
