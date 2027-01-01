"""Chapter 57. Lifetime and calendar growth of a rare copying policy."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import numpy as np

from institution_growth import distributions
from institution_mutation import params, roots


def radius(v, c, i):
    return ((1-v)*(c+i)+np.hypot((1-v)*(c-i), 2*v*np.sqrt(c*i)))/2


def study():
    yield "handoff,resident,completion_C,entrant,lifetime_factor,round_factor,break_even_cost_ppm"
    sc, si = distributions(600)
    age = np.arange(1, len(sc))
    for h in (.1, .2, .3):
        k, t = params(F(str(h)))
        z = 1-h
        pc, pi = [(s[:-1]-s[1:])*z**(age-1) for s in (sc, si)]
        assert (z/.99)**599 < 1e-20
        for mu in (.0001, .0003, .0004, .01):
            for y in roots(k, t, mu):
                theta = .05-.03*y
                x = mu+(1-2*mu)*y
                c, i = (1-h*theta)*pc.sum(), pi.sum()
                assert abs(c/i-1-k*(y-t)) < 1e-12
                mean = x*c+(1-x)*i
                assert abs(radius(mu, c, i)-mean) < 1e-13
                for v in (mu/2, mu, 2*mu):
                    g = radius(v, c, i)/mean
                    matrix = np.array([[1-v, v], [v, 1-v]]) @ np.diag([c, i])
                    assert abs(max(np.linalg.eigvals(matrix))/mean-g) < 1e-14

                    def discounted(b):
                        weights = b**(-age)
                        return radius(v, (1-theta+theta*z/b)*(pc@weights), pi@weights)/mean

                    lo, hi = .99, 1.01
                    assert discounted(lo) > 1 > discounted(hi)
                    for _ in range(52):
                        mid = (lo+hi)/2
                        if discounted(mid) > 1:
                            lo = mid
                        else:
                            hi = mid
                    if mu == v:
                        assert abs(mid-1) < 1e-13
                        g = mid = 1.
                    else:
                        assert (mu-v)*(g-1) > 0 and (mu-v)*(mid-1) > 0
                    yield f"{h},{mu},{y:.10f},{v},{g:.12f},{mid:.12f},{1e6*(1-1/g):.6f}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    data = "\n".join(study())+"\n"
    if parser.parse_args().write:
        Path(__file__).with_name("rate_selection_results.csv").write_text(data, encoding="utf8")
    print(data, end="")
