# What survives when an AI research method spreads?

*A theoretical companion to [Who Selects for Recursive Self-Improvement?](../README.md)*

Suppose two labs adopt the same routine for recording failed experiments. One inherits a decade of records. The other gets an empty database and a copy of the code. Both pass a behavioral test for adoption. Only one can immediately avoid repeating last year's mistakes. Now ask a third question. Can either lab improve the routine in a way that makes its next revision more effective?

These are three distinct things a successor might inherit. A method, the results accumulated with it, and the capacity to make further improvements can travel through different channels. Selection on one can be mistaken for selection on another.

## A stable share can hide strong selection

In the [original model](01-dynamics.md), projects using a method receive $r$ times as many opportunities as other projects, and each successor retains it with probability $q$. When $rq>1$, any positive initial share converges to

$$
p_*=\frac{rq-1}{r-1}.
$$

Set $r=2$. At 60% retention, a population starting at 20% stays there. In every generation, funding expands the method's share of opportunities from one fifth to one third. Transmission losses bring it back to one fifth. A flat adoption curve can conceal two large opposing forces.

## A positive experimental result with no new invention

Consider the proposed experiment crossing transmission with performance-based funding. Half of the original projects use an immutable method that scores 10 on an independent editing test. The rest score zero. Without transmission, every successor has a 20% chance of discovering the method. With transmission, successors of users adopt it with probability 80%, while the other probability stays at 20%. Performance funding triples the opportunities of users.

| Mean editing score | Equal funding | Performance funding |
|---|---:|---:|
| No transmission | 2 | 2 |
| Transmission | 5 | 6.5 |

The interaction is positive by 1.5 points. The population really does become better at editing. Yet no editor has invented a better method. The [calculation](02-selection.md) shows exactly how a change in composition can generate this result.

A stronger experiment would fork each editor before it modifies itself. Let one branch keep the change and restore the other branch after the same compute expenditure. Give both branches identical copies of an unfamiliar editor. Measure how well those edited copies subsequently improve a fresh set of targets. A further rollback can test whether a particular revision accounts for the difference.

## Why competition may reward too little research

Let $x$ measure effort spent improving the research process. Suppose the logarithm of retained relative opportunities is

$$
F(x)=\lambda B(1-e^{-x})-(c+\mu)x.
$$

Here $\lambda$ describes how strongly funders respond to visible benefits, $B$ measures the benefit the developer can capture, $c$ is the opportunity cost, and $\mu$ describes extra transmission loss from complexity. Suppose independently verified gains along a retained lineage are $g(x)=G(1-e^{-x})-\delta$, where $0<\delta<G$ measures forgetting.

Among available strategies, the optimum is $x_*=\max(0,\log z)$ for $z=\lambda B/(c+\mu)>0$. Selection favors positive effort once $z>1$. Net improvement requires $z>1/(1-\delta/G)$. In the [interval between these thresholds](06-thresholds.md), a team can outperform a control that invests nothing while still getting worse from one generation to the next.

## The memory a method leaves behind

Suppose a project can rediscover the procedure after losing it, but has to start with an empty archive. Let $p$ be the stable share of users and let $0<\alpha<1$ be the fraction of users who inherited the archive from a parent. If continuous users gain $g$ units per round and new users start at zero, the average stock among users follows

$$
m_{t+1}=\alpha(m_t+g).
$$

Even with $g>0$, the mean approaches $\alpha g/(1-\alpha)$. A sample restricted to uninterrupted lineages would keep showing gains. Now let all projects write a fraction $\omega$ of their gains into a permanent shared archive. Under the [additive model](07-population.md), the whole population gains $\omega p g$ per round in the long run. Both populations can have identical adoption histories.

## How much improvement can one improvement produce?

Imagine injecting a single useful revision. Track its residual effect over subsequent rounds. At each round, measure the additional improvements it enables, then set those new improvements aside so their descendants are not counted twice.

Let $R$ propagate the residual contribution of old revisions when further innovation is disabled, with $\rho(R)<1$. Let $u$ describe the initial revision across project types, and let $\kappa a^\top$ translate retained ability into directly induced new improvements. For a nonnegative linear response, the total direct contribution of the original revision is

$$
\mathcal R=\kappa\sum_{k\ge0}a^\top R^ku
=\kappa a^\top(I-R)^{-1}u.
$$

The [feedback theorem](09-feedback.md) shows that $\mathcal R>1$ exactly when the linear update $R+\kappa ua^\top$ has spectral radius above one. A saturating response can cross the same threshold and still converge to a finite level. Faster calendar-time progress would require additional evidence about the duration and cost of each round.

The most informative intervention may therefore be an interruption. Take away the inherited records, the procedure, or the permission to revise it, one at a time. Which removal makes the next generation lose its advantage?

## What has been tested since this essay?

The [two-generation learning experiment](16-relay-experiment.md) tests whether a retry rule survives transfer through examples. The [paired editor experiment](26-counterfactual.md) asks a different question. Would the original editor have made the same next improvement? A revised program performed better on its own next step while doing slightly worse on other editors. The [one-step theorem](27-menu-drift.md) gives conditions for a decrease in average gains on independent targets.

These tests use small finite program families with fixed scoring rules. The proposed experiment with research agents remains open. See the [conclusions](CONCLUSIONS.md) for the evidence and limits of each claim.
