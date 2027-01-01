# 56. Can three stationary mixtures disappear and then return?

Yes. [Chapter 55](55-institution-mutation.md) left a narrow interval near symmetry out of its single-collision result. In that interval, increasing the probability of copying the other rule can give **three, one, three and finally one** admissible stationary solutions.

The example below is deliberately tuned. All three changes fit inside an interval of width $6.48\cdot10^{-10}$ in the copying probability. This is a counterexample to an unrestricted monotonicity claim. It offers no evidence that an institution could measure or control a probability that precisely.

[Exact sign checks](near_symmetry.py) · [Four witness points](near_symmetry_results.csv)

## A criterion for the omitted interval

Keep full renewal at handoff. Let $y$ be C's completion share, $x=\mu+(1-2\mu)y$ its start share, and $1+k(y-t)$ its completion probability relative to I. The stationarity condition is

$$
F(y)=\mu(1-2y)+kx(1-y)(y-t)=0.
$$

For $0<\mu<1/2$ and $0<k<0.01$, solve instead for the location parameter $t$. With $v=1-2\mu$,

$$
t=T(y)=y-\frac{\mu}{k(1-\mu)}
\left(\frac{1}{1-y}-\frac{1}{x}\right).
$$

Here $T(0)=1/k>1$ and $T(y)$ tends to minus infinity at one. Also

$$
T'(y)=1-\frac{\mu}{k(1-\mu)}
\left(\frac{1}{(1-y)^2}+\frac{v}{x^2}\right).
$$

The expression in parentheses is strictly convex and has its unconstrained minimum at $x=v^{2/3}(1-y)$. For $\mu\ge k$ the derivative is strictly negative. For $\mu<k$ the minimum is inside the interval and $T'$ is negative at both ends. If the maximum derivative is positive, the two zeros of $T'$ give a local minimum and maximum of $T$. There are three distinct solutions precisely when $t$ lies strictly between their values, two at either extremal value and one otherwise. If the maximum derivative is nonpositive there is only one solution. This test works even arbitrarily close to symmetry. At $\mu=1/2$ the start share is fixed and the same formula gives a decreasing $T$.

One detail explains the unusual return. At $y=1/2$, $T=1/2$ for every positive error rate. At $\mu=k/8$ the derivative there is zero and the second derivative is negative. As $\mu$ increases past that point, the local maximum can shift to the left of one half and rise again before disappearing.

## Resolve the narrow scale

Put $u=k/8$ and examine

$$
\mu=u+s u^3,\qquad t=\frac12+r u^3,\qquad y=\frac12+u z.
$$

Direct substitution gives the exact rescaled stationary polynomial

$$
\frac{F(y)}{-2u^4}
=r+sz+4\big((1+u^2s)z+v z^2\big)(z-u^2r).
$$

As $u$ tends to zero with $r,s$ fixed, this approaches $4z^3+4z^2+sz+r$. At $r=1/25$ the limiting discriminants at $s=-1,0,1,2$ are respectively $5968/625,-6832/625,368/625,-32432/625$. Their alternating signs persist for sufficiently small positive $u$ by continuity. The resulting real roots stay bounded in the rescaled coordinate and therefore correspond to shares inside $(0,1)$. This calculation explains why changes occur on the scale $u^3$.

## A finite example from the four-lab distributions

Choose the exact handoff probability $h=0.15903242683368932$. Using the original setup schedule and [research duration laws](42-route-lottery.md) gives $u$ about 0.00059971 and $r$ about 0.04. The table uses the stated decimal copying probabilities as exact rationals.

| Copying probability | Rescaled discriminant | Distinct stationary shares |
|---:|---:|---:|
| 0.0005997094498625 | 9.54510 | 3 |
| 0.0005997096655491 | −10.92954 | 1 |
| 0.0005997098812357 | 0.59583 | 3 |
| 0.0005997100969223 | −51.76358 | 1 |

There are **exactly three** changes in the number of admissible roots for this example over $0<\mu\le1/2$, counting each collision once. To see this, multiply $F$ by the positive research completion probability $U_I$. The four polynomial coefficients are affine in $\mu$, so the cubic discriminant is a polynomial of degree at most four in $\mu$. The three alternating signs between successive rows require three distinct zeros. The discriminant is negative at 0.01 and positive at 0.5, requiring a fourth zero above 0.01. This exhausts the degree bound. At 0.5 the cubic coefficient vanishes, but the discriminant polynomial is still evaluated by continuity.

For $0<\mu\le0.01$ all real roots are admissible. Above one both terms in $F$ are negative. Below zero the first term is positive. If $x\le0$ the second is nonnegative. Otherwise $-\mu/v<y<0$, $0<x<\mu$, and $k<0.005$, $0.49<t<0.51$ bound the negative term in magnitude by less than $\mu$. For $\mu\ge0.01$ the derivative on $[0,1]$ is at most $-2\mu+3k<0$. Thus the fourth discriminant zero cannot change the number of physical shares.

## Numerical verification

The original discriminants can be as small as $5.2\cdot10^{-32}$ in magnitude at these witnesses. Rounding a fitted cubic and calling a root solver would be unreliable.

Run **python -B research/near_symmetry.py**. It computes $U_C,U_I$ from the first 800 survival terms using integer rounding at scale $10^{50}$ and bounds the omitted geometric tail and accumulated rounding error by $10^{-40}$ per transform. In $U_I F$ each coefficient error is below $5\cdot10^{-40}$. For coefficients bounded in magnitude by one, telescoping the four factors of each discriminant monomial bounds the error by $54\cdot4\cdot5\cdot10^{-40}<1.1\cdot10^{-37}$. The program checks magnitudes above $10^{-35}$ at all sign witnesses. It independently checks the exact transformation between the original and rescaled discriminants using rational arithmetic on the bounded approximations.

These are changes in the stationary equation. They do not imply that a population following a changing error rate will visit every branch.

[Research notes](README.md) · [Previous](55-institution-mutation.md) · [Next](57-rate-selection.md)
