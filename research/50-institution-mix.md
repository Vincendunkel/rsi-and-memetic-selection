# 50. Can competing institutions each grow when rare?

Yes, when a successor can inherit the predecessor's unresolved problem **and its approach**. In one four-lab example, both assignment rules can invade a stationary population of the other. There is exactly one interior stationary mixture, with **58.69% of new starts** using coordinated assignment.

The effect is numerically small. Each invasion advantage is less than one part per million. This is an existence result in a deterministic model. It does not establish that a finite population would maintain both rules or converge to this mixture.

[Integer bounds and numerical checks](institution_mix.py) · [105 comparisons](institution_mix_results.csv)

## Institutions and approaches can travel separately

Combine the [fixed slots of Chapter 48](48-project-turnover.md) with [mandatory tasks from Chapter 49](49-mandatory-tasks.md). At the end of each round, every completion opens a new task in its slot. Each unfinished slot changes hands with probability $h$. Completions and handoffs both require new groups. Their institutional rules are drawn in proportion to that round's completions by rule, independently of the slots they receive. The group finishing a task receives credit even if a different rule originally selected the approach.

For a new task, rule $j$ draws a fresh success probability $p$ from its distribution $F_j$. A handoff starts a fresh approach with probability $\rho>0$. Otherwise it keeps the predecessor's $p$, even across a change in institutional rule. A rule governs new draws and its own setup process. It cannot change an inherited configuration immediately. Every C start incurs an extra setup round with probability 0.05, even if its approach is inherited. I has no setup round.

This is a fixed mass of slots with deterministic population flows. We study stationary environments, first holding the share $x$ of C among incoming groups fixed, then testing whether completion-based allocation reproduces $x$. Slot occupancy and the share of new starts need not coincide.

## The pool of inherited problems

For $0<h\le1$, let

$$
u(p)=\frac{p}{h+(1-h)p},\qquad \delta=0.05h,\qquad a=1-\delta x.
$$

From Chapter 49 the chance of completing before handoff is $(1-\delta)u(p)$ for C and $u(p)$ for I. Averaged across assigned rules when $p$ is inherited it is $a u(p)$.

Write $F_x=xF_C+(1-x)F_I$. Let $\nu$ be the distribution of configurations at all starts and $D$ the fraction drawing a fresh approach. A tenure starting from $p$ passes that same configuration on with probability $(1-\rho)(1-a u(p))$. At stationarity each tenure ends exactly once. The balance equation per start is therefore

$$
\nu(dp)=D F_x(dp)+(1-\rho)(1-a u(p))\nu(dp).
$$

Solving and normalizing gives

$$
w_x(p)=\rho+(1-\rho)a u(p),\qquad
\nu(dp)=D\frac{F_x(dp)}{w_x(p)},\qquad
D^{-1}=\int\frac{F_x(dp)}{w_x(p)}.
$$

The inherited measure $\nu-D F_x$ is common to both incoming rules. Hard approaches tend to pass through more groups before being replaced. A stationary distribution over ages exists because each unfinished tenure faces positive handoff probability. Scaling the start flow by the reciprocal of mean tenure fills the available slots.

## Invasion and the stationary share

Put $U_j=E_{F_j}[u]$ and

$$
J(x)=E_{F_x}\left[u\left(\frac1{w_x}-1\right)\right].
$$

A new group of type $j$ receives the measure $D F_j$ from fresh draws and the common inherited measure otherwise. Its completion probability divided by $D$ is

$$
f_C(x)=(1-\delta)(U_C+J(x)),\qquad f_I(x)=U_I+J(x).
$$

At $x=0$ the replacement factor of rare C is $f_C(0)/f_I(0)$. At $x=1$ the factor of rare I is $f_I(1)/f_C(1)$. As in Chapter 48 the resident's vacancies per completion multiply the entrant's lifetime completion probability. Changes in the assignment pool affect rare starts only at second order.

At an interior stationary share the C fraction of completions must equal its share of starts. Canceling the common factors gives the equation

$$
g(x)=(1-\delta)U_C-U_I-\delta J(x)=0.
$$

Conversely, at such a root the stationary flows reproduce the proposed mix. When $\rho=1$, $J$ vanishes and the difference is constant. With partial inheritance, C pays its setup cost even on approaches selected by other groups. The composition of the inherited pool now affects relative success.

## A certified example

Set $h=0.0614$ and $\rho=1/2$. Both choices are illustrative and were selected to examine the narrow region near the ranking reversal.

| C fraction of new starts | Scaled completion difference $g(x)$ in millionths |
|---:|---:|
| 0 | +0.63111 |
| 0.25 | +0.36417 |
| 0.50 | +0.09441 |
| 0.58 | +0.00749 |
| 0.59 | −0.00339 |
| 0.75 | −0.17817 |
| 1 | −0.45357 |

The rare C replacement factor is approximately 1.000000635 and the rare I factor approximately 1.000000456. The unique interior root is between 0.586882 and 0.586885. At the same handoff rate with full renewal, C has the advantage at every composition.

### How the signs are checked

Let $Q_j(r)=E_{F_j}[p/(r+(1-r)p)]$. For $d=\rho+(1-\rho)a$ and $r=\rho h/d$,

$$
J(x)=\frac{xQ_C(r)+(1-x)Q_I(r)}{d}-xU_C-(1-x)U_I,\qquad U_j=Q_j(h).
$$

The program uses [Chapter 42's exact research tails](42-route-lottery.md) to evaluate

$$
Q_j(r)=1-r\sum_{t\ge1}(1-r)^{t-1}S_j(t).
$$

It rounds the survival values and successive powers down on an integer scale of $10^{24}$. At term $t$ the product error is at most $(t+1)10^{-24}$ since every multiplication by $1-r$ contracts the previous error. After 1,400 terms the omitted deficit is at most $(1-r)^{1400}$. The program checks a combined bound below $10^{-14}$ for each $Q$. The error in $g$ is below $3\cdot10^{-14}$. All remaining comparisons use rational arithmetic.

### Why the interior root is unique here

Set $\ell=(1-\rho)\delta$ and $v=u/w_x$. Then $\partial_x v=\ell v^2$, $\partial_x^2v=2\ell^2 v^3$ and $0\le v\le1/(1-\delta)$. Differentiating the mixture expectation twice gives

$$
|g''(x)|\le\delta\left(\frac{2\ell}{(1-\delta)^2}+\frac{2\ell^2}{(1-\delta)^3}\right)<10^{-5}.
$$

On each of sixteen equal subintervals the computed secant slope is below $-10^{-6}$ even allowing for both endpoint errors. By the mean value theorem the derivative somewhere equals this slope and can vary by at most $10^{-5}/16$ across the subinterval. Thus $g$ decreases everywhere. Bisection with sign bounds locates its root.

Run **python -B research/institution_mix.py**. The program also checks four shares by numerical integration over $y=-\log(1-p)$. With $k$ incumbent users, $y$ is $k$ times a unit exponential plus $4-k$ independent unit exponentials. This follows by taking the logarithm of the product of the route failure probabilities. The integration check is separate from the integer bounds.

A stationary calculation holds the age distribution consistent with constant inflows. It does not describe how the age distribution adjusts after a shock. Establishing dynamic stability requires following those cohorts through time.

[Research notes](README.md) · [Previous](49-mandatory-tasks.md) · [Next](51-institution-stability.md)
