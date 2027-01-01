# 47. Can a slower research institution spread faster?

Four labs can coordinate who explores or decide independently. [Chapter 42](42-route-lottery.md) found that coordinated assignments sustain positive progress along a continuing lineage. Independent choices occasionally leave every lab on one approach, so the same lineage's long-run discovery rate is zero.

Now let successful groups found new groups that copy their assignment rule. Suppose coordination costs one extra round on 5% of tasks. With **1.05 successor groups per completion** in expectation, coordination spreads faster. With **two successors**, the independent rule spreads faster. The reversal occurs once, near 1.078 successors.

The comparison concerns growth in expected numbers of new groups. A sponsor that instead scores the progress of one continuing research program measures a different outcome.

[Verification program](institution_growth.py) · [50 growth comparisons](institution_growth_results.csv)

## What gets copied?

A group starts a fresh task using its parent's assignment rule. On completion it retires and produces an expected $b>1$ new groups, independently of the task duration. Each successor draws fresh assignments and difficulties and keeps the same rule. There is no capacity limit, competition for a fixed funding pool or inheritance of a partially completed task. The model describes early expansion under a common reproduction opportunity.

Use Chapter 42's two equilibria. The coordinated rule C assigns exactly two private entrants. The independent rule I gives each lab a fair coin. Before starting research, C incurs one extra round with probability $\theta$, independently on every task. This is a time cost to the institution. The labs' one-round prize comparisons are unchanged.

Let $T_C,T_I$ denote research rounds before adding that cost. Their survival probabilities at integer $t\ge0$ are

$$
S_C(t)=\frac{1}{(2t+1)(t+1)^2},\qquad
S_I(t)=\frac1{16}\left[\frac5{(t+1)^4}+6S_C(t)+\frac4{(3t+1)(t+1)}+\frac1{4t+1}\right].
$$

Write $f_j(t)=S_j(t-1)-S_j(t)$ for $t\ge1$ and $\phi_j(z)=E[z^{T_j}]$. The full duration transforms are $G_C(z)=(1-\theta+\theta z)\phi_C(z)$ and $G_I(z)=\phi_I(z)$.

## Selection on completion time

For a full duration distribution $p(t)$, let $u_0=1$ and $u_t$ be expected births at time $t$. Conditioning on the founder's duration gives

$$
u_t=b\sum_{s=1}^t p(s)u_{t-s}.
$$

The Euler–Lotka equation $bG(z)=1$ has one root in $(0,1)$ because $G$ increases continuously from zero to one. Multiplying the recurrence by $z^t$ gives an ordinary renewal equation with probability weights $bp(s)z^s$. These have finite mean because $z<1$, and span one since consecutive durations have positive probability. The discrete renewal theorem gives $u_t z^t\to 1/(bzG'(z))$. Thus expected births have log growth rate $-\log z$, even when the unweighted duration has infinite mean. The smaller root wins.

At the independent rule's root $z=z_I$, C grows faster precisely when

$$
\theta<\theta_*(z)=\frac{\phi_C(z)-\phi_I(z)}{(1-z)\phi_C(z)}
=\frac{\sum_{t\ge1}(S_I(t)-S_C(t))z^t}{\sum_{t\ge1}f_C(t)z^t}.
$$

The second equality uses $\phi(z)=1-(1-z)\sum_{t\ge0}S(t)z^t$. Fast multiplication puts relatively more weight on the earliest completions.

## Why the ranking changes only once

The last ratio is a weighted average of $h_t=(S_I(t)-S_C(t))/f_C(t)$ with weights proportional to $f_C(t)z^t$. We first check that $h_t$ increases strictly. Substituting $x=t-1$ gives $h_t=N(x)/(16D(x))$. In ascending powers of $x$, the coefficients are

~~~text
N   172  1393  4850  9547  11704  9235  4650  1413  224  12
D   880  3524  5856  5165   2548   666    72
~~~

The coefficient ratios $N_i/D_i$ increase through degree six. The remaining numerator coefficients are positive. In $N'D-ND'$ each pair $i>j$ contributes $(i-j)(N_iD_j-N_jD_i)x^{i+j-1}$, taking absent coefficients as zero. These terms are nonnegative and the constant is positive. This proves strict increase.

Differentiating the weighted average with respect to $\log z$ gives the strictly positive covariance of $h_t$ and $t$ under those weights. Thus $\theta_*$ increases with $z$. Its limit at zero is $h_1=43/3520$, about 1.22%. As $z$ approaches one the denominator tends to one and the numerator diverges because $S_I(t)\sim1/(64t)$ and $S_C$ is summable.

Increasing $b$ decreases $z_I$. Consequently, for any delay probability above $43/3520$ there is exactly one switch from C to I as $b$ increases from one. At or below that probability C wins for every finite $b>1$.

## A numerical example

| Expected successors | Delay probability at equality | C log growth at 5% delay | I log growth | Faster rule |
|---:|---:|---:|---:|---|
| 1.01 | 8.370% | 0.00846 | 0.00823 | C |
| 1.05 | 5.713% | 0.04170 | 0.04145 | C |
| 1.10 | 4.613% | 0.08191 | 0.08217 | I |
| 2 | 2.005% | 0.62280 | 0.63616 | I |
| 5 | 1.450% | 1.49839 | 1.52613 | I |

The coordinated rule still completes $1/(4\log 2-\pi^2/6+0.05)$ tasks per round along a continuing lineage. Independent choice still gives zero. The change in ranking arises because many descendants of fast finishers can appear while other groups remain stuck. These calculations do not give fixation probabilities or guarantee survival of a finite founding population.

Run **python -B research/institution_growth.py**. The program verifies the coefficient ratio against exact waiting probabilities at twenty arguments, solves the discounted equations by bisection and bounds the omitted probability transform by $z^{6001}S(6000)$. It checks selected rates independently against 900 rounds of the expected birth recurrence.

[Research notes](README.md) · [Previous](46-effort-contract.md) · [Next](48-project-turnover.md)
