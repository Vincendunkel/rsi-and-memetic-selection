"""Chapter 42. Same entry rates, different joint assignments and completion times."""
import argparse
from fractions import Fraction as F
from itertools import product
from math import comb, log, pi
from pathlib import Path

from route_incentives import equilibrium, premium


def tail(t, r):
    return F(1, (r*t+1)*(t+1)**(4-r))


def mixed(t):
    return sum(comb(4, r)*tail(t, r) for r in range(5))/16


def study():
    cost = F(223, 7680)
    assert sum(comb(3, k)*premium(4, k) for k in range(4))/8 == cost
    assert equilibrium(4, cost) == [2]
    assert sum(comb(4, r)*r for r in range(5)) == 32
    assert mixed(1) == F(121, 1280)
    partial = sum(float(tail(t, 2)) for t in range(10000))
    assert partial < 4*log(2)-pi*pi/6 < partial+1/9999**2
    for t in (0, 1, 2, 4, 8, 10, 16, 32, 64, 100, 128, 256, 512, 1000, 10000):
        fixed = tail(t, 2)
        random = mixed(t)
        assert random == sum(tail(t, sum(g)) for g in product((0, 1), repeat=4))/16
        assert random >= fixed
        assert abs(random-F(1, 64*t)) <= F(1, t*t) if t else random == 1
        yield [t, str(fixed), str(random), f"{float(fixed):.10g}",
               f"{float(random):.10g}", f"{float(tail(t, 4)/(16*random)):.10f}"]


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter, ScalarFormatter
    import numpy as np
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.6, 5.1))
    fig.subplots_adjust(left=.085, right=.965, bottom=.16, top=.71, wspace=.29)
    navy, green, orange = "#183249", "#007459", "#b34c21"
    fig.text(.055, .89, "Same entry rate, different risks of delay", size=20, weight="bold", color=navy)
    fig.text(.055, .816, "Four labs, each with a 50% chance of opening a private route at the start of a task",
             size=11.5, color="#465e70")
    t = np.arange(1, 1001, dtype=float)
    fixed = np.array([float(tail(int(i), 2)) for i in t])
    random = np.array([float(mixed(int(i))) for i in t])
    a.loglog(t, random, color=orange, lw=2.6, label="Independent choices")
    a.loglog(t, fixed, color=green, lw=2.6, label="Exactly two entrants")
    a.legend(frameon=False, loc="lower left")
    a.set_title("Probability a task remains open", loc="left", color=navy, pad=12, weight="bold")
    b.set_title("All-incumbent share of open tasks", loc="left", color=navy, pad=12, weight="bold")
    b.semilogx(t, 1/(16*(4*t+1)*random), color=orange, lw=2.6)
    b.axhline(1/16, color=navy, ls="--", lw=1)
    b.text(8, .095, "6.25% at assignment", color=navy)
    b.scatter([100], [float(tail(100,4)/(16*mixed(100)))], s=46, color=orange)
    b.text(110, .79, "94.9% after\n100 rounds", color=orange, weight="bold")
    b.set_ylim(0, 1.035)
    b.yaxis.set_major_formatter(PercentFormatter(1))
    for ax in (a, b):
        ax.set(xlim=(1, 1000), xlabel="Rounds elapsed")
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.grid(axis="y", alpha=.22)
        ax.tick_params(which="both", length=0, pad=6)
    fig.savefig(Path(__file__).with_name("route_lottery.png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    rows = ["rounds,fixed_exact,mixed_exact,fixed_unresolved,mixed_unresolved,mixed_all_incumbent_given_open"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("route_lottery_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    if args.plot:
        plot()
    print(data, end="")
