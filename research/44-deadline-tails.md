# 44. Can a finite deadline on every task still leave zero discovery speed?

Yes. [Chapter 43](43-entry-delay.md) proved that one fixed finite deadline restores positive speed. If the deadline varies across tasks, the relevant quantity is the **mean logarithm of the planned delay**. Even a guarantee that every task has a finite deadline can leave this mean infinite.

Two institutions can match on every observable outcome through any specified finite horizon, on the eventual fraction of tasks that switch and on the mean switch time among those that do. Their long-run discovery speeds can still fall on opposite sides of zero.

[Exact matching checks](deadline_tails.py) · [Truncated examples](deadline_tails_results.csv)

## Planned delays and observed switches

Start each task with $m\ge2$ labs sharing the same uniform success probability. A single lab moves to an independent uniform route if the first $D$ rounds all fail. Draw the nonnegative integer deadline $D$ independently of the task's difficulty, independently across tasks, and assume it is finite almost surely. A switch costs a fixed finite setup time. The remaining labs stay on the incumbent. We assume observers can see actual attempts, successes and switches, but do not see a deadline before it is triggered.

Let $E_d$ be the expected research rounds for a fixed deadline $d$. From Chapter 43,

$$
E_d=\sum_{t=0}^{d-1}\frac{1}{mt+1}+
\sum_{j=0}^{\infty}\frac{1}{(md+1+(m-1)j)(j+1)}.
$$

The second sum lies between zero and $\sum_{j\ge0}1/(j+1)^2=\pi^2/6$. The first lies between $\log(1+md)/m$ and $1+\log(1+md)/m$ by integration. Averaging and adding the bounded setup cost gives

$$
\boxed{\text{Positive long-run speed}\quad\Longleftrightarrow\quad E[\log(1+D)]<\infty.}
$$

Equivalently, $\sum_{j\ge0}P(D\ge2^j)$ must converge. This follows by counting how many powers of two lie at or below a given deadline. Each individual task still finishes almost surely in either regime.

## A misleading average

Write $I$ for the event of actually opening the new route, and $\rho=P(I)$. The survival probability through $d$ failed rounds gives

$$
P(I\mid D=d)=\frac{1}{1+md},\qquad
E[D\mid I]=\frac{1-\rho}{m\rho}.
$$

For the second identity, use $d/(1+md)=(1-1/(1+md))/m$ before averaging. Thus the average observed switch time carries no additional information once the switch rate is known. Long deadlines almost never appear in the switch records because most tasks finish first.

If the **entire** distribution of actual switch times were known, it would identify the planned distribution under the model.

$$
P(D=d)=\rho(1+md)P(D=d\mid I).
$$

In particular, the speed criterion can be written as finiteness of $E[(1+mD)\log(1+D)\mid I]$. Rare late observations have large weights. Estimating this from a short sample can be unstable. These equations require eventual observation of switches and independence of planned delays from difficulty.

## A pair that agrees over any finite window

Choose an observation horizon $H$ and put $B=H+1$. Define $p(d)=1/(1+md)$. A fixed reference policy switches after $2B$ failures if still unresolved. For each integer $j\ge1$, form a lottery between the short delay $B$ and the long delay $L_j=B\,2^{j+1}$. Assign the long delay probability

$$
w_j=\frac{p(B)-p(2B)}{p(B)-p(L_j)}.
$$

The switch probability of this lottery is exactly $p(2B)$ at every $j$. Further, $1>w_j\ge mB/(1+2mB)\ge2/5$. Every deadline lies beyond the observation window, so the two policies can be coupled to produce identical actions and outcomes through round $H$ by using the same incumbent draws and trials.

Now sample an index $J$ with $P(J\ge j)=j^{-\alpha}$ for $j\ge1$, and use its lottery. Both laws below have the same eventual switch rate and mean observed delay as the reference. In both, deadlines are finite almost surely. Since $w_j$ stays bounded away from zero and $\log L_j$ grows linearly in $j$, the expected logarithm is finite precisely when $E[J]=\sum_{j\ge1}j^{-\alpha}$ is finite.

| Index tail | Mean planned delay | Mean log of one plus delay | Long-run speed |
|---|---|---|---|
| $\alpha=1$ | Infinite | Infinite | Zero |
| $\alpha=2$ | Infinite | Finite | Positive |

For $m=4$ and $H=100$, both laws produce a switch on exactly $1/809$ of tasks in probability. Among tasks that switch, the mean delay is 202 research rounds. Recording planned deadlines at assignment would distinguish the laws even before any switch. Recording more tasks over the same first 100 rounds without those plans cannot do so.

## What the numerical check establishes

The script caps $J$ at 1, 2, 4 and successive powers of two through 128. Every capped policy has finite mean time. For the four-lab example the mean of $\log(1+D)$ rises from 5.544 to 7.000 across the caps for $\alpha=1$ and from 5.544 to 5.733 for $\alpha=2$. The infinite-support claim follows from the series proof, not from extrapolating those numbers.

Run **python -B research/deadline_tails.py**. For each lottery component the program checks the switch probability, conditional mean, recovery of the planned distribution and the unresolved probability at every round in the observation window. The last CSV column gives the lower bound $E[\log(1+D)]/m$ on expected research time.

[Research notes](README.md) · [Previous](43-entry-delay.md) · [Next](45-challenge-timing.md)
