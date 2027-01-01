# 46. What if a lab can quietly skip early trials?

A payment for launching a new route after two failures can reward a lab for making those failures more likely. In [Chapter 45's four-lab example](45-challenge-timing.md), a zero-cost challenger earns $1/15$ in expectation by following the plan. If it secretly skips both early trials, its payoff rises to $23/280$.

This chapter prices the incentive to keep testing. Within a specified family of three payments, the minimum expected supplement for weak compliance is **17/540 per assigned task**, up from $1/45$ when early effort was guaranteed. These are model prize units.

[Exact checks](effort_contract.py) · [Payoffs by action history](effort_contract_results.csv)

## What is observable?

Three incumbent labs always test. A fourth, the designated challenger, can either test the incumbent or quietly skip each pre-entry round. Trying has zero direct cost. Skipping supplies no private signal. A successful trial is automatically recorded, so it cannot be concealed. A failed attempt and a skipped attempt look identical to the institution. Conditional on a shared uniform incumbent probability, actual trials are independent.

At launch, the challenger pays $c\in[0,1/2]$ and makes one verified comparison against a designated incumbent, with the same score as Chapter 45. Participation in this comparison is observable. Write $\delta=1/2-c$. The target is to try in both initial rounds if still unresolved and launch after two unsuccessful rounds. We optimize the expected **additional** payments under the target, excluding the original comparison score and setup time.

Consider three nonnegative payments.

* $u$ for a verified success by the challenger on its own incumbent trial in round one.
* $v$ for the equivalent success in round two.
* $B$ for launching exactly after two unresolved rounds.

An early success qualifies even if another team succeeds in the same round. The task ends on any success. Pre-entry success payments stop after round two.

## Payoffs on the unresolved path

For launch after $d$ rounds, let $e_j$ equal one for a trial and zero for a skip. Put $a=1+3d+\sum_{j=1}^d e_j$. Entry occurs with probability $1/a$. The challenger knows how many trials it actually performed, so its own posterior mean for an incumbent trial at launch is $1/(a+1)$. The expected launch component is

$$
\frac{\delta+B[d=2]-1/(a+1)}{a}.
$$

Add $u/2$ for an active first round. Add $v/((4+e_1)(5+e_1))$ for an active second round, since that success requires all $3+e_1$ earlier trials to fail. This term is $v/20$ if the first trial was skipped and $v/30$ otherwise. Skipping can make a later reward easier to collect.

These formulas evaluate every deterministic plan because before entry the only continuing path has no recorded success. Randomized plans are mixtures over such paths. For perpetual nonentry only the early payments remain.

With $u=v=0$, $B=1/5$ and $c=0$, full effort gives $a=9$ and two skips give $a=7$. This yields the opening comparison. Increasing the launch bonus alone makes skipping even more attractive because the bonus is collected more frequently.

## Lower bound on expected payments

Under full effort and timely launch the expected supplement is

$$
Z=\frac u2+\frac v{30}+\frac B9.
$$

At $c=0$ the target payoff is $Z+2/45$. Consider three deviations available to this type.

| Deviation | Payoff |
|---|---:|
| Try once, then launch after round one | $u/2+1/15$ |
| Try, skip, launch after round two | $u/2+(1/2+B-1/9)/8$ |
| Skip, try, launch after round two | $v/20+(1/2+B-1/9)/8$ |

Comparing the target with the first two gives

$$
v\ge \max\left(\frac23-\frac{10B}{3},\ \frac18+\frac{5B}{12}\right).
$$

The third gives $Z\ge v/20+1/240+B/8$. Substitute the lower bound on $v$. The resulting cost bound decreases with $B$ up to the intersection of the two lines and increases thereafter. At the intersection,

$$
B=\frac{13}{90},\qquad v=\frac5{27},\qquad Z\ge\frac{17}{540}.
$$

Setting $u=1/54$ attains this bound if the remaining incentives hold.

## Checking every private cost and every launch date

Each fixed plan's payoff difference from the target is affine in $\delta$. It suffices to check both endpoints. The following entries are target payoff minus deviation payoff under the proposed payments. A zero is a tie. Digits record trials (1) and skips (0) before launch.

| Launch history | Cost 0 | Cost 1/2 |
|---|---:|---:|
| Immediate | $41/540$ | $281/540$ |
| 0 | $1/1080$ | $19/270$ |
| 1 | 0 | $2/45$ |
| 00 | $13/7560$ | $19/1080$ |
| 01 or 10 | 0 | $1/144$ |

For $d\ge3$ we have $a\ge10$. Thus every late plan earns at most its early payments plus $\delta/10$. The target collects the largest possible early payment, $u/2+v/30$, and adds $(\delta+13/90-1/10)/9>\delta/10$. This also dominates perpetual nonentry. The lower bound is attained.

The minimum gives weak incentives. For strict compliance add the same small positive amount to both $u$ and $v$. The target's increase is proportional to $1/2+1/30$, strictly larger than for any earlier launch or any skip within the first two rounds. Late plans with the same first two trials already lose strictly. The infimum cost is unchanged.

## What this model leaves out

A payment rule can change the frequency of the failures used to trigger it. In this example, early success payments protect the quality of the failure record. The precise amounts depend on automatic success reporting, a single challenger and compulsory effort by the three comparison labs. They do not cover collusion, strategic reporting or costly testing.

Run **python -B research/effort_contract.py**. The program uses rational arithmetic for every plan through two rounds, verifies the binding constraints, tests a strict variant and enumerates deviations through eight rounds as a check on the general late-entry bound.

[Research notes](README.md) · [Previous](45-challenge-timing.md) · [Next](47-institution-growth.md)
