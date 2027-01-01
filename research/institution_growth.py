"""Chapter 47. Discounted completion times and institutional reproduction."""
import argparse
from fractions import Fraction as F
from math import log
from pathlib import Path
import numpy as np

from route_lottery import mixed, tail


def ratio_check():
    num = (172, 1393, 4850, 9547, 11704, 9235, 4650, 1413, 224, 12)
    den = (880, 3524, 5856, 5165, 2548, 666, 72)
    assert all(num[i]*den[i-1] > den[i]*num[i-1] for i in range(1, len(den)))
    for t in range(1, 21):
        def poly(p):
            return sum(c*(t-1)**i for i, c in enumerate(p))
        assert F(poly(num), 16*poly(den)) == (mixed(t)-tail(t, 2))/(tail(t-1, 2)-tail(t, 2))


def distributions(n):
    t = np.arange(n+1, dtype=float)
    fixed = 1/((2*t+1)*(t+1)**2)
    lottery = (5/(t+1)**4 + 6*fixed + 4/((3*t+1)*(t+1)) + 1/(4*t+1))/16
    return fixed, lottery


def root(s, b, delay):
    mass = s[:-1]-s[1:]
    t = np.arange(1, len(s))
    lo, hi = 0., 1.
    for _ in range(56):
        z = (lo+hi)/2
        if b*(1-delay*(1-z))*np.sum(mass*z**t) < 1:
            lo = z
        else:
            hi = z
    assert hi**len(s)*s[-1] < 1e-14
    return (lo+hi)/2


def renewal(s, b, delay):
    # Expected births in calendar time, starting with one group at time zero.
    p = s[:-1]-s[1:]
    p = p*(1-delay)+delay*np.r_[0., p[:-1]]
    births = np.ones(len(s))
    for t in range(1, len(s)):
        births[t] = b*np.dot(p[:t], births[t-1::-1])
    return births[-1]/births[-2]


def study():
    ratio_check()
    fixed, lottery = distributions(6000)
    for b in (1.0779688, 1.0779689):
        assert (root(fixed, b, .05) < root(lottery, b, 0)) == (b < 1.07796885)
    t = np.arange(len(fixed))
    for b in (1.01, 1.025, 1.05, 1.1, 1.25, 1.5, 2., 3., 5., 10.):
        z = root(lottery, b, 0)
        phi = 1-(1-z)*np.sum(fixed*z**t)
        critical = np.sum((lottery-fixed)*z**t)/phi
        assert abs(phi*(1-critical*(1-z))*b-1) < 1e-12
        for delay in (0., .01, .02, .05, .08):
            zc = root(fixed, b, delay)
            assert (zc < z) == (delay < critical)
            if b in (1.1, 1.5, 2.):
                assert abs(renewal(fixed[:901], b, delay)-1/zc) < 1e-10
                assert abs(renewal(lottery[:901], b, 0)-1/z) < 1e-10
            yield [b, delay, f"{critical:.10f}", f"{-log(zc):.10f}",
                   f"{-log(z):.10f}", "coordinated" if zc < z else "independent"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["offspring,delay_probability,tie_probability,coordinated_log_growth,independent_log_growth,faster"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("institution_growth_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
