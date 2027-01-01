"""Chapter 44. Matched entry rates with different waiting-time tails."""
import argparse
from fractions import Fraction as F
from math import log, log1p
from pathlib import Path


def mix(m, base, j):
    short, fixed, long = base, 2*base, base*2**(j+1)
    p = lambda d: F(1, 1+m*d)
    w = (p(short)-p(fixed))/(p(short)-p(long))
    assert F(2, 5) <= w < 1
    return ((short, 1-w), (long, w))


def pending(m, d, t):
    if t <= d:
        return F(1, 1+m*t)
    return F(1, (1+(m-1)*t+d)*(1+t-d))


def check(m, horizon, j):
    base = horizon+1
    target = 2*base
    prob = F(1, 1+m*target)
    scheme = mix(m, base, j)
    assert sum(w/(1+m*d) for d, w in scheme) == prob
    assert sum(w*d/(1+m*d) for d, w in scheme) == prob*target
    for t in range(horizon+1):
        assert sum(w*pending(m, d, t) for d, w in scheme) == pending(m, target, t)
    # Correct selection bias among tasks that actually split.
    switched = [(d, w/(1+m*d)/prob) for d, w in scheme]
    assert sum(w for _, w in switched) == 1
    assert [(d, w*prob*(1+m*d)) for d, w in switched] == list(scheme)
    return sum(float(w)*log1p(d) for d, w in scheme)


def study(m, h):
    target = 2*(h+1)
    prob = F(1, 1+m*target)
    terms = [0.]+[check(m, h, j) for j in range(1, 129)]
    for alpha in (1, 2):
        for cap in (1, 2, 4, 8, 16, 32, 64, 128):
            # Distribution of min(J,cap), where P(J>=j) = j**(-alpha).
            weights = [F(1, j**alpha)-F(1, (j+1)**alpha) for j in range(1, cap)]
            weights.append(F(1, cap**alpha))
            assert sum(weights) == 1
            index_mean = sum(w*j for j, w in enumerate(weights, 1))
            assert index_mean == sum(F(1, j**alpha) for j in range(1, cap+1))
            moment = sum(float(w)*terms[j] for j, w in enumerate(weights, 1))
            assert moment >= log(h+1)+float(index_mean)*log(2)*0.4
            yield [m, h, target, str(prob), alpha, cap, f"{float(index_mean):.9f}",
                   f"{moment:.9f}", f"{moment/m:.9f}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["labs,observation_rounds,mean_delay_given_entry,entry_rate,exponent,index_cap,mean_capped_index,mean_log_deadline,lower_bound_mean_rounds"]
    for m, h in ((2, 10), (4, 100), (8, 32)):
        rows.extend(",".join(map(str, row)) for row in study(m, h))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("deadline_tails_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
