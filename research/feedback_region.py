"""Chapter 54. Uncentered setup costs and an interval of bistability."""
import argparse
from fractions import Fraction as F
from pathlib import Path

from institution_mix import q_pair

ERR = F(1, 10**13)
BASE = F(1, 20)
SAVING = F(3, 100)


def scores(h, rho, x):
    theta = BASE-SAVING*x
    delta = h*theta
    d = 1-(1-rho)*delta*x
    c, i = q_pair(h)
    l, r = q_pair(rho*h/d)
    extra = (x*l+(1-x)*r)/d-x*c-(1-x)*i
    return (1-delta)*(c+extra), i+extra


def region():
    low, high = F(".1"), F(".3")
    c, i = q_pair(low)
    assert (c-i+ERR)/(low*(c-ERR)) < F(".043")
    c, i = q_pair(high)
    assert (c-i-ERR)/(high*(c+ERR)) > F(".025")
    assert F(".025")*F(11, 12) > (BASE-SAVING)/(1-high*(BASE-SAVING))
    delta = high*BASE
    slope_bound = 1/(1-delta)-F(1159, 1280)+delta/(1-delta)**2
    assert slope_bound < F(".13")
    assert SAVING*F(11, 12)-BASE*slope_bound > F(".02")


def study():
    region()
    for h in (F(".1"), F(".15"), F(".2"), F(".25"), F(".3")):
        for rho in (F(1, 4), F(1, 2), F(3, 4), F(1)):
            c0, i0 = scores(h, rho, F(0))
            c1, i1 = scores(h, rho, F(1))
            assert c0+ERR < i0 and i1+ERR < c1
            lo, hi = F(0), F(1)
            for _ in range(28):
                mid = (lo+hi)/2
                c, i = scores(h, rho, mid)
                if abs(c-i) <= ERR:
                    lo, hi = mid-2*ERR/(h*F(".02")), mid+2*ERR/(h*F(".02"))
                    break
                if c < i:
                    lo = mid
                else:
                    hi = mid
            if rho == 1:
                c, i = q_pair(h)
                exact = (BASE-(c-i)/(h*c))/SAVING
                assert lo-ERR*1000 < exact < hi+ERR*1000
            yield [float(h), float(rho), f"{float(c0/i0):.9f}", f"{float(i1/c1):.9f}",
                   f"{float((lo+hi)/2):.7f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["handoff,fresh_probability,C_into_I,I_into_C,interior_C_start_share"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("feedback_region_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
