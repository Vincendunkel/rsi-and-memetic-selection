"""Chapter 53. An institutional rule can change its own setup cost."""
import argparse
from fractions import Fraction as F
from pathlib import Path

from institution_mix import q_pair, metrics

H = F(614, 10000)
CENTER = F("0.586883204353")
THETA = F(1, 20)
ERROR = F(5, 10**14)


def payoffs(x, beta):
    theta = THETA-beta*(x-CENTER)
    delta = H*theta
    d = 1-delta*x/2
    c, i = q_pair(H)
    l, r = q_pair(H/(2*d))
    j = (x*l+(1-x)*r)/d-x*c-(1-x)*i
    return (1-delta)*(c+j), i+j


def gap(x, beta):
    c, i = payoffs(x, beta)
    return c-i


def check():
    grid = [F(j, 16) for j in range(17)]
    for x in grid:
        assert gap(x, 0) == metrics(H, F(1, 2), x)[0]
    for left, right in zip(grid, grid[1:]):
        slope = 16*(gap(right, 0)-gap(left, 0))
        assert abs(slope)+32*ERROR+F(1, 16*10**5) < F(2, 10**6)
    # Uniform bounds on minus the partial derivative with respect to setup.
    assert H*(q_pair(H)[0]-ERROR) > F(".06")
    assert H*(2+F(".004")*4/2) < F(".13")
    for x, lo, hi in ((F(0), "0.00001756", "0.00001757"),
                      (F(1), "0.00001789", "0.00001790")):
        direction = 2*x-1
        assert direction*gap(x, F(lo)) < -ERROR
        assert direction*gap(x, F(hi)) > ERROR
    assert gap(F(1, 4), F(".0000177")) < -ERROR
    assert gap(F(1, 2), F(".0000177")) > ERROR


def study():
    check()
    for units in (0, 10, 17, 17.6, 17.7, 17.8, 18, 25, 50, 100):
        beta = F(str(units))/10**6
        for x in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
            c, i = payoffs(x, beta)
            assert abs(c-i) > ERROR
            yield [units, float(x), f"{float(THETA-beta*(x-CENTER)):.12f}",
                   f"{float(c-i):.13f}", f"{float(c/i):.13f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["slope_per_million,C_start_share,setup_probability,scaled_completion_gap,C_over_I"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("procedure_feedback_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
