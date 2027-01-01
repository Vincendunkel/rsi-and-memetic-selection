"""Chapter 43. Optimal timing of a single independent entry after failures."""
import argparse
from fractions import Fraction as F
from math import log1p, pi
from pathlib import Path
import numpy as np


def post(a, b, j):
    """Midpoint of integral-test bounds on the remaining waiting-time sum."""
    n = len(j)
    area = (log1p((a-b)/(b*(n+1)))/(a-b) if a != b else 1/(b*(n+1)))
    bound = 1/((n+1)*(a+b*n))
    return float(np.sum(1/((j+1)*(a+b*j)))) + area + bound/2, bound/2


def study(m):
    j = np.arange(100000, dtype=float)
    b = m-1
    prior = 0.
    prev = -1.
    for d in range(33):
        a = m*d+1
        wait, err = post(a, b, j)
        nxt, err2 = post(a+m, b, j)
        shift, err3 = post(a+b, b, j)
        assert abs(a*shift-(a-b)*wait-b/a) <= a*err3+abs(a-b)*err+1e-12
        if m == 2 and d == 0:
            assert abs(wait-pi*pi/6) < err
        saved = F(m, a*(a+m))
        threshold = (1/a+nxt-wait)/float(saved)
        uncertainty = (err+err2)/float(saved)
        assert threshold-uncertainty > prev
        prev = threshold+uncertainty
        # Direct sum of the marginal delay, with a telescoping upper bound on the tail.
        k = j+1
        terms = (a+(b-1)*k)/(k*(k+1)*(a+b*k)*(a+1+b*k))
        partial = float(terms.sum())/float(saved)
        remainder = 1/((len(j)+1)*(a+b*(len(j)+1))*float(saved))
        assert partial-uncertainty <= threshold <= partial+remainder+uncertainty
        if d in (0, 1, 2, 3, 4, 5, 8, 16, 32):
            yield [m, d, str(F(1, a)), f"{prior+wait:.9f}", f"{1/(prior+wait):.9f}",
                   f"{threshold:.7f}", f"{uncertainty:.4g}"]
        prior += 1/a


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["labs,delay,entry_probability,mean_research_rounds,speed_before_setup,setup_tie,threshold_truncation_bound"]
    for m in (2, 3, 4, 8, 16):
        rows.extend(",".join(map(str, row)) for row in study(m))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("entry_delay_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
