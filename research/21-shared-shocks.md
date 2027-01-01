# 21. Who benefits when every lab faces the same change?

Suppose a program gives teaching opportunities to procedures that produce faithful successors. In [Chapter 19](19-validation.md) a diagnostic helped in a changed environment but cost teaching capacity in a stable one. How often must the environment reverse before selection favors the diagnostic?

The answer depends on **who encounters the reversal together**. With independent project environments, the estimated crossover from inheritance to diagnostic reuse is 21.82%. If all projects encounter the same environment each generation, the crossover falls to 16.53%. The calculations below connect the earlier learning experiment to a new allocation model. They do not report observations of actual funding decisions.

[Code](shared_shocks.py) · [Numerical estimates and intervals](shared_shocks_results.csv) · [Source experiment](validation.py)

## 1. What reproduces?

One selection cycle contains a complete two-transfer trial from Chapter 19. A policy specifies what the first student does when teaching a second one. It passes unchanged to projects selected for the next cycle. The task and the founder are drawn afresh each cycle. This allows a policy to persist across tasks while resetting the learned program. Policy inheritance is an assumption here.

Suppose each project has the same number of trial opportunities, a trial earns a successor slot only for an exact final rule, and slots are normalized to a common total. Use a large population so the fractions among projects of each policy equal their conditional probabilities. Write $p_i$ for policy $i$'s share and $w_i$ for its fraction of successful trials. Then

$$
p_i'=\frac{p_i w_i}{\sum_j p_j w_j},\qquad
\log\frac{p_i'}{p_j'}-\log\frac{p_i}{p_j}=\log w_i-\log w_j.
$$

This is a relative allocation model. A fixed external budget can maintain the total population even with low success probabilities. Exact recovery measures functional inheritance. Selection for editing ability would require a different payoff.

The three policies on the estimated performance frontier have the following rates. The other three policies tested in Chapter 19 are each worse in both environments than at least one displayed policy in the point estimates.

| Policy | Stable $a_i$ | Reversed $b_i$ |
|---|---:|---:|
| Inherit the order | 0.220123 | 0.133026 |
| Diagnose and reuse the record | 0.208954 | 0.173035 |
| Reverse the order | 0.144562 | 0.208527 |

## 2. Selection before or after averaging over environments

Let $s$ be the marginal reversal probability. Each policy starts with positive representation. Compare two mechanisms with the same $s$.

**Independent projects.** Each project encounters its own environment. Every generation averages over both environments within each policy. Its multiplier before common normalization is

$$
W_i^{\mathrm{ind}}=(1-s)a_i+s b_i.
$$

**Shared changes.** Each generation draws a single environment for all projects, independently through time. Within that generation project-specific tasks and errors remain independent given the shared environment. The law of large numbers applied to the log share ratio gives the effective multiplier

$$
W_i^{\mathrm{shared}}=a_i^{1-s}b_i^s.
$$

Policies with the largest multiplier grow in relative share when present. Ties in expected log growth under common changes do not guarantee a stationary frequency. Realized share ratios can keep fluctuating.

For two policies with rates $(a,b)$ and $(c,d)$, suppose $a>c>0$ and $d>b>0$. Set $u=a-c$ and $v=d-b$. Their crossings are

$$
s_{\mathrm{ind}}=\frac{u}{u+v},\qquad
s_{\mathrm{shared}}=\frac{\log(a/c)}{\log(a/c)+\log(d/b)}.
$$

A useful sign test follows by defining the logarithmic mean $L(x,y)=(x-y)/(\log x-\log y)$ for distinct positive arguments. The shared crossover is smaller exactly when $L(a,c)>L(d,b)$. To see this, substitute $\log(a/c)=u/L(a,c)$ and $\log(d/b)=v/L(d,b)$ and compare the two fractions. A fixed absolute advantage counts more in log growth when the competing success rates are low.

| Change of winning pure policy | Independent projects | Shared changes | Shared minus independent, paired 95% interval |
|---|---:|---:|---:|
| Inherit to reuse | 21.82% | 16.53% | −5.29 pp [−6.07, −4.44] |
| Reuse to reverse | 64.47% | 66.38% | +1.91 pp [+1.37, +2.47] |

Shared environments widen the range in which reuse wins among these pure policies. Each boundary shifts in a different direction. At $s=0.20$ the point estimates favor inheritance for independent projects and reuse under shared changes. The independent difference has a bootstrap interval spanning zero, so the winner at exactly 20% is uncertain. The paired shift in the boundary is estimated more precisely than either boundary separately.

## 3. Partial synchronization

Suppose a fraction $\rho$ of generations, drawn independently, use the shared mechanism and the rest use independent project environments. Each project still has reversal probability $s$. For $0<s<1$, the correlation of the binary environmental indicators of two distinct projects in a generation is exactly $\rho$. Indeed their joint probability of reversal is $\rho s+(1-\rho)s^2$.

The long-run log multiplier is

$$
g_i(\rho)=(1-\rho)\log[(1-s)a_i+s b_i]
+\rho[(1-s)\log a_i+s\log b_i].
$$

For fixed $s$ every pairwise difference is affine in $\rho$. If the two extreme rankings disagree, the crossover is $\rho_*=\Delta g(0)/[\Delta g(0)-\Delta g(1)]$. This interpolation assumes a particular mixture of whole-generation mechanisms. A generic pairwise correlation does not determine the distribution of the population-wide fraction reversed.

## 4. An organization can mix methods even under one shared shock

Now let an organization deliberately assign a fraction $x$ of its projects to the first policy and $1-x$ to the second before observing the environment. All projects share the change, but the organization pools successful slots and resets its allocation each cycle. The inherited trait is the allocation rule $x$. Unmanaged competing lineages do not automatically implement this rebalancing.

Under shared changes the organization maximizes

$$
G(x)=(1-s)\log(c+ux)+s\log(d-vx).
$$

Differentiating twice gives a negative second derivative for $0\le x\le1$. Setting the first derivative to zero and clipping to the interval yields

$$
x_*=\min\{1,\max\{0,(1-s)d/v-sc/u\}\}.
$$

It uses both policies when $ub/(ub+va)<s<ud/(ud+vc)$. Under independent project environments the objective is the logarithm of a positive affine function, so only ties require consideration of interior choices.

With the three displayed policies the feasible pairs of conditional success rates form their convex hull. Because growth increases in both rates, an optimum lies on the upper frontier. Reuse lies above the line between the fixed policies, which can be checked from the ordering of the independent crossovers. Apply the two-policy formula along each adjacent segment.

| Shared reversal probability, estimated boundaries | Growth-maximizing allocation under the model |
|---|---|
| Below 14.44% | Inherit |
| 14.44% to 18.78% | Mix inherit and reuse |
| 18.78% to 60.04% | Reuse |
| 60.04% to 72.35% | Mix reuse and reverse |
| Above 72.35% | Reverse |

At an interval endpoint the mixed allocation reaches a pure one. Pooling gives a different decision problem from the competition between pure policies in Section 2. These boundaries are descriptive estimates. They omit coordination costs, stochastic extinction and the cost of measuring successful transmission.

## 5. How to falsify the allocation model

Randomize groups to synchronized or independent input changes at the same marginal frequency. Keep teacher slots, tasks per policy and costs fixed. Start with a known positive share of each policy, log the measured conditional rates and compare the mean change in log share ratios with the predicted difference. In a separate arm pool rewards and restore a fixed mixture each generation. Include groups near the crossing and groups far enough away for a decisive prediction. In small populations record extinction explicitly because a zero count makes the log share ratio undefined.

An allocation based on visible output instead of exact recovery can select a different policy. If all teaching procedures depend on one shared software component, conditional errors may also remain correlated after controlling for the environment. Either finding would call for a different multiplier model.

## 6. Reproduction and uncertainty

~~~sh
python -B research/shared_shocks.py
python -B research/shared_shocks.py --write
~~~

The script reruns all 32,768 source blocks, checks all 12 conditional means against the Chapter 19 CSV and verifies the optimizing formula against a 2,001-point grid for 101 values of $s$ per frontier segment. It draws 4,000 paired bootstrap samples with seed 21077. Each independent block contributes six binary outcomes for the three frontier policies in both environments. Sampling counts of the distinct six-bit patterns from their empirical multinomial distribution is equivalent to resampling entire blocks with replacement.

The CSV reports percentile intervals conditional on the displayed frontier and simulated task model. It holds the frontier membership fixed, so the intervals exclude uncertainty in selecting the frontier and in the allocation assumptions. Reusing the Chapter 19 sample here gives a new mathematical interpretation of those data, not an independent learning experiment.

[Research notes](README.md) · [Previous](20-record-value.md) · [Next](22-fixation.md)
