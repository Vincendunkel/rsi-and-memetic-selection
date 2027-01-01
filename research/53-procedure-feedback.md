# 53. Can a research procedure change the conditions that select it?

Suppose coordinated groups leave reusable instructions for starting the next project. When many groups contribute, coordination takes less time. That changes which institutions finish projects and get copied.

In the [weakly stable example](51-institution-stability.md), a fall of just **0.01 percentage points** in the probability of needing a setup round across the full range of adoption makes the former mixed equilibrium unstable. Both pure institutions are then locally stable. The small scale reflects how close the original example was to neutrality. It is not an estimate of how much documentation matters in a real lab.

[Calculations](procedure_feedback.py) · [Stationary comparisons](procedure_feedback_results.csv)

## An explicit feedback channel

Keep [Chapter 51's round-by-round update](51-institution-stability.md), with handoff probability $h=0.0614$ and fresh approach probability $\rho=1/2$. Let $x_t$ be the coordinated share of completions in round $t$, used to assign the next groups. Let $e_t$ be a stock of reusable procedures on a scale from zero to one. Use

$$
e_{t+1}=(1-\gamma)e_t+\gamma x_t,\qquad
\theta(e_t)=0.05-\beta(e_t-x_*),\qquad 0<\gamma\le1.
$$

Incoming coordinated groups C use the stock already available at the start of the round. The new records become available one round later. Independent groups I still have no setup delay. A larger $\beta$ means a stronger reduction in C setup probability from reuse. We restrict $0\le\beta\le0.0001$.

The model uses a moving average of completion shares. It assumes that older instructions gradually lose relevance and that C benefits from C records. The stock does not improve the underlying probability of solving a task. Centering at the original mixed share $x_*$ keeps that state fixed as we vary the feedback slope, separating changes in stability from changes in its location.

## Stationary selection

Use the notation of [Chapter 50](50-institution-mix.md), with $\delta=h\theta$, $u=p/(h+(1-h)p)$ and $F_x=xF_C+(1-x)F_I$. Write

$$
w=\frac{1+(1-\delta x)u}{2},\quad
J=E_{F_x}[u/w-u],\quad
g(x,\theta)=(1-\delta)U_C-U_I-\delta J.
$$

Here $U_j=E_{F_j}[u]$. The scaled completion difference under a stationary stock is $g_\beta(x)=g(x,\theta(x))$, since $e=x$ in equilibrium. Partial differentiation gives

$$
M(x,\theta)=-\partial_\theta g
=h\left(U_C+J+\frac{\delta x}{2}E_{F_x}[(u/w)^2]\right)>0.
$$

In the specified interval $0.06<M<0.13$. The lower bound uses $hU_C>0.06$. The upper bound uses $w\ge1/2$, $U_C+J\le2$ and $\delta<0.004$.

At the original mixed share,

$$
g_\beta'(x_*)=g_0'(x_*)+\beta M(x_*,0.05).
$$

The baseline restoring slope is about $-1.09\cdot10^{-6}$. The feedback term opposes it. A stronger conclusion holds for $\beta=0.0001$. The baseline satisfies $|g_0'|<2\cdot10^{-6}$ everywhere by the mesh and curvature check below. Meanwhile the change in $g$ has the sign of $x-x_*$ and magnitude at least $0.06\beta|x-x_*|$. Thus

$$
g_\beta(x)<0\ \text{for}\ x<x_*,\qquad
g_\beta(x)>0\ \text{for}\ x>x_*.
$$

There is still just one interior stationary share. Its selection gradient has reversed. This stationary comparison alone would not prove instability with delayed adjustment.

## Why the actual mixed state becomes unstable

Hold the incoming share fixed externally and evolve the project distribution and the stock. The linearized update with this fixed input is block triangular. The stock multiplier is $1-\gamma$ and the project block contracts zero-mass perturbations by a factor at most $1-h/2$ as in Chapter 51. Thus the fixed-input system is locally stable for every allowed memory rate.

Let $A$ be this joint fixed-input derivative, $v$ the one-step derivative with respect to an externally supplied share and $L$ the derivative of the observed completion share. With endogenous assignment the derivative becomes $A+vL$. For real $s$ from zero through one the function

$$
K(s)=sL(I-sA)^{-1}v
$$

is continuous, with $K(0)=0$. Its value at one is the derivative of the stationary output share under a permanent input change. Differentiating the ratio of C completions to all completions gives

$$
K(1)=1+\frac{x_*(1-x_*)}{f}\,g_\beta'(x_*),
$$

where $f>0$ is the common scaled completion probability at the mixed state. When the stationary slope is positive, $K(1)>1$. Some $s$ strictly between zero and one satisfies $K(s)=1$. The rank-one eigenvalue equation then gives a real multiplier $1/s>1$. This establishes linear instability for **every** $0<\gamma\le1$. The argument gives no uniform lower bound on the growth rate as memory becomes very slow.

## Why the two pure states resist entry

At an all-I resident state the rare C replacement factor is below one when $g_\beta(0)<0$. At an all-C state rare I is below replacement when $g_\beta(1)>0$. Both conditions hold at $\beta=0.0001$.

At either boundary, changes in the pool or the procedure stock multiply an already small entrant mass, so they do not enter its first-order dynamics. The rare cohort evolves by survival plus production of new rare starts. Survival alone has norm at most $1-h$. The nonnegative birth kernel has sum equal to the replacement factor from Chapter 50. Below one, its generating function has modulus below one throughout the closed unit disk and slightly beyond, since tenure tails are geometric. Thus the rare block decays exponentially. With no rare groups, the resident share is constant, the stock returns with multiplier $1-\gamma$, and the resident distribution contracts under the fixed rule. The full linearization is block triangular in that order. Both pure states are locally stable.

This gives two locally attracting regimes. It does not show that the current share alone determines which regime will be reached. Project ages, inherited difficulty and the initial stock also matter.

## The transition is narrow

| Slope in millionths | Rare C in all I | Rare I in all C | Additional stationary evidence |
|---:|---|---|---|
| 0 | Grows | Grows | Locally stable interior state |
| 17.7 | Declines | Grows | At least two interior stationary shares |
| 100 | Declines | Declines | One unstable interior share |

The first boundary changes sign between 17.56 and 17.57 millionths and the second between 17.89 and 17.90. At 17.7 millionths, the gap is negative at 0.25 and positive at 0.50, so a second root lies between these shares in addition to $x_*$ near 0.587. We do not classify that extra root dynamically.

Run **python -B research/procedure_feedback.py**. The script checks baseline slopes on sixteen intervals using the curvature bound from Chapter 50 and brackets the boundary sign changes. The center is entered within $10^{-12}$ of the exact share. Its contribution to gap error is below $0.13\beta\,10^{-12}$. Together with the [bounded transform errors](institution_mix.py), the sign checks allow $5\cdot10^{-14}$ per gap.

A direct empirical test would randomly give some new groups access to reusable startup records, measure the effect on setup time separately from task difficulty, and check whether earlier completions feed into future assignments. A correlation between adoption and speed alone cannot establish that records caused the feedback.

[Research notes](README.md) · [Previous](52-finite-institutions.md) · [Next](54-feedback-region.md)
