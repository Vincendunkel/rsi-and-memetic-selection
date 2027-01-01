"""Chapter 48. Invasion around a stationary resident with a fixed mass of slots."""
import argparse
from pathlib import Path
import numpy as np

from institution_growth import distributions


def check(survival, h):
    z = 1-h
    t = np.arange(len(survival)-1)
    w = z**t
    mean = np.sum(w*survival[:-1])
    q = np.sum(w*(survival[:-1]-survival[1:]))
    assert z**len(t)/h < 1e-13
    assert abs(mean-(1-z*q)/h) < 1e-12
    age_mass = w*survival[:-1]/mean
    hazard = 1-survival[1:]/survival[:-1]
    assert abs(age_mass.sum()-1) < 1e-12
    success = np.sum(age_mass*hazard)
    vacancies = success+h*(1-success)
    assert abs(vacancies-1/mean) < 1e-12 and abs(success/vacancies-q) < 1e-12
    return q, success


def coupled(h):
    c, i = distributions(6000)
    shifted = np.r_[1., c[:-1]]
    full = .95*c+.05*shifted
    return check(full, h), check(i, h)


def perturb(h, incumbent, challenger):
    """Compare one population update with the rare-birth linearization."""
    c, i = distributions(6000)
    if challenger == "C":
        s = .95*c+.05*np.r_[1., c[:-1]]
    else:
        s = i
    w = (1-h)**np.arange(6000)
    mass = np.sum(w*s[:-1])
    completions = np.sum(w*(s[:-1]-s[1:]))
    target = completions/incumbent[0]
    for eps in (1e-4, 1e-7):
        resident = (1-eps*mass)*incumbent[1]
        all_hits = resident+eps*completions
        openings = h+(1-h)*all_hits
        new = openings*eps*completions/all_hits
        assert abs(new/eps-target) < 10*eps


def study():
    for h in (.06234491, .06234492):
        c, i = coupled(h)
        assert (i[0] > c[0]) == (h > .062344915)
    for h in (.01, .02, .05, .06, .07, .1, .2, .3, .5, .75, .9, 1.):
        c, i = coupled(h)
        perturb(h, c, "I")
        perturb(h, i, "C")
        assert (i[0] > c[0]) == (i[1] > c[1])
        yield [h, *(f"{v:.10f}" for v in (c[0], i[0], c[1], i[1], i[0]/c[0], c[0]/i[0])),
               "independent" if i[0] > c[0] else "coordinated"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["stop_probability,C_finish,I_finish,C_output,I_output,I_into_C,C_into_I,invader_with_advantage"]
    rows.extend(",".join(map(str, row)) for row in study())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("project_turnover_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
