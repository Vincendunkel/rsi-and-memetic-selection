"""Chapter 52. Finite slots, inherited tasks and loss of institutional diversity."""
import argparse
from math import sqrt
from pathlib import Path
import numpy as np

X = .586883204353
HANDOFF = .0614
RENEW = .5
SETUP = .05
RUNS = 4096


def draw_failure(rng, c):
    # One uniform failure draw per route. The incumbent draw is shared.
    r = rng.binomial(4, .5, c.size)
    r[c] = 2
    u = rng.random((5, c.size))
    y = u[0]**r
    for j in range(1, 5):
        y *= np.where(j <= 4-r, u[j], 1.)
    return y


def starts(rng, shape, stationary):
    count = int(np.prod(shape))
    if not stationary:
        c = rng.random(count) < X
        y = draw_failure(rng, c)
        setup = c & (rng.random(count) < SETUP)
    else:
        # Accept occupation-weighted starts from an equal fresh/inherited mixture.
        c, y, setup = np.empty(count, bool), np.empty(count), np.empty(count, bool)
        offset = 0
        while offset < count:
            size = min(200000, max(1000, 28*(count-offset)))
            rule = rng.random(size) < X
            prior = rng.random(size) < .5
            donor = np.where(prior, rng.random(size) < X, rule)
            failure = draw_failure(rng, donor)
            den = 1-(1-HANDOFF)*failure
            u = (1-failure)/den
            w = RENEW+(1-RENEW)*(1-HANDOFF*SETUP*X)*u
            factor = np.where(prior, 1/w-1, 1.)
            setup_mass = rule*SETUP
            weight = setup_mass+(1-HANDOFF*setup_mass)/den
            prob = HANDOFF*weight*factor
            assert np.all((0 <= prob) & (prob <= 1))
            idx = np.flatnonzero(rng.random(size) < prob)[:count-offset]
            dest = slice(offset, offset+len(idx))
            c[dest], y[dest] = rule[idx], failure[idx]
            setup[dest] = rng.random(len(idx)) < setup_mass[idx]/weight[idx]
            offset += len(idx)
    return tuple(v.reshape(shape) for v in (c, y, setup))


def advance(rng, c, y, setup):
    success = (~setup) & (rng.random(y.shape) >= y)
    winners = success.sum(axis=1)
    share = np.divide((c & success).sum(axis=1), winners,
                      out=c.mean(axis=1), where=winners > 0)
    vacancies = success | (rng.random(y.shape) < HANDOFF)
    fresh = success | (vacancies & (rng.random(y.shape) < RENEW))
    new = np.where(vacancies, rng.random(y.shape) < share[:, None], c)
    y[fresh] = draw_failure(rng, new[fresh])
    return new, y, vacancies & new & (rng.random(y.shape) < SETUP)


def interval(count, n):
    z = 1.95996398454
    p = count/n
    center = (p+z*z/(2*n))/(1+z*z/n)
    radius = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return center-radius, center+radius


def simulate(n, stationary):
    rng = np.random.default_rng(520000+10*n+int(stationary))
    c, y, setup = starts(rng, (RUNS, n), stationary)
    initial = c.mean()
    won = lost = 0
    cutoffs = {0, n//2, n, 2*n, 4*n, 8*n, 16*n, 32*n}
    for t in range(max(cutoffs)+1):
        if t and len(c):
            c, y, setup = advance(rng, c, y, setup)
        k = c.sum(axis=1)
        won += int((k == n).sum())
        lost += int((k == 0).sum())
        alive = (k > 0) & (k < n)
        c, y, setup = c[alive], y[alive], setup[alive]
        assert won+lost+len(c) == RUNS
        if t in cutoffs:
            lo, hi = interval(won, RUNS)
            yield [n, "stationary" if stationary else "fresh", t, RUNS, f"{initial:.7f}",
                   won, lost, len(c), f"{won/RUNS:.7f}", f"{lo:.7f}", f"{hi:.7f}"]


def checks():
    rng = np.random.default_rng(529999)
    c, y, setup = starts(rng, (2000, 100), True)
    hits = (1-y)*(~setup)
    assert abs((c*hits).sum()/hits.sum()-X) < .005
    for flag in (True, False):
        c[:] = flag
        after, _, _ = advance(rng, c, y.copy(), setup)
        assert np.all(after == flag)
    c2 = np.array([[True, False]]*100000)
    y2 = np.zeros_like(c2, dtype=float)
    nxt, _, _ = advance(rng, c2, y2, y2.astype(bool))
    assert abs(nxt.all(axis=1).mean()-.25) < .005
    assert abs((~nxt).all(axis=1).mean()-.25) < .005


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    checks()
    rows = ["slots,initialization,round,runs,initial_C_share,C_only,I_only,both,C_only_rate,wilson_low,wilson_high"]
    for n in (8, 24, 64):
        for stationary in (False, True):
            rows.extend(",".join(map(str, row)) for row in simulate(n, stationary))
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("finite_institutions_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
