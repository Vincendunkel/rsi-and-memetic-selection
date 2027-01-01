# 43. How long should a concentrated group wait before opening another route?

In [Chapter 42](42-route-lottery.md), an occasional task with all labs using one method drives long-run speed to zero. That conclusion depends on keeping the assignment until success. Here the institution can open one independent route after a run of failures.

**Any fixed finite deadline restores positive speed.** The best deadline depends on setup time. With four labs and one round of setup, waiting for two unsuccessful rounds minimizes expected total time. Only one task in nine then needs the new route.

[Threshold calculations](entry_delay.py) · [Results for five group sizes](entry_delay_results.csv)

## A single irreversible decision

Consider tasks that start with all $m\ge2$ labs on one incumbent route. As before, it draws a uniform success probability on $[0,1]$ at the start of the task. Each lab makes one independent attempt per research round conditional on that probability. The draw persists. Stop on the first round with any success.

After $d$ failed rounds, one lab switches permanently to a new independent uniform draw. The other $m-1$ continue using the incumbent. Opening the route pauses the entire group for $K\ge0$ units of time, measured in rounds. There is no setup charge on tasks already solved. An immediate split has $d=0$.

The institution observes only whether the task has finished. Along the unresolved path its only new information is the failure count. Every deterministic policy allowing at most one split therefore specifies a deadline, possibly infinite. Independent randomization gives a mixture of deadlines by presampling its random choices along this path. This chapter optimizes an institutional policy. It does not assume the first-round prize induces voluntary switching.

## Waiting time and activation probability

Put $a=md+1$ and $b=m-1$. A split is needed with probability $p_d=1/a$. Let $T_d$ count research rounds, excluding setup. For $t<d$, $P(T_d>t)=1/(mt+1)$. For $j\ge0$,

$$
P(T_d>d+j)=\frac{1}{(a+bj)(j+1)}.
$$

The incumbent must fail on $md+bj$ attempts and the independent route on $j$. This expression includes the original failures. Restarting the incumbent with a fresh draw would give a different answer.

The expected research time and expected total time are

$$
E_d=\sum_{t=0}^{d-1}\frac{1}{mt+1}
+\sum_{j=0}^\infty\frac{1}{(a+bj)(j+1)},
\qquad C_d=E_d+Kp_d.
$$

The second series converges for every finite deadline. For independent successive tasks, long-run speed is $1/C_d$ by the renewal argument in [Chapter 39](39-frontier-speed.md). With no split the mean wait is infinite. If only a fraction of tasks start concentrated, the same finite-deadline policy on those tasks suffices, provided the remaining tasks have finite mean duration.

## Optimal timing

Delaying by one more round saves setup on a fraction $p_d-p_{d+1}=m/(a(a+m))$ of starts. The break-even setup time is

$$
K_d=\frac{E_{d+1}-E_d}{p_d-p_{d+1}}
=\frac{1}{m}\sum_{j=1}^\infty
\frac{a(a+m)}{(a+bj)(a+1+bj)}
\frac{a+(b-1)j}{j(j+1)}.
$$

To obtain the summand, compare the tails at $t=d+j$. The later split gives $1/((a+1+bj)j)$ while the earlier gives $1/((a+bj)(j+1))$. The difference is positive.

The thresholds increase strictly with $d$. In each summand the first fraction factors as $a/(a+bj)$ times $(a+m)/(a+1+bj)$. The first increases with $a$ and the second is nondecreasing because $1+bj\ge m$. The remaining numerator increases too. The term at $j=1$ alone grows without bound. Therefore

$$
C_{d+1}-C_d=(p_d-p_{d+1})(K_d-K).
$$

Choose the first $d$ with $K_d\ge K$. If equality holds, the next deadline ties. No mixture can beat this minimum expected time. This result concerns a single split with a known setup cost and no other signals about the task.

## Four labs

| Failed rounds before entry | Fraction needing entry | Mean research rounds | Setup time at which one more round ties |
|---:|---:|---:|---:|
| 0 | 100% | 1.27741 | 0.12760 |
| 1 | 20% | 1.37949 | 0.79323 |
| 2 | 11.11% | 1.45000 | 1.56448 |
| 3 | 7.69% | 1.50349 | 2.38626 |
| 8 | 3.03% | 1.66659 | 6.81640 |

At $K=1$ the optimal deadline is two. Its total expected duration is $1.45+1/9$, about 1.561 rounds, versus 2.277 rounds for immediate entry. These costs are elapsed group time. A lab that can set up privately while others keep working faces a different optimization problem.

## What if the institution has an entry quota?

For a quota on the expected fraction of tasks receiving a split, the achievable pairs are mixtures of $(p_d,E_d)$. The slopes between adjacent pairs are $-K_d$. Since $p_d$ decreases and $K_d$ increases, joining adjacent points gives a convex decreasing curve. For a quota $\rho$ between $p_{d+1}$ and $p_d$, the least mean research time uses deadline $d$ with probability

$$
\frac{\rho-p_{d+1}}{p_d-p_{d+1}}
$$

and deadline $d+1$ otherwise. Convexity gives the lower bound for every mixture, and this lottery attains it. An independent coin that **never** allows some positive fraction of concentrated tasks to split gives infinite mean duration. Randomizing the timing while guaranteeing eventual access avoids that failure.

## Verification

Run **python -B research/entry_delay.py**. The script bounds the tail of the second series after 100,000 terms by the integral test. It checks a separate sum of the marginal delay, the ordering of the thresholds through deadline 32 and a shift identity for the waiting-time series. The CSV reports the estimated thresholds and their series truncation bounds before decimal display rounding. These bounds exclude floating-point roundoff.

[Research notes](README.md) · [Previous](42-route-lottery.md) · [Next](44-deadline-tails.md)
