"""Chapter 49. Mandatory tasks under partial renewal of the research route."""
import argparse
from math import log, pi
from pathlib import Path
import numpy as np

from institution_growth import distributions
from project_turnover import coupled


def speed(s, h, rho, theta, uninterrupted_mean):
    a = 1-h*theta
    rate = rho*h/(rho+(1-rho)*a)
    if rate == 0:
        base = uninterrupted_mean
    else:
        weights = (1-rate)**np.arange(len(s)-1)
        trials = np.sum(s[:-1]*weights)
        hits = np.sum((s[:-1]-s[1:])*weights)
        assert (1-rate)**(len(s)-1)/rate < 1e-12
        base = trials/hits
    return a/(base+(1-h)*theta)


def finite_check():
    # Independent first-step equations for setup and research in a finite mixture.
    p = np.array([.007, .06, .45, .89])
    w = np.array([.3, .1, .4, .2])
    eye = np.eye(len(p))
    fresh = np.tile(w, (len(p), 1))
    for h in (.01, .1, .5, 1.):
        for rho in (0., .05, .35, 1.):
            for theta in (0., .05, .4):
                switch = h*((1-rho)*eye+rho*fresh)
                # A start consumes a setup round with probability theta.
                k = np.block([[theta*switch, (1-h*theta)*eye],
                              [(1-p[:, None])*switch, (1-p[:, None])*(1-h)*eye]])
                times = np.linalg.solve(np.eye(8)-k, np.r_[theta*np.ones(4), np.ones(4)])
                a = 1-h*theta
                rate = rho*h/(rho+(1-rho)*a)
                g = w/(rate+(1-rate)*p)
                predicted = (g.sum()/np.dot(g, p)+(1-h)*theta)/a
                assert abs(predicted-w@times[:4]) < 1e-9


def study():
    finite_check()
    fixed, lottery = distributions(50001)
    for h in (.01, .05, .1, .2, .5, 1.):
        resident_c, resident_i = coupled(h)
        for rho in (0., .1, .25, .5, .75, 1.):
            c = speed(fixed, h, rho, .05, 4*log(2)-pi*pi/6)
            i = speed(lottery, h, rho, 0., float("inf"))
            if rho == 1:
                assert abs(c-resident_c[1]) < 1e-12 and abs(i-resident_i[1]) < 1e-12
            yield [h, rho, f"{c:.10f}", f"{i:.10f}",
                   "C" if resident_c[1] > resident_i[1] else "I", "C" if c > i else "I"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["handoff_probability,fresh_route_probability,C_speed,I_speed,discard_winner,mandatory_winner"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("mandatory_tasks_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
