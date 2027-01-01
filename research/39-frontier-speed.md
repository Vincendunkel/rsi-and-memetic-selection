# 39. Can innovation continue forever at zero long-run speed?

Yes. In a model where each successful revision opens a new task, a team can eventually solve **every finite task** with probability one and still complete **zero tasks per round in the long-run limit**. Keeping a working version for retries prevents permanent loss. The persistence of the underlying difficulty determines how long those retries take.

[Calculation](frontier_speed.py) · [Waiting times and speeds](frontier_speed_results.csv)

## What changes when the vocabulary can grow?

[Chapter 36](36-network-transfer.md) has a fixed finite set of operations. Here we assume an unlimited sequence of levels. A success adds one new verified operation to a durable archive and unlocks the next level. The archive preserves all prior gains. There is no bypass, no parallel work on later levels and at most one advance per round. Each level starts independently.

This is a model of sequential discovery. The existence of further useful operations is an assumption. Counting levels measures accumulated verified operations, without asserting equal economic value or a growing capacity to invent.

At the start of a level draw a success probability $P$ uniformly from $[0,1]$. All $m\ge1$ teams share that probability. They make one independent attempt each per round conditional on $P$. If any succeeds, move to the next level. If all fail, retain the current level and with probability $q$ switch to a new approach with a fresh independent uniform probability. Otherwise keep the same $P$. The switch costs no extra round in this model.

## Retention changes survival

A single round fails with probability

$$
E[(1-P)^m]=\frac{1}{m+1}.
$$

Suppose first that a failed round permanently ends the lineage. The probability of completing at least $L$ levels is $(m/(m+1))^L$, tending to zero for every fixed team count. The expected number completed before arrest is $m$.

Now permit unlimited retries with a saved version, initially keeping the same approach forever ($q=0$). If $T$ counts rounds through the first success on a level,

$$
P(T>t)=\int_0^1 (1-p)^{mt}\,dp=\frac{1}{mt+1}.
$$

The tail tends to zero, so every individual level finishes almost surely. A countable union of zero-probability failures still has probability zero. Yet $E[T]=\sum_{t\ge0}P(T>t)$ diverges for every finite $m$.

Let $S_L$ be the sum of the first $L$ waiting times and $N(t)$ the number of completed levels by round $t$. For every positive integer $K$, the strong law applied to the independent truncated waits gives

$$
\liminf_{L\to\infty}\frac{S_L}{L}\ge E[\min(T,K)].
$$

Letting $K$ increase proves $S_L/L\to\infty$ almost surely. Since $S_{N(t)}\le t$, it follows that $N(t)/t\to0$ even though $N(t)\to\infty$. More teams reduce the probability of long delays while preserving the divergent mean.

## Changing approaches restores positive speed

For $0<q<1$, put $c=1-q$ and define

$$
A=\sum_{j\ge0}\frac{c^j}{mj+1}.
$$

This is the expected length of the first period using one approach. Reaching round $j+1$ within that period requires $j$ failures and no change. The probability that this period ends with a change before success is

$$
B=q\sum_{j\ge1}\frac{c^{j-1}}{mj+1}=\frac{q(A-1)}{c}.
$$

A change starts an independent copy of the waiting problem. Since $A\le1/q$ and $B\le1/(m+1)<1$, summing over periods gives $E[T]=A/(1-B)$. The strong law and inversion of the completion times now give

$$
\lim_{t\to\infty}\frac{N(t)}{t}
=\frac{1-qA}{(1-q)A}>0.
$$

At $q=1$ every round draws a fresh probability, giving speed $m/(m+1)$. The speed per trial is the speed per round divided by $m$, since all teams pay for a simultaneous attempt.

Increasing $q$ strictly shortens the mean wait. Presample the switches that would occur along a string of failures. A block of $a+b$ rounds using one approach contributes a failure factor $1/(1+m(a+b))$. Splitting it into two independent blocks gives the smaller factor $1/((1+ma)(1+mb))$. Couple the switches with common uniform random numbers so that increasing $q$ only splits blocks. The tail probabilities decrease weakly at every time and strictly at two rounds.

For fixed $m$ and rare changes, $A=(1/m)\log(1/q)+O(1)$. Indeed replacing $1/(mj+1)$ by $1/(mj)$ for $j\ge1$ makes a uniformly bounded error by comparison with $\sum j^{-2}$. The speed is asymptotic to $m/\log(1/q)$ as $q$ tends to zero. This approximation need not be accurate at moderate switch rates.

## Why short experiments can mislead

Four teams have an 80% first-round success probability under every policy below. The capped mean counts time spent through round 32, including all 32 rounds for unresolved levels.

| Change probability after failure | Still unresolved after 32 rounds | Capped mean rounds | Long-run levels per round |
|---:|---:|---:|---:|
| 0 | 0.7752% | 1.9213 | 0 |
| 0.01 | 0.5783% | 1.8669 | 0.4785 |
| 0.10 | 0.0365% | 1.5949 | 0.6258 |
| 0.50 | Below 0.000001% | 1.3355 | 0.7488 |
| 1 | Below 0.000001% | 1.2500 | 0.8000 |

With no changes the capped mean looks modest even though the uncapped mean is infinite. An experiment should track unresolved tasks and randomize whether teams continue the same approach or change it after failure. The uniform distribution places enough mass near zero to drive this result. Real research could have other difficulty distributions, costly changes, unsolvable tasks or correlated approaches.

Run **python -B research/frontier_speed.py**. The script checks the waiting-time tails through 32 rounds using two exact rational calculations. One conditions on the first change. The other propagates the unnormalized density of the failure probability after each round. For intermediate switch rates the speed calculation bounds the omitted series by a geometric tail of at most $10^{-14}$ before floating-point rounding.

[Research notes](README.md) · [Previous](38-trial-allocation.md) · [Next](40-route-diversity.md)
