"""Chapter 45. Entry under a head-to-head prize and a deadline-specific bounty."""
import argparse
from fractions import Fraction as F
from pathlib import Path


def threshold(m, d):
    a = m*d+1
    return F(2*a+m+1, (a+1)*(a+m+1))


def payoff(m, d, gap):
    a = m*d+1
    return (gap-F(1, a+1))/a


def optimum(m, gap):
    if gap <= 0:
        return None
    lo, hi = -1, 1
    while threshold(m, hi) > gap:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if threshold(m, mid) > gap:
            lo = mid
        else:
            hi = mid
    return hi


def best(m, gap):
    d = optimum(m, gap)
    return F(0) if d is None else payoff(m, d, gap)


def bounty(m, target):
    return (m*target+1)*max(best(m, g)-payoff(m, target, g) for g in (F(0), F(1, 2)))


def study():
    for m in (2, 3, 4, 8, 16):
        for d in range(33):
            assert threshold(m, d) > threshold(m, d+1)
            g = threshold(m, d)
            assert payoff(m, d, g) == payoff(m, d+1, g)
            assert optimum(m, g) == d
        for target in (0, 1, 2, 3, 5, 10):
            bonus = bounty(m, target)
            for i in range(51):
                gap = F(i, 100)
                choice = optimum(m, gap)
                reference = max([F(0)]+[payoff(m, t, gap) for t in range(102)])
                assert reference == best(m, gap)
                assert payoff(m, target, gap)+bonus/(1+m*target) >= reference
                if choice is not None:
                    assert 1/gap <= m*choice+m+2
                    assert m*choice+2 < 2/gap+m
                if i in (0, 1, 5, 10, 20, 25, 40, 50):
                    yield [m, target, str(F(1, 2)-gap), choice if choice is not None else "never",
                           str(reference), str(bonus), str(bonus/(1+m*target))]
    assert optimum(4, F(1, 10)) == 4
    assert bounty(4, 2) == F(1, 5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["labs,target_delay,private_cost,chosen_delay,expected_net_payoff,bounty_threshold,expected_payment_at_threshold"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("challenge_timing_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
