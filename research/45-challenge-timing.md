# 45. When will a lab challenge the incumbent?

Four labs are stuck on one approach. With a setup pause of one round, the institution would minimize expected completion time by opening a second route after two failed rounds. A designated challenger paying a private cost of 0.40 under the contest below prefers to wait for four failures. A challenger paying 0.49 waits for 49. Each takes the same route once it enters.

The delay arises from two opposing incentives. Failure makes the incumbent easier to beat. Waiting also makes it less likely that the task is still open when the challenger acts.

[Payoff calculations](challenge_timing.py) · [Timing and incentive table](challenge_timing_results.csv)

## The institution and the lab

Use [Chapter 43's single switch](43-entry-delay.md). All $m\ge2$ labs initially share a uniform success probability $P$. After an unresolved round the institution can still use the incumbent. A designated lab has the sole option to open a fresh independent uniform route. The other labs stay on the incumbent. Research continues until any success. The decision maker observes failures, with no additional signal about difficulty.

To isolate the incentive to enter, give the lab a one-time comparison with one designated incumbent lab on the first round after entry. Pay one unit for a solo win, subtract one for a solo loss, and pay zero if both succeed or both fail. Evaluate both outcomes even when a third team solves the task. The entrant pays private cost $c$ only when it launches. There are no further payments, no discounting and no effect on its other funding. Staying out pays zero. This differs from [the simultaneous first-round prize](41-route-incentives.md).

Let $d$ count failed rounds before entry and $a=md+1$. The chance of reaching entry is $1/a$. Conditional on those failures the incumbent's posterior density is $a(1-p)^{a-1}$ on $[0,1]$, with mean $1/(a+1)$. A head-to-head score is the difference of the two success indicators. With $\delta=1/2-c$, expected net payoff at assignment is therefore

$$
F_d(\delta)=\frac{\delta-1/(a+1)}{a}.
$$

Only the unresolved path requires a decision. The best deterministic deadline maximizes this expression and zero. Randomization cannot raise the maximum. Reconsidering after failures gives the same ordering among remaining dates because their payoffs are divided by the same survival probability.

## Exact private timing

If $\delta\le0$, no finite deadline pays. For $\delta>0$, some finite deadline earns a positive payoff. Subtract adjacent values to obtain

$$
F_d-F_{d+1}=\frac{m}{a(a+m)}(\delta-g_d),\qquad
g_d=\frac{2a+m+1}{(a+1)(a+m+1)}.
$$

The threshold equals $1/(a+1)+a/((a+1)(a+m+1))$. It decreases strictly to zero since it can also be written as $1/(a+m+1)+(a+m)/((a+1)(a+m+1))$. In the latter expression both terms decrease for $a\ge1$. Choose the first $d$ with $g_d\le\delta$, breaking adjacent ties toward earlier entry.

| Private cost | Preferred failed rounds, four labs |
|---:|---:|
| 0 | 1 |
| 0.25 | 1, tied with 2 |
| 0.30 | 2 |
| 0.40 | 4 |
| 0.45 | 9 |
| 0.49 | 49 |
| 0.50 | Never |

Even a free challenge can be delayed. At assignment the two routes have the same mean, whereas after one group failure the incumbent's posterior mean is lower.

## Can privately chosen delays destroy long-run speed?

Suppose each task draws an independent private cost below one half, independent of difficulty. Every planned deadline is then finite. From $1/(a+1)<g_d<2/(a+1)$ and the first-crossing rule, the chosen deadline $D$ satisfies

$$
1/\delta \le mD+m+2,\qquad mD+2<2/\delta+m.
$$

In fact $D\sim 2/(m\delta)$ as $\delta\downarrow0$, since $a g_d\to2$. By [Chapter 44](44-deadline-tails.md), speed is positive precisely when $E[\log(1/\delta)]$ is finite for costs in $[0,1/2)$. If costs at or above one half occur with positive probability, those tasks never split and already imply zero speed.

For instance, take $\delta=2^{-J}$ with $P(J\ge j)=j^{-\alpha}$ for positive integers $j$. Entry is planned on every task. Speed is zero for $0<\alpha\le1$ and positive for $\alpha>1$. A distribution of private costs has generated the deadline tail without an externally imposed lottery.

## A payment conditional on the launch date

Suppose the institution wants a particular deadline $d_*$ and knows only $0\le c\le1/2$. It can commit to paying an additional amount $B$ only for a verified launch exactly after $d_*$ failed rounds, regardless of its outcome. Assume failures are verifiable and the challenger cannot influence the trial record by withholding effort. Let $V(\delta)$ be the maximum unbonused payoff, including staying out.

The smallest nonnegative payment that makes the target weakly optimal for every cost is

$$
B_*=(1+md_*)\max_{\delta\in\{0,1/2\}}\big(V(\delta)-F_{d_*}(\delta)\big).
$$

Indeed, the expected payment at the target is $B/(1+md_*)$. The payoff shortfall is a supremum of affine functions of $\delta$, hence convex. Its maximum on the interval occurs at an endpoint. Any strictly larger payment makes the target uniquely optimal. This is a minimum within this one-date payment family.

With four labs and a setup pause of one round, Chapter 43 gives $d_*=2$. At $c=1/2$ the shortfall is $1/90$. At $c=0$ it is $1/15-2/45=1/45$. Thus $B_*=1/5$ paid on launch, or $1/45$ in expectation per assigned task if everyone complies. The low-cost lab needs compensation for waiting **longer**. A payment aimed only at reluctant entrants would miss that constraint.

Setup time and money have different units here. The institution targets elapsed time and treats the bonus as a transfer. Pricing the budget, allowing other labs to enter or letting labs conceal failures would require a different mechanism.

Run **python -B research/challenge_timing.py**. The script checks the threshold formula and ties using rational arithmetic, compares the chosen dates with direct payoff maximization on a cost grid and verifies the two-endpoint incentive bound.

[Research notes](README.md) · [Previous](44-deadline-tails.md) · [Next](46-effort-contract.md)
