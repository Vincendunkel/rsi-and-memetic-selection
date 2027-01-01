# 49. Does a new team bring a new approach?

A funding system replaces 10% of unfinished groups each round. When it can discard their tasks, [Chapter 48](48-project-turnover.md) predicts an advantage for independent choices. Now require each task to be finished. If half the replacements keep the old approach, coordinated assignment completes **0.852 tasks per round** and independent choice completes **0.849**. If every replacement draws a fresh approach, independent choice moves ahead again.

The comparison holds the handoff rate fixed. What changes is the probability that a replacement actually changes the search.

[Calculation](mandatory_tasks.py) · [36 handoff policies](mandatory_tasks_results.csv)

## What survives a handoff?

Use the C and I assignment rules of [Chapter 42](42-route-lottery.md). Each new task starts with a draw of the assignment and all route difficulties. Conditional on that configuration, the probability of a group success per research round is $p$. For instance, if all four labs share a route of success probability $P$, then $p=1-(1-P)^4$. Each round uses independent trials given the configuration.

After every unfinished round, with probability $h$ the funder replaces the group. A new group retains the same institutional rule. With probability $\rho$ it redraws the assignment and all route difficulties independently. Otherwise it inherits the exact configuration, including $p$. The task remains mandatory. Solving it advances to a fresh independent task. We compare two homogeneous institutions, without switching the rule itself during a task.

Every group start, including a handoff, adds one setup round with probability $\theta$, independently. Use $\theta=0.05$ for C and zero for I. A setup round cannot complete the task and is also subject to replacement. All draws and failures are independent conditional on the stated variables. A fresh configuration can effectively change the entire difficulty of the task here. A common obstacle that persists across approaches, as in [Chapter 40](40-route-diversity.md), would violate that assumption.

## A formula for the time to completion

Let $z=1-h$ and $a=1-h\theta$. For $h>0$, consider the tenure of one group with fixed $p$. Its probability of finishing before a handoff and its mean time in the slot are

$$
q(p)=\frac{ap}{h+zp},\qquad L(p)=\frac{1-zq(p)}{h}.
$$

The first expression multiplies the chance of reaching research by a geometric sum over failed research rounds. The second counts occupied rounds as in Chapter 48.

A tenure ends the current configuration if it succeeds or if the next group redraws. That occurs with probability $w(p)=q(p)+\rho(1-q(p))$. Conditional on $p$, repeated tenures before the next success or redraw take mean time $L(p)/w(p)$ and end in success with probability $q(p)/w(p)$. These follow by conditioning on the first tenure. They do not require its duration and outcome to be independent.

Each redraw starts the same problem again. The mean time to finish one mandatory task is therefore

$$
E[T]=\frac{E[L(p)/w(p)]}{E[q(p)/w(p)]}.
$$

To simplify, define

$$
r=\frac{\rho h}{\rho+(1-\rho)a},\qquad
M(r)=E\left[\frac{1}{r+(1-r)p}\right],\qquad
Q(r)=E\left[\frac{p}{r+(1-r)p}\right].
$$

Substitution gives

$$
\boxed{E[T]=\frac{M(r)/Q(r)+z\theta}{a}.}
$$

Indeed the denominator inside both expectations after cancellation is $\rho h+(\rho z+(1-\rho)a)p$. Factoring out $\rho+(1-\rho)a$ gives the expressions above. Long-run speed is $1/E[T]$ with zero speed for infinite mean. The formula extends to $h=0$ directly by counting the single setup and uninterrupted research time.

## Three consequences

**Full renewal recovers the discard calculation.** At $\rho=1$, every handoff supplies an independent configuration with the same distribution as a fresh task. Completion counts then have the same law as in the discard system, even though task identifiers remain fixed. This is a strong modeling assumption and a useful boundary check.

**Pure personnel turnover cannot cure a persistent hard route.** At $\rho=0$, $M(0)=E[1/p]$ and $Q(0)=1$. Rule I has infinite mean time at every handoff rate. For C, raising $h$ increases mean time because the derivative is $\theta(E[1/p]-1)/(1-h\theta)^2$. Repeating the setup costs time while retaining the same difficulty.

**A genuine chance to redraw restores positive speed.** For $h\rho>0$ both means are finite since $M(r)\le1/r$ and $Q(r)>0$. At fixed $h>0$ more frequent redrawing helps whenever $p$ varies. In fact $Q(r)/M(r)$ is the mean of $p$ under weights proportional to $1/(r+(1-r)p)$. Increasing $r$ raises the relative weight of larger $p$ because the ratio of new to old weights increases with $p$. This raises the weighted mean. The claim concerns a model where a new approach has no extra charge beyond the setup already incurred at a handoff.

## Fixed turnover, different outcomes

| Fraction of handoffs with a fresh configuration | C tasks per round | I tasks per round | Faster on mandatory tasks |
|---:|---:|---:|---|
| 0% | 0.84850 | 0 | C |
| 10% | 0.84928 | 0.82837 | C |
| 25% | 0.85032 | 0.83984 | C |
| 50% | 0.85186 | 0.84949 | C |
| 75% | 0.85322 | 0.85563 | I |
| 100% | 0.85446 | 0.86025 | I |

All rows use $h=0.10$. The discard model favors I throughout because it does not track handoffs on the same task. This comparison establishes a difference between two objectives. It does not estimate which rule would invade a mixed population that inherits unfinished tasks from competitors.

A study could randomize whether incoming groups inherit the prior assignment or design a fresh one while holding the task, handoff date and total budget fixed. Record setup time separately and link attempts by task identity. A change in personnel alone does not establish that the underlying failure probabilities changed.

## Verification

For uninterrupted survival $S(t)=E[(1-p)^t]$, $M(r)=\sum_{t\ge0}S(t)(1-r)^t$ and $Q(r)=\sum_{t\ge0}(S(t)-S(t+1))(1-r)^t$. Run **python -B research/mandatory_tasks.py**. The program bounds the omitted occupancy tail in the grid, checks all full-redraw rows against Chapter 48 and independently solves the setup and research state equations for 48 finite mixtures of parameters over four possible success probabilities.

[Research notes](README.md) · [Previous](48-project-turnover.md) · [Next](50-institution-mix.md)
