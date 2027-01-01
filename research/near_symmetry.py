"""Chapter 56. Exact discriminant signs near symmetric institutional selection."""
import argparse
from fractions import Fraction as F
from pathlib import Path

from route_lottery import tail, mixed

H = F("0.15903242683368932")
MU = ["0.0005997094498625", "0.0005997096655491",
      "0.0005997098812357", "0.0005997100969223"]


def transforms():
    # Bound each discounted survival deficit with positive, rounded-down terms.
    n, scale = 800, 10**50
    power = scale
    left = right = 0
    for t in range(1, n+1):
        left += int(scale*tail(t, 2))*power
        right += int(scale*mixed(t))*power
        power = power*(H.denominator-H.numerator)//H.denominator
    assert (power+n+n*(n+1))*10**40 < scale
    return 1-H*F(left, scale**2), 1-H*F(right, scale**2)


def disc(a, b, c, d):
    return b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d


def study():
    C, I = transforms()
    A = (1-H/20)*C-I
    B = 3*H*C/100
    u, t = B/(8*I), -A/B
    r = (t-F(1, 2))/u**3
    assert F(".03999") < r < F(".04001")
    assert 0 < B/I < F(".005") and F(".49") < t < F(".51")
    for m in (F(0), F(".01"), F(".5")):
        v = 1-2*m
        val = disc(-v*B, (v-m)*B-v*A, -2*m*I+(v-m)*A+m*B, m*(I+A))
        assert abs(val) > F(1, 10**35)
        assert (val < 0) == (m == F(".01"))
    for offset, text in enumerate(MU, -1):
        m = F(text)
        v = 1-2*m
        coeff = (-v*B, (v-m)*B-v*A, -2*m*I+(v-m)*A+m*B, m*(I+A))
        assert all(abs(z) < F(1, 2) for z in coeff)
        original = disc(*coeff)
        assert abs(original) > F(1, 10**35)
        s = (m-u)/u**3
        assert abs(s-offset) < F(1, 100000)
        # F(1/2+u*z) / (-2*I*u**4), derived independently by rescaling.
        scaled = (4*v, 4*(1+u*u*s-v*u*u*r),
                  s-4*(1+u*u*s)*u*u*r, r)
        reduced = disc(*scaled)
        assert reduced == original*u**6/(2*I*u**4)**4
        limiting = disc(4, 4, F(offset), F(1, 25))
        assert original*limiting > 0
        yield [str(H), text, f"{float(s):.9f}", f"{float(original):.12e}",
               f"{float(reduced):.9f}", str(limiting), 3 if original > 0 else 1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["handoff_exact,flip_exact,scaled_offset,original_discriminant,scaled_discriminant,limit_discriminant,physical_roots"]
    outputs = list(study())
    assert [r[-1] for r in outputs] == [3, 1, 3, 1]
    rows.extend(",".join(map(str, row)) for row in outputs)
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("near_symmetry_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
