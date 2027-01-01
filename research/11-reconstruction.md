# 11. Can a population remember a founder that individual students forget?

Suppose every new research group performs the same useful routine. The procedure has two equally effective variants, as in [Chapter 10](10-transmission.md). A randomly assigned founder uses one version. A hundred training rounds later, can a blinded observer recover the assignment from the last cohort?

This is a question about the information in a population. Adoption can remain at 100% in every example below. The mathematical starting point is the classical binary broadcast problem studied by [Evans, Kenyon, Peres and Schulman](https://doi.org/10.1214/aoap/1019487349). The derivation below specializes to independent symmetric errors and branching schedules shared by all nodes of a given generation.

## 1. Randomized signs on a training tree

Draw $X_0$ uniformly from $\{-1,+1\}$. In generation $k$ each parent has $b_k$ children. Each child inherits the parental sign times an independent random sign with mean $\lambda_k=1-2e_k$, where $e_k$ is the probability of switching variants. Assume $2\le b_k\le B<\infty$ and $0<\lambda_k\le1$. If $\lambda_k=0$ at any level, that level cuts the information path entirely. A known negative correlation can be handled by reversing the coding at that step.

Write $N_t=\prod_{k=1}^t b_k$, $l_t=\prod_{k=1}^t\lambda_k$ and $P_t=N_t l_t^2$, with empty products equal to one. Every single leaf has correlation $l_t$ with the founder. The best guess from that leaf succeeds with probability $(1+l_t)/2$.

Let $Y_t$ comprise the labeled leaves and let $m_t=E[X_0\mid Y_t]$. Define $I_t=E[m_t^2]$. The best possible classification accuracy is $(1+E|m_t|)/2$. Since $I_t\le E|m_t|\le\sqrt{I_t}$, a positive lower bound on $I_t$ guarantees an advantage over chance, and convergence of $I_t$ to zero rules out every rule using only $Y_t$.

## 2. A finite-depth lower bound that counts shared ancestors

Let $S_t$ sum the leaf signs and define $W_t=S_t/(N_t l_t)$. Conditional on the entire tree through level $t-1$, each new sign has variance $1-\lambda_t^2$. Errors are independent, so

$$
E[W_t\mid\mathcal F_{t-1}]=W_{t-1},\qquad
E[(W_t-W_{t-1})^2]=\frac{1-\lambda_t^2}{P_t}.
$$

The increments are orthogonal. Since $W_0=X_0$, we obtain

$$
E[W_t^2]=1+\sum_{k=1}^t\frac{1-\lambda_k^2}{P_k},\qquad
1=E[X_0 W_t]=E[m_t W_t].
$$

Cauchy–Schwarz gives

$$
I_t\ \ge\ \left(1+\sum_{k=1}^t\frac{1-\lambda_k^2}{P_k}\right)^{-1}.
$$

This calculation accounts for correlated leaves. Treating all $N_t$ signs as independent given the founder omits the noise they inherit from shared intermediate teachers.

## 3. An upper bound for every estimator

Consider two observations independent conditional on a fair binary parent. Suppose their posterior means under separate observation are symmetric about zero. At fixed magnitudes $u,v$, their signs have marginal probabilities $1/2$ for either sign, and the joint sign probabilities are $(1\pm uv)/4$ for each agreeing or disagreeing pair. This follows because each posterior mean $m$ has likelihood relative to its unconditional law equal to $1+xm$ given parent sign $x$. The magnitudes are independent since each has the same distribution under either parent sign.

The combined posterior mean is $(m_1+m_2)/(1+m_1m_2)$ on outcomes of positive probability. Averaging its square over the signs, with $a=u^2,b=v^2$, gives

$$
\frac{a+b-2ab}{1-ab}\ \le\ a+b-ab.
$$

The difference is $ab(1-a)(1-b)/(1-ab)$, with the perfect-observation case handled directly. The combined channel remains symmetric. Thus combining independent branches with separate posterior second moments $x_i$ yields at most $1-\prod_i(1-x_i)$.

For a fixed leaf depth $t$, let $J_k$ measure the posterior second moment for a level-$k$ node using its descendants at depth $t$. Then $J_t=1$ and $J_0=I_t$. Across one parent-child edge, the posterior mean is multiplied by $\lambda_k$. Set $s=\lambda_k^2J_k$. Combining two branches first, then upper bounding each remaining contribution by $s$, gives

$$
J_{k-1}\le 1-(1-s)^{b_k}\le b_k s-s^2.
$$

Taking reciprocals and using $1/(1-x)\ge1+x$ for $0\le x<1$,

$$
\frac1{J_{k-1}}\ge\frac1{b_k\lambda_k^2J_k}+\frac1{b_k^2}.
$$

Iterating toward the root proves

$$
I_t\le\min\left\{1,\left(\frac1{P_t}+\sum_{k=1}^t\frac1{b_k^2 P_{k-1}}\right)^{-1}\right\}.
$$

## 4. What the two inequalities imply

**Criterion for these bounded branching schedules.** A nonvanishing advantage in founder prediction exists exactly when

$$
\sum_{k=0}^\infty\frac1{P_k}<\infty.
$$

Convergence keeps the lower bound positive. Divergence forces the upper bound to zero since $b_k\le B$. For constant $b,\lambda$ the criterion becomes $b\lambda^2>1$. At equality the two bounds give $I_t$ of order $1/t$. The critical switch probability is $(1-1/\sqrt b)/2$.

| Children per parent | Switch rate | Single-leaf correlation at depth 20 | $b\lambda^2$ | Long-run population signal |
|---:|---:|---:|---:|---|
| 2 | 20% | 0.00003656 | 0.72 | Vanishes |
| 3 | 20% | 0.00003656 | 1.08 | Persists |
| 4 | 25% | 0.00000095 | 1 | Vanishes |

The same vanishing individual signal accompanies opposite collective outcomes. For the three-child example the limiting lower bound on $I_t$ is $1/[1+0.64/0.08]=1/9$, guaranteeing at least 55.56% accuracy after rounding, even though one leaf approaches chance.

**A growing final cohort can still forget.** Fix $b_k=4$ and choose $\lambda_k^2=(1+1/k)^\gamma/4$ with $0<\gamma\le2$. Then $P_t=(t+1)^\gamma$ grows without bound for every positive $\gamma$. Yet the founder can be reconstructed asymptotically only for $\gamma>1$. This is why a large terminal value of $N_t l_t^2$ alone is insufficient. Noise accumulated in the intermediate cohorts matters.

## 5. Why common training errors matter

Suppose all children at level $k$ share one random sign flip, independent across rounds. Each edge has exactly the same marginal error probability as before. All terminal signs now coincide and best accuracy is $(1+l_t)/2$, regardless of how many descendants there are. With constant $0<\lambda<1$, the signal disappears even above the independent-edge threshold. Under independent edges the expected product of two sibling signs is $\lambda_k^2$. Under the shared flip it is one. This contrast is directly measurable.

A finite budget can also cap $N_t$. The criterion assumes a growing tree with no merging, selection on signs or shared caches. It cannot be applied mechanically to fixed-size populations, mixed teachers, dropped routines, or descendants selected on the observed variant.

## 6. A replication design

1. Randomize founder variants independently across many trees. Hide the founder identity and all intermediate records from the final classifier.
2. Hold the task distribution and per-child budget fixed. Report total budget, which grows with branching. For an equal-total comparison, vary tree depth and branching jointly and use the finite bounds above.
3. Estimate switching probabilities on separate calibration trees. Test for asymmetry, sibling dependence and common round shocks. Keep nonusers as a separate outcome. The binary model requires complete use.
4. Predict the final founder from held-out leaf signs. For a known tree, a leaf sends its observed sign. A parent combines child messages $m_i$ as $\tanh(\sum_i\operatorname{atanh}(\lambda_k m_i))$, with perfect signals handled by limits. This is the posterior formula above applied recursively.
5. Use independent founder trees as the replication units. Compare with a single random leaf, shuffled founder labels and a condition that exposes all children to a common error. Evaluate research quality separately.

Recovering the founder's variant establishes preserved information under the experimental assumptions. It cannot tell us whether that variant is useful or whether any editor became more capable.

[Exact finite-tree checks](reconstruction.py) · [Research notes](README.md) · [Previous](10-transmission.md) · [Next](12-finite-memory.md)
