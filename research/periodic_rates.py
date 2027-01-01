"""Chapter 58. Growth under balanced periodic selection."""
import argparse
from itertools import product
from math import exp, log
from pathlib import Path
import numpy as np


def growth(word, w, v):
    # Track both initial backgrounds through a full period.
    a, b, c, d = 1., 0., 0., 1.
    for sign in word:
        if sign == "+":
            a, b = w*a, w*b
        else:
            c, d = w*c, w*d
        a, b, c, d = ((1-v)*a+v*c, (1-v)*b+v*d,
                      v*a+(1-v)*c, v*b+(1-v)*d)
    return log((a+d+np.hypot(a-d, 2*np.sqrt(b*c)))/2)/len(word)


def slopes(word, w):
    assert word.count("+") == word.count("-")
    total = p = q = corr = 0
    for j, sign in enumerate(word):
        total += 1 if sign == "+" else -1
        p += w**total
        q += w**(-total)
        corr += 1 if word[j-1] == sign else -1
    n = len(word)
    return np.sqrt(p*q)/n-1, -2*((w-1)/(w+1))**2*corr/n


def check():
    for n in (2, 4, 6, 8, 10):
        for signs in product("+-", repeat=n):
            if signs.count("+") != n//2:
                continue
            word = "".join(signs)
            left, right = slopes(word, 2.)
            delta = 1e-6
            assert left > 0
            for v, step, target in ((0., delta, left), (.5, -delta, right)):
                f = growth(word, 2., v)
                def diff(h):
                    return (growth(word, 2., v+h)-f)/h
                assert abs(2*diff(step/2)-diff(step)-target) < 1e-7


def study():
    check()
    yield "schedule,w,left_slope,right_slope,best_grid_rate,best_grid_growth,half_growth"
    for word in ["+"*j+"-"*j for j in (1, 2, 3, 4, 8, 16, 32)]+["++--++--++--", "++++-+-+----"]:
        for w in (1.2, 2., 4.):
            left, right = slopes(word, w)
            scores = [growth(word, w, j/2000) for j in range(1001)]
            best = int(np.argmax(scores))
            assert abs(scores[0]-log(w)/2) < 1e-13
            assert abs(scores[-1]-log((1+w)/2)) < 1e-13
            if right < 0:
                assert 0 < best < 1000
            if word in ("+-", "++--"):
                assert min(np.diff(scores)) > 0
            yield f"{word},{w},{left:.8g},{right:.8g},{best/2000},{exp(scores[best]):.10f},{(w+1)/2:.10f}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    data = "\n".join(study())+"\n"
    if parser.parse_args().write:
        Path(__file__).with_name("periodic_rates_results.csv").write_text(data, encoding="utf8")
    print(data, end="")
