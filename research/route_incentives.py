"""Chapter 41. First-round prizes, entry and the equilibrium number of routes."""
import argparse
from fractions import Fraction as F
from math import comb
from pathlib import Path


def premium(m, k):
    other = m-1-k
    return sum(F((-1)**(i+j)*comb(k, i)*comb(other, j), (1+i+j)*2**j)
               * (F(1, 2*(i+1))-F(1, i+2))
               for i in range(k+1) for j in range(other+1))


def prizes(m, k):
    # Direct count by numbers of successful incumbent and private rivals.
    new = old = F(0)
    for i in range(k+1):
        for j in range(m-k):
            mass = F(comb(m-k-1, j), (k+1)*2**(m-k-1))
            new += mass*F(1, 2)/(1+i+j)
            old += mass*F(i+1, k+2)/(1+i+j)
    return new, old


def equilibrium(m, c):
    gains = [premium(m, k) for k in range(m)]
    return [r for r in range(m+1) if (not r or gains[r-1] <= c)
            and (r == m or gains[r] >= c)]


def study():
    for m in range(2, 17):
        last = -1
        for k in range(m):
            gain = premium(m, k)
            new, old = prizes(m, k)
            assert new-old == gain > last
            last = gain
            shared = F(1, k+2)/2**(m-k-1)
            separate = F(1, k+1)/2**(m-k)
            benefit = shared-separate
            if k == m-1:
                harmonic = sum(F(1, i) for i in range(1, m+1))
                assert gain == harmonic/(2*m)-F(1, m+1)
                assert (gain < benefit) == (m <= 5)
            yield [m, k, new, old, gain, benefit, f"{float(gain):.10f}"]
    assert equilibrium(4, F(7, 100)) == [4]
    assert equilibrium(4, F(1, 20)) == [3]
    assert equilibrium(4, F(29, 480)) == [3, 4]
    assert equilibrium(4, F(11, 384)) == [2]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["teams,other_incumbents,private_prize,incumbent_prize,entry_premium,first_round_group_gain,premium_decimal"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("route_incentives_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
