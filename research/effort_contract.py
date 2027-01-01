"""Chapter 46. Price the incentive to maintain early trials before a challenge."""
import argparse
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path


def rewards(bits):
    # First two pre-entry rounds. A success is paid even if a peer also wins.
    return (F(bits[0], 2) if bits else F(0),
            F(bits[1], (4+bits[0])*(5+bits[0])) if len(bits) >= 2 else F(0))


def utility(bits, gap, contract):
    r1, r2, bonus = contract
    p1, p2 = rewards(bits)
    a = 1+3*len(bits)+sum(bits)
    return p1*r1+p2*r2+(gap+bonus*(len(bits) == 2)-F(1, a+1))/a


def solve():
    # Intersection of the lower bounds on the second-round payment.
    b = (F(2, 3)-F(1, 8))/(F(10, 3)+F(5, 12))
    r2 = F(1, 8)+F(5, 12)*b
    r1 = r2/10
    assert (r1, r2, b) == (F(1, 54), F(5, 27), F(13, 90))
    assert r1/2+r2/30+b/9 == F(17, 540)
    assert F(1, 20)*F(-10, 3)+F(1, 8) < 0 < F(1, 20)*F(5, 12)+F(1, 8)
    return r1, r2, b


def cross_check(contract):
    """Integrate directly over the unknown incumbent success probability."""
    def moment(n, k):
        return sum(F((-1)**i*comb(n, i), i+k+1) for i in range(n+1))

    u, v, bonus = contract
    for d in range(6):
        for bits in product((0, 1), repeat=d):
            trials = 0
            rewards = F(0)
            for j, effort in enumerate(bits):
                if j < 2 and effort:
                    rewards += (u, v)[j]*moment(trials, 1)
                trials += 3+effort
            for gap in (F(0), F(1, 2), F(1, 7)):
                score = rewards+(gap+bonus*(d == 2))*moment(trials, 0)-moment(trials, 1)
                assert score == utility(bits, gap, contract)


def study():
    target = (1, 1)
    opt = solve()
    cross_check(opt)
    for name, contract in (("launch_only", (0, 0, F(1, 5))), ("minimum", opt),
                           ("strict", (opt[0]+F(1, 1000), opt[1]+F(1, 1000), opt[2]))):
        r1, r2, b = contract
        for gap in (F(0), F(1, 2)):
            wanted = utility(target, gap, contract)
            for d in range(3):
                for bits in product((0, 1), repeat=d):
                    actual = utility(bits, gap, contract)
                    if name != "launch_only" or bits == target:
                        assert wanted >= actual
                        if name == "strict" and bits != target:
                            assert wanted > actual
                    if name == "launch_only" and gap and bits == (1, 0):
                        assert actual > wanted
                    if d == 2:
                        # Late entry and nonentry are dominated at both endpoints.
                        p1, p2 = rewards(bits)
                        if name != "launch_only":
                            assert wanted > p1*r1+p2*r2+gap/10
                    yield [name, F(1, 2)-gap, d, "".join(map(str, bits)) or "immediate",
                           actual, wanted, wanted-actual]
            if name == "minimum" and gap:
                assert all(utility(path, gap, contract) == wanted
                           for path in ((1,), (1, 0), (0, 1)))
    for d in range(3, 9):
        for bits in product((0, 1), repeat=d):
            for gap in (F(0), F(1, 2)):
                assert utility(bits, gap, opt) < utility(target, gap, opt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["contract,cost,entry_after,effort_history,payoff,target_payoff,target_advantage"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("effort_contract_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
