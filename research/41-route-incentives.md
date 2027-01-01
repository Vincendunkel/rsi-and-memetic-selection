# 41. When does competition eliminate the last independent route?

Four labs compete for a prize. Opening a separate research route costs 7% of the prize. When all four use the incumbent method, a lab that leaves gains only 6.04% in expected prize money. Everyone stays. Yet one departure would raise the group's first-round success probability from 80% to 87.5% and change its long-run discovery speed from zero to positive.

The conflict depends on the institution. With six or more labs, the private incentive for the first departure **exceeds** the immediate collective benefit under the same prize rule. Long delays give a separate reason to value independence.

[Exact payoffs](route_incentives.py) · [135 comparisons](route_incentives_results.csv)

## What the prize rewards

At each new level of [Chapter 39's expanding archive](39-frontier-speed.md), $m\ge2$ labs choose simultaneously. They can use a common incumbent method for free or open a private route at cost $c\ge0$ in prize units. Each private route is independent of all others. The incumbent and each new route draw independent uniform success probabilities on $[0,1]$ after the choices. Labs using the incumbent share its draw. Conditional on these probabilities all trials are independent.

The first round pays one unit split equally among successful labs, with no payout on total failure. The payoff is expected prize share less entry cost. Labs optimize that one contest. The institution continues the same research with the same probabilities and routes until one lab succeeds, but later rounds carry no prize. This separates short evaluation schedules from long research tasks. It assumes no later switching and no reward for finishing early beyond the first round.

For a fixed allocation with $r$ incumbent labs, the probability of remaining unsolved after $t$ rounds is

$$
P(T>t)=\frac{1}{(rt+1)(t+1)^{m-r}}.
$$

The formula follows by integrating the failure probability of each route. With all labs on one route the mean wait diverges. With at least two occupied routes the tail is summable. Repeating a fixed allocation across independent levels therefore gives zero speed exactly when $r=m$. All private labs count as distinct routes, including when $r=0$.

## The incentive to leave

Suppose $k$ of the other $m-1$ labs use the incumbent. Let $P$ be its success probability, $\mu=1/2$, and $\Delta_k$ the expected prize advantage of opening a private route before paying $c$. A winner sharing with $j$ other winners receives $1/(1+j)=\int_0^1(1-t)^j\,dt$. Averaging over the other labs gives

$$
\Delta_k=\int_0^1 (1-\mu t)^{m-1-k}
E[(\mu-P)(1-tP)^k]\,dt.
$$

The common factor matters. When the incumbent does well, a successful incumbent lab usually has to split the prize with more rivals. A private route can win when those rivals fail.

We have $\Delta_0=0$. Subtracting consecutive integrals gives, for $0\le k<m-1$,

$$
\Delta_{k+1}-\Delta_k=
\int_0^1 t(1-\mu t)^{m-2-k}
E[(P-\mu)^2(1-tP)^k]\,dt>0.
$$

The inequality also holds for any nonconstant distribution on $[0,1]$ with the same mean for independent and incumbent routes. More labs crowding onto the incumbent increase the incentive to leave.

## Equilibrium and selection

A pure allocation with $r$ incumbent users is a Nash equilibrium precisely when

$$
\Delta_{r-1}\le c\le\Delta_r,
$$

omitting the left inequality at zero and the right one at $m$. An incumbent sees $r-1$ other incumbent users. An entrant sees $r$. Away from ties the equilibrium **count** is unique, although different labs can fill the roles. Every unilateral strictly profitable switch moves the count toward that equilibrium. Thus asynchronous adjustment with a fair opportunity to switch reaches it in finitely many changes.

If $c>\Delta_{m-1}$, the incumbent strictly dominates private entry at every composition. If $0<c<\Delta_{m-1}$, every pure equilibrium has at least two independent routes. At equality, both the concentrated allocation and one departure can be equilibria. These statements concern fixed counts. Independent randomization across new levels requires a separate waiting-time calculation.

## The first departure

Write $H_m=\sum_{j=1}^m 1/j$. With all labs using the incumbent, the probability of at least one success is $m/(m+1)$, so each earns $1/(m+1)$ on average. If one leaves, the number of successful rivals is uniform on $0,\ldots,m-1$, by integrating their binomial probabilities over the uniform incumbent draw. The departing lab earns $H_m/(2m)$. Thus

$$
\Delta_{m-1}=\frac{H_m}{2m}-\frac{1}{m+1}.
$$

The group gains in first-round success probability by

$$
B_m=\frac{1}{m+1}-\frac{1}{2m}=\frac{m-1}{2m(m+1)}.
$$

Valuing one first-round group success at one prize unit puts these on a common scale. The sign of $\Delta_{m-1}-B_m$ is the sign of $H_m-3+4/(m+1)$. Its increment from $m$ to $m+1$ is $(m-2)/((m+1)(m+2))$. It is negative at five and positive at six. The first departure is underrewarded for two through five labs and overrewarded for six or more under this particular immediate objective.

| Labs | Private premium | Group gain | Cost range with profitable group gain but no private entry |
|---:|---:|---:|---|
| 2 | 4.167% | 8.333% | Between 4.167% and 8.333% |
| 4 | 6.042% | 7.500% | Between 6.042% and 7.500% |
| 6 | 6.131% | 5.952% | None |
| 10 | 5.554% | 4.091% | None |

For four labs the private premiums in order are $0,11/576,11/288,29/480$. Reducing the private cost from 0.07 to 0.05 moves the unique equilibrium count from four incumbent labs to three. This changes the waiting tail from $1/(4t+1)$ to $1/((3t+1)(t+1))$. A lab's marginal success probability remains one half in both cases. The difference comes from how often the labs fail together.

Run **python -B research/route_incentives.py**. The script evaluates the integral by expanding the polynomial and independently calculates both prize shares by summing over successful rival counts. It verifies the crowding inequality, the crossover and the four-lab equilibrium examples. The assumed payoff horizon, difficulty distribution and cost of independence are illustrative.

[Research notes](README.md) · [Previous](40-route-diversity.md) · [Next](42-route-lottery.md)
