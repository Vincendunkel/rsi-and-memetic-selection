# 42. Is an average of two independent entrants enough?

Four labs each open a private route on half of their tasks. Under one arrangement they complete about **0.887 levels per round** in the long run. Under another the limiting rate is **zero**. Both are equilibria of the same prize game. The difference is whether the four decisions can leave a task with no independent entrant.

![Probability of remaining unresolved and share of unresolved tasks assigned entirely to the incumbent](route_lottery.png)

The right panel follows the independent-choice arrangement. Of all newly assigned tasks, 6.25% start with every lab on the incumbent. Among tasks still open after 100 rounds, their share is 94.9%.

[Calculation and figure](route_lottery.py) · [Exact waiting tails](route_lottery_results.csv)

## Two ways to implement the same individual entry rate

Use [Chapter 41's prize game](41-route-incentives.md) with four labs. Choices and route difficulties are drawn afresh at each new level, then held fixed until completion. Costs are paid once per entry. Let the private cost in prize units be

$$
c=\frac{223}{7680}=\frac18\sum_{k=0}^3\binom3k\Delta_k.
$$

**Independent choices.** Each lab flips a fair coin. The number of other incumbent users is binomial with three trials and probability one half. The displayed equation makes each lab indifferent between opening a route and staying. Independent fair coins therefore form a mixed Nash equilibrium.

**Coordinated assignments.** A public draw chooses exactly two of the four labs uniformly to open private routes. Each realized allocation is a strict pure Nash equilibrium because $\Delta_1=11/576<c<11/288=\Delta_2$. The draw is a correlated equilibrium. No lab gains by disobeying, even if it sees all assignments.

Both arrangements give each lab the same marginal assignment, expected entry cost and individual first-trial success probability. The expected number of entrants is two. The expected number of occupied routes differs slightly because when every lab enters, nobody uses the incumbent. The two arrangements also differ in their exposure to joint failure.

## A criterion for any fixed number of labs

Let $R$ count incumbent labs among $m\ge2$, with probabilities $p_r$ independent of the fresh route difficulties. Assume the same distribution is sampled independently at every new level. Conditional on $R=r$, Chapter 41 gives the probability of no success through round $t$. Averaging yields

$$
P(T>t)=\sum_{r=0}^m\frac{p_r}{(rt+1)(t+1)^{m-r}}
=\frac{p_m}{mt+1}+O(t^{-2}).
$$

Every term except full concentration is summable. Therefore the mean waiting time is finite **if and only if $p_m=0$**. By the [completion-time argument](39-frontier-speed.md), this is also the precise condition for a positive long-run speed. It depends on persistent route choices and the uniform distribution near zero. A rule allowing a mid-task change can alter the result.

For independent fair coins with four labs, $p_4=1/16$. The tail behaves like $1/(64t)$. For coordinated assignments $R=2$ always, and

$$
E[T]=\sum_{t\ge0}\frac{1}{(2t+1)(t+1)^2}
=4\log 2-\frac{\pi^2}{6}.
$$

To sum the series, write its summand as $4/(2t+1)-2/(t+1)-1/(t+1)^2$. The first two terms sum together to $4\log 2$. Taking the reciprocal of the mean gives 0.8868 levels per round.

## Which tasks occupy the calendar?

There are two distinct sampling questions. Among independently started tasks still open after $t$ rounds, Bayes' rule gives

$$
P(R=m\mid T>t)=\frac{p_m}{(mt+1)P(T>t)}\longrightarrow1
$$

whenever $p_m>0$. Both the numerator and denominator tend to zero. This is a statement about the composition of the survivors.

For a single long sequence of tasks, the fraction of **elapsed rounds** spent on fully concentrated tasks also tends to one almost surely. To prove it, write $D_j$ for the duration of task $j$ if it has an entrant, and zero otherwise. Its expectation is finite by the summable terms above. If $N(t)$ tasks have finished by time $t$, rounds spent on tasks with entrants are bounded by $\sum_{j=1}^{N(t)+1}D_j$, including the current task. The strong law bounds the average per task while $(N(t)+1)/t\to0$. The fraction of rounds spent on tasks with entrants therefore vanishes.

This does not mean a typical new task starts concentrated. Under independent fair coins the fraction of concentrated starts still tends to one in sixteen.

## What to measure

| Elapsed rounds | Still open, exactly two entrants | Still open, independent choices | All incumbent among open tasks under independent choices |
|---:|---:|---:|---:|
| 0 | 100% | 100% | 6.25% |
| 1 | 8.333% | 9.453% | 13.22% |
| 10 | 0.03935% | 0.24265% | 62.82% |
| 100 | 0.0000488% | 0.01643% | 94.88% |

A study of research portfolios should record the assignment vector for each task, including tasks with no alternative route, and follow unfinished tasks. A roster of individual exploration rates cannot recover the joint probability of concentration. The model compares two equilibrium arrangements. It does not predict which one a real institution will adopt.

Run **python -B research/route_lottery.py --plot**. The program checks the equilibrium cost, enumerates all sixteen assignments at each reported horizon, and checks the series for the coordinated mean against a partial sum with a tail bound. The reported speeds are asymptotic. Extremely rare long waits can make a finite study look much faster.

[Research notes](README.md) · [Previous](41-route-incentives.md) · [Next](43-entry-delay.md)
