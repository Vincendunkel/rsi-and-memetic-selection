# 32. Can a population keep improving after every lineage runs out of edits?

Yes, if the statistic is the fraction of teams reporting a successful self-edit each round. In a six-action example with four enabled actions, 1% new founders per round and twentyfold rewards sustain a **3.81% success rate**. About 79% of those successes come from continuing teams. No lineage can succeed a third time.

The population is stationary. Its distribution of abilities before each round is constant, despite a positive flow of successful edits within rounds. This provides a way to separate recurring improvement events from cumulative progress.

[Calculation and independent iteration](renewal_selection.py) · [336 scenarios](renewal_selection_results.csv)

## A finite supply of improvements

Draw founders as in [Chapter 28](28-lineage-drift.md). They have $L$ successful greedy edits available before permanent arrest. Let $a_j=P(L\ge j)$, with maximum possible length $M=n-k$, so $a_M>0$. Successes are consecutive. Each descendant inherits its parent's revised state and interface exactly. There is no exchange of records or operations across teams.

Each round proceeds in three steps.

1. Each team attempts one edit. Let $p$ be the share that succeeds.
2. Fill a fraction $1-x$ of next round's positions with copies of the resulting teams, weighting successes by $r\ge1$ and failures by one.
3. Fill the remaining fraction $0<x<1$ with independent new founders. An incoming founder starts a new lineage.

This extends [Chapter 7](07-population.md) by giving founders heterogeneous finite opportunities and making selection depend on current success. It models deterministic proportions. A small population can have rounds with no winners.

## The stationary equation

Let $p_j$ be the fraction with at least $j$ successes still available at the start of a round. Then $p=p_1$ and

$$
p'_j=x a_j+q p_{j+1},\qquad
q=\frac{(1-x)r}{1+(r-1)p},\qquad p_{M+1}=0.
$$

Every inherited team with at least $j$ edits left had at least $j+1$ before its parent acted. Such parents all won funding. Substitution at stationarity gives

$$
\boxed{p=x\sum_{j=1}^M a_j q^{j-1}}.
$$

The right side is nonincreasing in $p$, positive at zero for finite $r$, and at most $1-(1-x)^M$ at one. The unique root rises strictly with $r$ if $M>1$ because $q$ increases with $r$ at fixed $p<1$. When $M=1$, $p=xa_1$ for every reward.

**Convergence.** Group teams by the exact number of edits remaining. A parent in class $i$ has weight $w_i$ equal to $r$ for $i>0$ and one otherwise. Let $b$ be the founder class distribution. Column $i$ of the unnormalized update matrix is

$$
w_i\big((1-x)\mathbf e_{\max(i-1,0)}+x b\big),
$$

where $\mathbf e_j$ is a unit vector. Normalizing by total weight gives precisely the allocation above. Every class can reach $M$ by renewal, $M$ can reach every class by inheritance, and zero has a self-loop. The matrix is primitive. Perron–Frobenius convergence of its normalized powers gives the same equilibrium from any initial distribution. With $x=0$ instead, every lineage has stopped by round $M$.

## Two regimes for rare entry

For fixed finite $r$, $q\le r$, so $p$ vanishes at least as fast as $x$ when entry becomes rare. Substitution gives

$$
\lim_{x\downarrow0}\frac{p}{x}=\sum_{j=1}^M a_j r^{j-1}.
$$

At equal funding this is the expected founder lifetime in successful rounds. Stronger selection gives extra weight to long runs.

Take the large-reward limit **first** and denote the limiting stationary share by $p_\infty$. Then $q=(1-x)/p_\infty$. Multiplication by $p_\infty^{M-1}$ gives

$$
p_\infty^M=x\sum_{j=1}^M a_j(1-x)^{j-1}p_\infty^{M-j}.
$$

The right side is at most $Mx$, so $p_\infty$ vanishes with $x$. Only the final summand survives after division by $x$. Thus

$$
p_\infty\sim (x a_M)^{1/M}.
$$

The exponent depends on the longest possible run, even if few founders attain it. This is a limit of finite-reward equilibria. It does not specify how an institution paying only winners handles a round with zero successes.

For two missing actions the limiting root is explicit.

$$
p_\infty=\frac{x a_1+\sqrt{x^2a_1^2+4x(1-x)a_2}}{2}.
$$

With six labels, $a_1=4/5$ and $a_2=59/225$. At $x=0.01$ the founder contribution to the success share is always $xa_1=0.008$. Inherited teams supply the remainder.

| Reward | Stationary success share | Fraction of successes from new founders |
|---:|---:|---:|
| 1 | 1.0596% | 75.50% |
| 4 | 1.7856% | 44.80% |
| 20 | 3.8113% | 20.99% |
| Limit | 5.5108% | 14.52% |

## Recovering the length distribution from funding changes

Under these assumptions an experiment can identify the founder survival curve without observing individual edits across generations. Hold entry and founder composition fixed. Measure stationary success at $M$ distinct finite reward levels. Each observed pair $(r,p)$ gives one point $(q,p/x)$ on a polynomial of degree at most $M-1$ whose coefficients are $a_1,\ldots,a_M$. The $q$ values are distinct because the same $q$ would imply the same $p$, and hence the same $r$. Polynomial interpolation therefore uniquely recovers the coefficients in exact data.

For $M=2$ this is a straight line. The intercept gives first-round success and the slope gives the probability of two successes. A third reward level tests the prediction. A nonzero curvature in exact stationary data would contradict the two-step model with fixed founder composition. In noisy data, use more reward levels, fit under $1\ge a_1\ge\cdots\ge a_M\ge0$, and account for the same measured $p$ entering both coordinates. Nearby reward levels can make inversion unstable. Changing incentives may also change which founders enter or how teams work, violating the fixed-trajectory assumption.

The [verification program](renewal_selection.py) reads [enumerated founder counts](lineage_drift_results.csv) for every capacity through eight labels. It solves the scalar equation by bisection and checks every finite-reward result by iterating the full class distribution. Run **python -B research/renewal_selection.py** from the repository root.

[Research notes](README.md) · [Previous](31-repeat-funding.md) · [Next](33-horizontal-transfer.md)
