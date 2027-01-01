# 13. When should scarce teaching opportunities be used?

Suppose every round trains the same number of projects, but the program can afford only a limited number of distinct teachers across rounds. Should it diversify early or late? The answer depends on which measure of memory the program is trying to improve.

Use the [finite population model](12-finite-memory.md) with $N$ projects, $T$ rounds, a uniform fresh pool of $K_t$ distinct teachers each round, and independent switching at constant rate $0<e<1/2$. Every project starts with the same founder variant. The first round therefore needs only one teacher. Set $K_1=1$ and fix the total teacher budget $\sum_t K_t=B$. Each additional eligible teacher costs one unit, independent of how many students choose that teacher. The schedule is fixed before signs are observed.

## 1. The expected signal is the same under every schedule

Let $Z$ be the founder sign and $M_T$ the final mean sign. Write $\lambda=1-2e$ and $d=\lambda^2$. Uniform resampling gives $E[M_T\mid Z]=\lambda^T Z$. No schedule improves this conditional expectation. What changes is the distribution around it.

The normalized estimate $M_T/\lambda^T$ is conditionally unbiased for $Z$. Its mean squared error is

$$
E[(M_T/\lambda^T-Z)^2]=\frac{1/N+(1-1/N)C_T}{d^T}-1,
$$

where $C_T$ is the expected product of two distinct final signs. Minimizing this error is equivalent to minimizing $C_T$. It also minimizes the error of the best linear predictor of $Z$ from $M_T$, since that error is $1-d^T/E[M_T^2]$. Neither criterion uses the entire distribution of the final count.

## 2. An ordering theorem for linear prediction

Chapter 12 gives $C_t=F_{K_t}(C_{t-1})$ with $F_k(x)=d/k+d(1-1/k)x$. Compare two adjacent pool sizes $a<b$. Expanding both affine compositions,

$$
F_b(F_a(x))-F_a(F_b(x))=d(1-d)(1/b-1/a)<0.
$$

Every later map has nonnegative slope. Thus moving a larger pool one step later cannot increase terminal error. Sorting a fixed multiset of pool sizes in increasing order is optimal for this criterion. The improvement can vanish if a later round has just one teacher, since $F_1$ erases earlier differences in pair correlation. This result assumes a common switch rate. If quality changes with pool size, the exchange argument needs to be redone.

For a fixed total rather than a fixed multiset, define $V(t,b)$ as the minimum attainable pair correlation at round $t$ with exactly $b$ units used. The first state is $V(1,1)=d$. Then

$$
V(t,b)=\min_{1\le k\le N} F_k(V(t-1,b-k)),
$$

where infeasible predecessor states are omitted. Monotonicity of each $F_k$ makes it sufficient to keep only the lowest preceding correlation. This dynamic program takes at most $O(TBN)$ scalar updates. The [implementation](allocation.py) stores schedules too.

## 3. A different objective gives a different allocation

An observer guessing the founder wants to maximize the probability of a correct sign. Let $u_T,v_T$ be the final count distributions conditional on the two founders. The best accuracy is $1/2+\sum_j|u_T(j)-v_T(j)|/4$. It depends on more than the second moment.

Take $N=12,T=5,B=7,e=0.05$. There are ten feasible schedules with the first slot fixed. The two extra slots can be placed together in any of four rounds or separately in any of six pairs. Exact rational arithmetic gives

| Eligible teachers by round | Final second moment | Best accuracy |
|---|---:|---:|
| 1, 1, 1, 2, 2 | **0.726728146** | 82.8046% |
| 1, 1, 1, 1, 3 | 0.731783333 | **84.5310%** |
| 1, 1, 1, 3, 1 | 0.825833333 | 82.8046% |

The first schedule is optimal for the mean squared error above. The second is optimal for classification. The third shows how a final bottleneck removes the earlier benefit. The script prints all ten rows.

## 4. Why two teachers can be no better than one for guessing the founder

The following exact result explains nine tied accuracies in the example. If the **last** pool contains one or two teachers, the best accuracy from the final cohort is identical for every earlier schedule under this neutral symmetric model.

Let $B_p$ be the binomial count law for $N$ trials with probability $p$. With one teacher the final count distribution is a mixture of $B_{1-e}$ and $B_e$. The difference between the positive and negative founder laws is

$$
u_T-v_T=\lambda^{T-1}(B_{1-e}-B_e).
$$

With two teachers let $H$ be the number of positive teachers in the pool. Given $H=0,1,2$, the final laws are $B_e,B_{1/2},B_{1-e}$. Sign symmetry interchanges $H=0$ and $H=2$ across founder assignments and leaves $H=1$ unchanged. The middle contribution cancels. Under a positive founder,

$$
P(H=2)-P(H=0)=E[H-1]=\lambda^{T-1}.
$$

The last equality follows because $H-1$ is the average of the two teacher signs. The difference of the two final laws is therefore exactly the same as for one teacher. Two teachers change how often a cohort looks decisive without changing the optimal probability of a correct guess. A third teacher introduces an additional pair of distinguishable mixtures, so this cancellation need not continue.

For an even final count, split exact voting ties uniformly if using majority vote. All reported accuracies use the optimal likelihood comparison directly. The proof relies on a fair founder, symmetric noise, an unobserved genealogy and uniform teaching weights. Access to individual teacher identities or the intermediate cohorts defines another observation problem.

## 5. A testable comparison

Randomize entire five-round populations between the first two schedules in the table. Use blind founder prediction and prespecify the squared error of the normalized mean separately. Keep descendant counts, evaluation cost and the total number of eligible teachers fixed. Measure how much work each teacher actually performs. If concentrating teaching changes the error rate, estimate it by round and test the constant-rate assumption before interpreting the result.

The practical implication is narrow. If the aim is to preserve a convention as a recoverable binary choice, a variance-based funding rule can choose the wrong schedule. A program interested in the quality of the convention should add independent editing tests rather than treating recoverability as a proxy for usefulness.

[Exact optimizer and exhaustive comparisons](allocation.py) · [Research notes](README.md) · [Previous](12-finite-memory.md) · [Next](14-funding-memory.md)
