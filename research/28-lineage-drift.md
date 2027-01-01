# 28. Does the loss of editing ability continue for more than one round?

[Chapter 27](27-menu-drift.md) proved a one-step result. Repeated edits pose a different problem because the editor has already acted on information about its own interface. This chapter keeps that interface fixed throughout each lineage.

Three results have different scopes.

* **All capacities and sizes.** The number of accepted greedy edits is at most $n-k$. There are examples attaining the bound.
* **One enabled action, any size.** At every possible round, ordinary ability rises in the population mean while the mean gain delivered to independently drawn target editors falls. The expected total number of accepted edits approaches $e-2$, about 0.718, even as the number of possible actions grows without bound.
* **Every capacity through eight branches.** Exhaustive integer calculations show that the distribution of gains on independent targets deteriorates weakly at every round. Some individual pairs of opposite transitions favor improvement. A new coupling of the population distributions is needed to certify the aggregate ordering.

[Verification program](lineage_drift.py) · [All 84 round summaries](lineage_drift_results.csv)

## 1. The fixed-interface process

Number branches from 0 to $n-1$ in decreasing order of strictly positive repair value. An editor holds a set $S_t$ of $k$ indices. Its proposals are the labels $Q_t=\pi(S_t)$ under the original permutation. Start with independent uniform $S_0$ and $\pi$. Proposal $z$ is the smallest label in $Q_t$ missing from $S_t$. If no such label exists, or $z>\max S_t$, keep the editor unchanged. Otherwise replace $\max S_t$ by $z$. An unchanged state stays fixed. Count rounds starting with the first attempted edit.

The maximum enabled index strictly decreases at each acceptance. It starts at most at $n-1$ and cannot drop below $k-1$. Thus at most $n-k$ edits are accepted. To attain the bound, keep the first $k-1$ indices fixed by the permutation. Start with those indices and $n-1$. On the remaining indices use the cycle mapping $j$ to $j-1$ when $j>k-1$, and $k-1$ back to $n-1$. Each edit then replaces the only moving index by its predecessor.

For $n=6,k=3$ this sharpens the nine-step bound from the index sum in [Chapter 25](25-preservation.md) to three steps for greedy replacement. The protected policies there can remove an index other than the largest, so this sharper argument does not cover them.

## 2. A complete solution for one enabled action

Let $k=1$. Write $X_t$ for the enabled index after round $t$ and $Y_t=\pi(X_t)$ for its proposed label. Then $X_t=\min(X_{t-1},Y_{t-1})$. Let $L$ count all accepted changes.

For round $t$ to be accepted, the trajectory must begin with a strictly descending sequence

$$
j_0>j_1>\cdots>j_t,\qquad \pi(j_{i-1})=j_i\quad(1\le i\le t).
$$

There are $\binom n{t+1}$ choices of indices and $(n-t)!$ completions of the permutation for each. The sample space has $n\,n!$ elements. Therefore, for $1\le t\le n-1$,

$$
P(L\ge t)=\frac{n-t}{n(t+1)!},\qquad
E[L]=\sum_{t=1}^{n-1}\frac{n-t}{n(t+1)!}\ \longrightarrow\ e-2.
$$

Here $e$ is Euler's number. The factorial tail permits taking the limit term by term. The longest possible lineage grows linearly with $n$, while a uniformly drawn lineage typically stops early.

### Why the next proposal gets worse

Conditional on round $t$ being accepted, the indices form a uniformly chosen subset of size $t+1$ in descending order. The outgoing proposal $Y_{t-1}=j_t$ is its smallest element. The new proposal $\pi(j_t)$ is uniform among the $n-t$ unused images. One is the largest element $j_0$. All others lie outside the subset.

Averaging over subsets, the new proposal has the distribution of their maximum with weight $1/(n-t)$ and a uniform index with the remaining weight. The second component follows by symmetry of an index drawn uniformly from the unused complement. It has zero weight when the subset fills the domain. Both distributions are stochastically larger than the old minimum. Smaller indices are more useful. This compares distributions, not paired trajectories. A particular new proposal may be better than its predecessor.

On all trajectories where the round fails, the proposal stays unchanged. Thus the unconditional proposal index becomes stochastically larger at every possible round. Chapter 27's target injection shows that a larger label weakly reduces every positive target-gain tail under uniform independent evaluation. For one enabled action, mean gain strictly decreases with label until the last index. For label $j$, it equals $\sum_{i>j}(w_j-w_i)/(n\sum_i w_i)$. Consequently the population mean of this gain strictly falls at each $t=1,\ldots,n-1$.

### A quantitative separation

The expected minimum of the conditional subset is $(n-t-1)/(t+2)$, and the expected maximum is its reflection about $(n-1)/2$. To see the first formula, distribute the $n-t-1$ unchosen indices into the $t+2$ gaps before, between and after the chosen indices. All ordered gap compositions occur equally often. The expected spacing between adjacent selected indices is therefore $(n+1)/(t+2)$.

Multiplying the conditional changes by the acceptance probability yields

$$
E[X_{t-1}-X_t]=\frac{(n-t)(n+1)}{n(t+2)!},\qquad
E[Y_t-Y_{t-1}]=\frac{(n-t+1)t(n+1)}{2n(t+2)!}.
$$

Initially both expected indices are $(n-1)/2$. Summing, dividing by $n$ and using the factorial tails gives

$$
\lim_{n\to\infty}\frac{E[X_L]}n=3-e\approx0.282,\qquad
\lim_{n\to\infty}\frac{E[Y_L]}n=2-\frac e2\approx0.641.
$$

These are normalized **index ranks**, not success probabilities. The editor ends up able to repair a more important branch while proposing a less important branch when it edits someone else.

## 3. Why the old edge argument fails

For $n=5,k=2$ there are $10\cdot120=1,200$ starting pairs. In round two, three trajectories move from proposal menu $\{0,3\}$ to $\{2,3\}$ and four move back. The reverse direction leads to a better menu. Thus the edge-by-edge sign argument used at the initial uniform draw is unavailable. A favorable edge does not settle the net change.

For a population-level comparison put each menu in increasing order. Write $Q\preceq P$ when every coordinate of $Q$ is at most its counterpart in $P$. Chapter 27 implies that any gain tail on an independent uniform target is nonincreasing along this order.

Let $b(Q)$ and $a(Q)$ be the counts of a menu before and after an edit round. For every legal single-index increase by one, allow a nonnegative integer flow $f(Q,P)$. Check the balance conditions

$$
b(Q)-a(Q)=\sum_P f(Q,P)-\sum_P f(P,Q).
$$

Multiplying by any nonincreasing score $V$ and summing proves

$$
\sum_Q [b(Q)-a(Q)]V(Q)=\sum_{Q,P} f(Q,P)[V(Q)-V(P)]\ge0.
$$

The flow is a **comparison between marginals**. It need not describe the observed transitions of any actual lineage. The solver routes excess counts to deficits by allowed moves and verifies the resulting balance at every menu. Since each legal increase strictly reduces mean gain under strictly ordered weights, any positive routed mass gives strict mean decline. For strictness, write the neighboring menus as $C\cup\{x\}$ and $C\cup\{y\}$ with $x<y$. Consider target $C\cup\{y\}$. It accepts $x$ and has no available common proposal. Its only possible preimage in Chapter 27's injection is $C\cup\{x\}$. The latter target either cannot accept $y$ or gains strictly less from $y$ because both targets have the same larger maximum in that case. At thresholds between these two gains the injection misses at least one target. Integrating the tail inequalities gives a strict mean difference.

## 4. Exhaustive results and scope

Across sizes $2\le n\le8$ and all $1\le k<n$, the program follows 10,924,936 starting editor-interface pairs. It counts each initial pair once per size and capacity and keeps the original permutation while stepping through all $n-k$ potential rounds. All 84 marginal comparisons admit a verified flow, each with positive mass. In 34 of them at least one pair of observed transitions favors a better menu. The following rows use linear weights $w_j=n-j$.

| Branches | Capacity | Round | Accepted edits | Edges favoring better menus | Mean change in target gain |
|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 2 | 228 | 2 | −0.4928 pp |
| 6 | 3 | 1 | 11,376 | 0 | −0.1640 pp |
| 6 | 3 | 2 | 4,320 | 4 | −0.2756 pp |
| 6 | 3 | 3 | 756 | 6 | −0.1088 pp |
| 8 | 4 | 2 | 1,380,960 | 51 | −0.1367 pp |

The transport check covers all strictly decreasing positive weights at the enumerated sizes because the greedy path depends only on their ordering. The numerical drift column depends on their magnitudes. For larger sizes with several enabled actions, the general multi-round ordering remains open here. In particular, the one-step result alone does not solve it.

~~~sh
python -B research/lineage_drift.py
python -B research/lineage_drift.py --write
~~~

The CSV counts actual reversed edges separately from routed units and the number of unit moves in the constructed flow. The program checks termination, successive marginal consistency, the five-branch edge counts and the three one-action formulas for acceptance and mean rank changes. All count and balance checks use integers or exact fractions.

[Research notes](README.md) · [Previous](27-menu-drift.md) · [Next](29-two-holes.md)
