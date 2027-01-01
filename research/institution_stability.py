"""Chapter 51. A bounded feedback calculation for the full cohort dynamics."""
import argparse
from decimal import Decimal as D, localcontext
from pathlib import Path

K = 500
N = 45000
X = D("0.586883204353")
EPS = D("1e-12")
H = D(".0614")
Z = 1-H
P = H/2
DELTA = H/20


def moments(t):
    a = t+1
    c = D(1)/((2*t+1)*a*a)
    i = (D(5)/a**4+6*c+D(4)/((3*t+1)*a)+D(1)/(4*t+1))/16
    return c, i


def static(x, tails):
    d = 1-DELTA*x/2
    def pair(rate):
        c = i = D(0)
        for left, right in reversed(tails[1:2001]):
            c = left+(1-rate)*c
            i = right+(1-rate)*i
        return 1-rate*c, 1-rate*i
    c, i = pair(H)
    l, r = pair(P/d)
    j = (x*l+(1-x)*r)/d-x*c-(1-x)*i
    return (1-DELTA)*c-i-DELTA*j, i+j


def generate():
    with localcontext() as ctx:
        ctx.prec = 570
        x = X
        assert (1-P)**2000 < D("1e-26")
        assert (1-P)**N < D("1e-600")
        tails = [moments(t) for t in range(N+1)]
        for side in (-1, 1):
            g, f = static(x+side*EPS, tails)
            assert -side*g > D("1e-20") and D(".95") < f < D("1.05")
        step = D(".0001")
        slope = (static(x+step, tails)[0]-static(x-step, tails)[0])/(2*step)
        assert D("-1.10e-6") < slope < D("-1.08e-6")
        g, f = static(x, tails)
        gain = 1+x*(1-x)*slope/f
        assert D(".9999994") < gain < D(".9999999")

        # H_j is the jth failure moment of the inherited measure per fresh start.
        d = 1-DELTA*x/2
        s = 1-P/d
        c, i = zip(*tails[:K+1])
        inherited = [D(0)]*(K+1)
        series = D(0)
        for t in range(N, -1, -1):
            left, right = tails[t]
            fresh = x*left+(1-x)*right
            if t <= K:
                inherited[t] = (1/d-1)*fresh+(s-Z)/d*series
            series = fresh+s*series
        C = [D(".95")*(u+v) for u, v in zip(c, inherited)]
        I = [-u-v for u, v in zip(i, inherited)]
        S = [v/19 for v in C]
        assert abs(C[0]+I[0]+S[0]) < D("1e-540")
        signed = D(0)
        weighted = D(0)
        center_error = D(0)
        R = D("1.000001")
        for j in range(K):
            raw = (1-x)*(C[0]-C[1])-x*(I[0]-I[1])
            signed += j*raw
            weighted += j*R**j*abs(raw)
            center_error += j*R**j*((10+8*j)*EPS+D("1e-40"))
            if j in (0, 1, 2, 3, 4, 9, 19, 49, 99, 199, 299, 399, 499):
                yield [j+1, f"{raw:.12E}", f"{raw/f:.12E}", f"{weighted:.12f}"]
            if j+1 == K:
                break
            failures = [v+w+t for v, w, t in zip(C[1:], I[1:], S[:-1])]
            # Total signed mass is zero. Fresh starts equal minus the retained mass.
            fresh = -(1-P)*failures[0]
            new_c = [x*(fresh*u+P*v) for u, v in zip(c, failures)]
            new_i = [(1-x)*(fresh*u+P*v) for u, v in zip(i, failures)]
            C = [Z*(u+v)+D(".95")*w for u, v, w in zip(C[1:], S, new_c)]
            I = [Z*u+v for u, v in zip(I[1:], new_i)]
            S = [u/20 for u in new_c]
        ratio = R*(1-P)
        tail = 4*ratio**K*(K/(1-ratio)+ratio/(1-ratio)**2)
        assert D(".99") < f < D("1.00") and signed > D(".150")
        assert weighted < D(".16") and center_error < D(".001") and tail < D(".013")
        assert (weighted+center_error+tail)/D(".9") < D(".2")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = ["lag,raw_response_at_center,normalized_response_at_center,partial_weighted_raw_sum"]
    rows.extend(",".join(map(str, row)) for row in generate())
    data = "\n".join(rows)+"\n"
    if args.write:
        Path(__file__).with_name("institution_stability_results.csv").write_text(
            data, encoding="utf8", newline="\n")
    print(data, end="")
