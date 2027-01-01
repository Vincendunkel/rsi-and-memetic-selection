# 54. Does institutional lock-in require a carefully centered example?

[Chapter 53](53-procedure-feedback.md) kept one mixed state fixed to isolate the effect of reuse. Here the setup cost is specified without reference to an equilibrium. Coordinated groups need an extra round with probability **5% when no procedures are available and 2% when the stock is full**.

For any handoff probability from 10% through 30%, any positive chance of trying a fresh approach at a handoff, and any positive memory update rate up to one, **both pure institutions are locally attracting**. The unique interior stationary state is unstable. The calculation establishes two locally stable regimes across an interval. It does not establish how frequently either regime occurs outside this model.

[Bound checks](feedback_region.py) · [Twenty parameter combinations](feedback_region_results.csv)

## A moving stationary share

Retain the [mandatory-task dynamics](49-mandatory-tasks.md) and the assignment process of [Chapter 50](50-institution-mix.md). A fraction $\gamma$ of the stock of reusable procedures is replaced each round by the coordinated share of current completions. Write $e$ for this stock and use

$$
\theta(e)=0.05-0.03 e.
$$

As before, the stock affects setup only. At stationarity $e$ equals the coordinated share $x$ of new starts. Let $h$ be the probability of replacing an unfinished group each round, $\rho$ the probability of a fresh approach on replacement and $u=p/(h+(1-h)p)$ the chance of completion before handoff without setup. For the two fresh approach distributions, let $U_C$ and $U_I$ denote the means of $u$.

Define $\delta=h\theta$, $F_x=xF_C+(1-x)F_I$ and

$$
w=\rho+(1-\rho)(1-\delta x)u,\qquad
J=E_{F_x}[u/w-u].
$$

The scaled completion difference at a given setup cost is

$$
g(x,\theta)=U_C-U_I-h\theta(U_C+J).
$$

For stationary comparisons put $b(x)=g(x,\theta(x))$. Rare C grows at an all-I state if $b(0)>0$. Rare I grows at an all-C state if $b(1)<0$. Interior stationary shares solve $b(x)=0$.

## Step 1. Check both boundaries over a continuous range

With every handoff drawing a fresh approach, $J=0$. Define the break-even setup probability

$$
T(h)=\frac{U_C-U_I}{hU_C}.
$$

This is exactly the threshold from [Chapter 47](47-institution-growth.md) evaluated at $1-h$, since $U_j=\phi_j(1-h)/(1-h)$. It decreases with $h$. At the endpoints the bounded series calculation gives $T(0.10)<0.043$ and $T(0.30)>0.025$.

At zero adoption, $J\ge0$ and the actual setup probability is 0.05. Therefore $b(0)<0$ throughout the interval. At full adoption, $U_C+J=E_{F_C}[u/w]\le 1/(1-\delta)$ since $u\le1$. Also $U_C\ge11/12$, its probability of finishing in the first research round. Thus

$$
\frac{b(1)}{h}\ge 0.025\frac{11}{12}-\frac{0.02}{1-0.30(0.02)}>0.
$$

These inequalities are independent of the probability of changing approach. Neither institution can invade the other from rarity.

## Step 2. Exclude additional interior equilibria

Hold $\theta$ fixed temporarily and write $v=u/w$. Then

$$
\partial_x J=E_{F_C}[v-u]-E_{F_I}[v-u]+
(1-\rho)\delta E_{F_x}[v^2].
$$

Since $0\le v-u$, $v\le 1/(1-\delta)$ and both $U_j$ are at least $1159/1280$ by their first-round success probabilities, the difference of the first two expectations has magnitude at most $1/(1-\delta)-1159/1280$. With $\delta\le0.015$ this gives

$$
|\partial_x J|\le\frac1{1-0.015}-\frac{1159}{1280}
+\frac{0.015}{(1-0.015)^2}<0.13.
$$

Meanwhile $\partial_\theta J=h x(1-\rho)E_{F_x}[v^2]\ge0$. Combining the direct change in composition and the change in setup probability,

$$
b'(x)=-h\theta\partial_xJ+
0.03h(U_C+J+\theta\partial_\theta J)
\ge h\left(0.03\frac{11}{12}-0.05(0.13)\right)>0.02h.
$$

There is exactly one interior root. The positive slope gives a real expanding mode by the [joint stock and cohort argument](53-procedure-feedback.md). The fixed-input contraction there is now bounded by $1-h\rho<1$. The two boundary states are locally stable by the same rare-cohort argument. These claims hold for each $0<\gamma\le1$. Recovery time need not be bounded uniformly as $\gamma$ or $\rho$ approaches zero.

## What changes with turnover?

The table holds the probability of a fresh approach at one half. An invasion factor below one means that the rare institution fails to replace itself on average in the resident environment.

| Handoff probability | C invading I | I invading C | Unstable C share of starts |
|---:|---:|---:|---:|
| 10% | 0.999195 | 0.997795 | 26.75% |
| 15% | 0.997819 | 0.997661 | 48.26% |
| 20% | 0.996209 | 0.997759 | 62.87% |
| 25% | 0.994439 | 0.998014 | 73.71% |
| 30% | 0.992554 | 0.998385 | 82.21% |

These are stationary shares, not intervention thresholds. A temporary increase to 63% coordination at 20% turnover might leave the stock and unfinished projects very different from their stationary values. The proof does not predict the destination of that intervention.

The continuous result uses bounds at the two handoff endpoints and analytic inequalities between them. The numerical grid illustrates the size of the changes. Run **python -B research/feedback_region.py** to check the inequalities and solve for the interior shares. At full renewal the code also checks the closed form $x=(0.05-T(h))/0.03$.

[Research notes](README.md) · [Previous](53-procedure-feedback.md) · [Next](55-institution-mutation.md)
