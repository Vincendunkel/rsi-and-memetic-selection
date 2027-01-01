"""Exact finite-state probabilities and bounds for Chapter 12."""
from fractions import Fraction as F
from math import comb, sqrt
import numpy as np


def kernel(n, k, e, exact=False):
    """Sample k distinct teachers, then n pupils independently with replacement."""
    if not 1 <= k <= n or not 0 <= e <= .5:
        raise ValueError("Use 1 <= k <= n and 0 <= e <= 1/2.")
    cast = F if exact else float
    e = cast(e)
    pool = np.zeros((n+1, k+1), dtype=object if exact else float)
    child = np.zeros((k+1, n+1), dtype=pool.dtype)
    for i in range(n+1):
        for h in range(max(0, k+i-n), min(k, i)+1):
            pool[i, h] = cast(comb(i, h)*comb(n-i, k-h))/comb(n, k)
    for h in range(k+1):
        prob = e + (1-2*e)*h/k
        for j in range(n+1):
            child[h, j] = comb(n, j)*prob**j*(1-prob)**(n-j)
    return pool @ child


def trajectory(n, k, e, tmax, exact=False):
    matrix = kernel(n, k, e, exact)
    one = F(1) if exact else 1.
    lam = one-2*e
    plus = np.zeros(n+1, dtype=matrix.dtype)
    plus[n] = one
    corr = one
    score = np.array([one*(2*j-n)/n for j in range(n+1)])
    for t in range(1, tmax+1):
        plus = plus @ matrix
        minus = plus[::-1]
        tv = sum(abs(plus-minus))/2
        info = sum((x-y)**2/(2*(x+y)) for x, y in zip(plus, minus) if x+y)
        corr = lam**2*(one/k+(1-one/k)*corr)
        moment = one/n + (1-one/n)*corr
        tol = 0 if exact else 1.e-10
        for actual, target in [(sum(plus), one), (plus @ score, lam**t),
                               (plus @ (score**2), moment)]:
            assert abs(actual-target) <= tol
        if moment:
            assert lam**(2*t)/moment <= info+tol
        assert info <= tv+tol and tv**2 <= info+tol
        assert tv+tol >= lam**t and info <= n*lam**(2*t)+tol
        if k == 1 and t > 1:
            assert abs(tv-previous*lam) <= tol
        previous = tv
        yield t, (1+tv)/2, corr, moment


def main():
    checks = 0
    for n in range(2, 9):
        for k in range(1, n+1):
            for e in (F(0), F(1, 10), F(1, 4), F(1, 2)):
                for _ in trajectory(n, k, e, 6, True):
                    checks += 1
    print(f"{checks} exact finite-state checks passed.")
    print("teachers, round, optimal accuracy, pair correlation, RMS population mean")
    for k in (1, 4, 16, 64):
        for t, acc, corr, moment in trajectory(64, k, .1, 40):
            if t in (1, 5, 10, 20, 40):
                print(f"{k:2d} {t:2d} {acc:.6f} {corr:.6f} {sqrt(moment):.6f}")


def plot():
    from pathlib import Path
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family":"DejaVu Sans", "axes.spines.right":False,
                         "axes.spines.top":False, "axes.spines.left":False,
                         "axes.edgecolor":"#b8c3d0", "text.color":"#142f44"})
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6))
    fig.subplots_adjust(left=.08, right=.97, bottom=.19, top=.70, wspace=.24)
    fig.text(.055,.89,"A cohort can agree and still forget its founder",weight="bold",fontsize=20)
    fig.text(.055,.815,"64 projects per round, 10% switching probability. Only the number of eligible teachers changes.",fontsize=12)
    for k, color in [(1,"#bf4b27"),(4,"#ba8110"),(16,"#345ea1"),(64,"#037767")]:
        t, accuracy, corr, _ = np.array(list(trajectory(64,k,.1,24))).T
        for ax, data in zip(axes, ((1+corr)/2,accuracy)):
            ax.plot(t,100*data,lw=2.6,color=color,label=f"{k} teacher" + ("s" if k>1 else ""))
    for ax, title in zip(axes, ("Agreement between two current projects", "Best possible founder prediction")):
        ax.set_title(title,loc="left",pad=13,weight="bold",fontsize=12)
        ax.set(xlim=(1,24),ylim=(48,102),xlabel="Round",xticks=[1,5,10,15,20,24])
        ax.set_yticks([50,60,70,80,90,100],labels=[f"{x}%" for x in range(50,101,10)])
        ax.grid(axis="y",alpha=.28)
        ax.tick_params(length=0,pad=6,colors="#384d60")
        ax.axhline(50,ls="--",lw=1,color="#728494")
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",ncol=4,frameon=False,bbox_to_anchor=(.5,.01))
    fig.savefig(Path(__file__).with_name("finite_memory.png"),dpi=155)


if __name__ == "__main__":
    import sys
    main()
    if "--plot" in sys.argv:
        plot()
