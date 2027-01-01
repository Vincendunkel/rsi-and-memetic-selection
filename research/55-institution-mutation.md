# 55. How much variation removes a stationary regime?

Suppose a successor sometimes adopts the other institution's assignment rule. With a 20% handoff probability and a fresh approach at every handoff, the model has three stationary mixtures when the copying error is 0.03% and only one at 0.04%. The transition occurs near **308 changes per million starts**. Just above it, the surviving mixture still strongly favors independent assignment.

This threshold counts stationary solutions in a deterministic model. It does not give the probability that a finite population switches regimes by a deadline.

[Calculation](institution_mutation.py) · [Fifty parameter combinations](institution_mutation_results.csv)

## Separate the rule copied from the rule used

Use [Chapter 54's setup function](54-feedback-region.md) with full renewal of the underlying approach at handoff. The institutional rule still travels from a completing group to a successor. Each new group independently flips that rule with probability $0<\mu\le1/2$. The copying error is symmetric between coordinated assignment C and independent assignment I.

Let $y$ denote C's fraction of completions and $x$ its fraction of new starts. At stationarity the procedure stock equals $y$, since completed projects contribute the records. Thus

$$
x=\mu+(1-2\mu)y,\qquad \theta=0.05-0.03y.
$$

In particular, even if one rule earns no completions, at least a fraction $\mu$ of starts still use it. This mechanism introduces an alternative rule without requiring its previous users to survive.

For handoff probability $h$, let $U_C,U_I$ be the chances of finishing before handoff without a setup round. Define

$$
k=0.03hU_C/U_I,\qquad
t=\frac{0.05-(U_C-U_I)/(hU_C)}{0.03}.
$$

Then C's completion probability relative to I is $1+k(y-t)$. The value $t$ was the interior stationary share without copying errors. During the analysis below assume $0<k<0.01$ and either $0<t<1/2$ or $1/2+2k<t<1$. These sufficient conditions hold at all five handoff rates in the table. We leave the narrow interval near symmetry outside the classification.

## Where the stationary solutions go

C's fraction of completions must reproduce $y$ after assignment, so

$$
y=\frac{x[1+k(y-t)]}{1+kx(y-t)}.
$$

Equivalently, the following cubic must vanish.

$$
F(y)=\mu(1-2y)+kx(1-y)(y-t).
$$

Its endpoint signs are positive at zero and negative at one. The terms have the same sign strictly between $t$ and $1/2$, so no root lies there. There is one persistent root on the side of $1/2$ opposite $t$.

* If $t<1/2$, the cubic is strictly concave for $y>1/2$ because $F''=2k[(1-2\mu)(1+t-3y)-\mu]$. It starts positive at $1/2$ and ends negative.
* If $t>1/2+2k$ and $\mu<k$, the same derivative is strictly positive on $[0,1/2]$. The function starts positive and ends negative on that interval. For $\mu\ge k$, $F'<-2\mu+k(1+t)<0$ there. Either way there is exactly one root on this side.

On the other side, take $y\in(0,t)$ if $t<1/2$ and $y\in(t,1)$ otherwise. Solving for the reciprocal error probability gives

$$
\frac1\mu=L(y)=2+
\frac{1/(kt)-1}{y}+
\frac{1}{k(1-t)(1-y)}+
\frac{2t-1}{kt(1-t)(y-t)}.
$$

Each nonconstant term is a positive multiple of a reciprocal distance on the specified interval. Thus $L$ is strictly convex and diverges at both ends. Its unique minimum defines $\mu_*=1/\min L$. Below $\mu_*$ there are two roots on this side, at equality they coincide, and above it neither remains. Together with the persistent root this proves the count.

## Numerical thresholds

| Handoff probability | Original mixed share $t$ | C completion share at collision | Critical changes per million starts |
|---:|---:|---:|---:|
| 10% | 0.25711 | 0.14183 | 59.03 |
| 15% | 0.47010 | 0.33955 | 412.94 |
| 20% | 0.61475 | 0.76367 | 307.68 |
| 25% | 0.72219 | 0.84476 | 176.06 |
| 30% | 0.80637 | 0.89663 | 95.64 |

At 20% turnover and 300 changes per million, C completion shares of 8.48%, 73.34% and 79.63% are all stationary. At 400 changes per million the sole stationary share is 11.50%. At a 1% error rate it rises to 49.06%. Removing the high-C stationary solution does not immediately equalize the rules' representation.

At $\mu=1/2$, starts are split exactly in half. Completions can still be unequal because the institutions have different chances of finishing before handoff.

## What follows for dynamics?

At zero error both pure states are locally attracting in Chapter 54. The full update varies smoothly in $\mu$ near those states because completion mass stays positive. The nearby outer branches therefore remain locally attracting for sufficiently small positive errors, by continuity of the linearized contraction of a suitable iterate. When three roots are distinct the middle root crosses from negative to positive $F$. The derivative of the stationary completion map exceeds one there. The [fixed-input feedback argument](53-procedure-feedback.md) gives a growing mode, using $y$ as the supplied completion share and $\mu+(1-2\mu)y$ as the incoming share.

The root count alone does not establish convergence to the remaining solution after the collision. Nor does it show how long the population spends near a former regime.

Run **python -B research/institution_mutation.py**. The program obtains the completion probabilities from the bounded transform sums, minimizes the reciprocal curve by bisection on its derivative, checks the stationary equation for each numerical root, and verifies the count immediately above and below each reported collision.

[Research notes](README.md) · [Previous](54-feedback-region.md) · [Next](56-near-symmetry.md)
