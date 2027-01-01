# 40. How many independent research routes keep discovery moving?

Four teams can have identical individual success distributions under two institutions and still sustain different long-run discovery rates. If all their approaches depend on the same difficult prerequisite, every finite task can eventually be solved while average progress per round tends to zero. Giving each route its own independent prerequisite can restore positive speed without adding teams or trials.

The distinction is measurable in this model. Teams on different routes tend to fail together when the prerequisite is shared.

[Exact finite calculation](route_diversity.py) · [160 comparisons](route_diversity_results.csv)

## Hold team count and marginal success fixed

Keep the expanding archive and sequential levels of [Chapter 39](39-frontier-speed.md). Draw fresh conditions independently at each level. Within a level, keep the same approaches until success. Divide $m$ teams among $d$ routes of positive sizes $s_1,\ldots,s_d$ summing to $m$. Each team tries once per round and any success advances the archive.

Route $i$ has an independent uniform factor $U_i$ on $[0,1]$. A second factor $Q$ measures how accessible a prerequisite is. Its distribution satisfies $P(Q\le q)=q^a$ for $0\le q\le1$, with $a>0$. Smaller $a$ puts more probability on hard prerequisites. All prerequisite draws are independent of the route factors.

* **Shared prerequisite.** Each team on route $i$ has success probability $Q U_i$.
* **Private prerequisites.** Each route gets an independent $Q_i$ with the same distribution. Its teams have success probability $Q_i U_i$.

Trials are conditionally independent given the factors. Each team's marginal success probability is $a/(2(a+1))$ in both cases. Even its complete sequence of potential outcomes on a fixed level has the same marginal law. Only the dependence between routes changes.

## The threshold for positive speed

Let $T$ count rounds until success. Every level finishes almost surely since each route has positive probability of success almost surely. As in Chapter 39, long-run speed is $1/E[T]$ when the mean is finite and zero otherwise.

| Dependence | Positive long-run speed exactly when |
|---|---|
| One shared prerequisite | $a>1$ and $d>1$ |
| Independent prerequisites | $d\min(a,1)>1$ |

For example, when $a=1/2$, two independent routes still give zero speed. Three suffice. With a shared prerequisite, no finite number of routes gives positive speed at that shape. The thresholds are for a fixed number of teams and no changes of approach within a level.

### Proof from the waiting-time tail

For a route of size $s$ and prerequisite value $q$, integrating over its route factor gives

$$
H_{s,t}(q)=\int_0^1(1-qu)^{st}\,du
=\frac{1-(1-q)^{st+1}}{(st+1)q}.
$$

At $q=0$ use the continuous value one. For fixed $s$ and $t\ge1$ this is bounded above and below by positive constants times $\min(1,1/(tq))$. For the lower bound use $1-(1-q)^k\ge1-e^{-kq}$ and $1-e^{-x}\ge(1-e^{-1})\min(1,x)$.

With a shared prerequisite, multiply the route terms before taking the expectation. The tail is comparable, up to fixed positive factors, to

$$
\int_0^{1/t} a q^{a-1}\,dq+
t^{-d}\int_{1/t}^1 a q^{a-d-1}\,dq.
$$

The result has order $t^{-\min(a,d)}$ when $a\ne d$ and $t^{-d}\log t$ when $a=d$. With private prerequisites, average each factor separately before multiplying. Each expectation is given by the same comparison with $d=1$. The product has order $t^{-d\min(a,1)}$ with an extra factor $(\log t)^d$ when $a=1$. Summing these tails proves the table, including divergence at exponent one.

## What can the same four teams do?

At $a=1$ every team's first-trial success probability is 25%. The entries below are the probabilities of still having no success after 32 rounds. A plus sign separates routes.

| Allocation | Shared prerequisite | Private prerequisites |
|---|---:|---:|
| 4 | 4.2178% | 4.2178% |
| 3 + 1 | 2.2852% | 0.6587% |
| 2 + 2 | 2.1210% | 0.5361% |
| 2 + 1 + 1 | 1.8585% | 0.1124% |
| 1 + 1 + 1 + 1 | 1.7231% | 0.0236% |

Every entry in the shared column still corresponds to zero long-run speed. A useful reduction in short delays can coexist with an infinite mean wait.

For fixed $d$, balancing the number of teams across routes minimizes every failure tail in both models. To see this, let $Z$ be the probability that one team fails for $t$ rounds conditional on the factors. For a route of size $s$ its averaged failure factor is $E[Z^s]$, conditioning on $Q$ in the shared case. By Cauchy–Schwarz these moments are log-convex in $s$. Moving one team from a larger group to a smaller one when their sizes differ by at least two weakly decreases the product. In the shared case the inequality holds at each $Q$ and survives averaging.

Furthermore, splitting a route into two independent approaches weakly decreases the failure tail since $E[Z^{j+k}]\ge E[Z^j]E[Z^k]$ by positive covariance of increasing functions of $Z$. This reasoning assumes no cost to starting a route. It also explains why a common prerequisite raises failure risk for a fixed allocation. The conditional factors $H_{s,t}(Q)$ are all decreasing in the same random variable, so the expectation of their product is at least the product of their expectations.

## A measurement that distinguishes the models

On fresh levels, record both first-round outcomes for teams on distinct routes, even when one succeeds. Let $Y_i,Y_j$ be their success indicators. Conditional independence and $E[U_i]=1/2$ give

$$
\operatorname{Cov}(Y_i,Y_j)=
\begin{cases}
\operatorname{Var}(Q)/4 & \text{shared},\\
0 & \text{private}.
\end{cases}
$$

The same covariance holds for their failure indicators. At $a=1$ the shared value is $1/48$. A practical study would need independent levels, randomized route assignments and a common scoring rule. Other common shocks also create covariance, so a positive estimate alone cannot identify a specific prerequisite or establish the tail exponent.

Run **python -B research/route_diversity.py**. The script integrates the finite failure probabilities as rational numbers. It expands each factor as the average of powers of $1-Q$ and checks the first four rounds against a separate expansion in powers of $Q$. The long-run speed column reports the theorem's classification. No finite observation window establishes an infinite mean.

[Research notes](README.md) · [Previous](39-frontier-speed.md) · [Next](41-route-incentives.md)
