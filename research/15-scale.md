# 15. How many projects offset a stronger funding bias?

In [Chapter 14](14-funding-memory.md), stronger rewards for variant A made founder histories harder to distinguish. With a fixed finite reward ratio, enough projects can resolve even a small difference in adoption. What happens if the population and the reward ratio grow together?

**Result.** At fixed depth $t\ge2$, the transition between reliable recovery and chance accuracy occurs when the number of projects is of order $r^{2(t-1)}$. At three rounds, doubling a sufficiently large reward ratio requires roughly sixteen times as many projects to maintain the same intermediate accuracy. This scaling concerns the recovery of a historical convention. It says nothing about the amount of compute needed to improve an editor.

## 1. The deterministic gap

Keep the switching probability $0<e<1/2$ fixed. Write $\lambda=1-2e$ and $F_r(x)=e+\lambda rx/(1-x+rx)$. Each of $N$ children independently samples a parent with weights $r$ for A and one for B, then switches independently. Only the last cohort is visible to the observer. The two founder assignments are equally likely.

Use $x_t^+,x_t^-$ for the **deterministic** iterates from one and zero, and $d_t=x_t^+-x_t^-$. These are distinct from the expected finite-population shares. Subtracting the two fractions gives an exact recursion

$$
d_{j+1}=\frac{\lambda r\,d_j}
{[1+(r-1)x_j^+][1+(r-1)x_j^-]}.
$$

We have $d_1=\lambda$, $x_1^+=1-e$ and $x_1^-=e$. Both shares converge to $1-e$ as $r\to\infty$ at every depth $j\ge2$, uniformly in $j$, since all inputs from round one onward lie in $[e,1-e]$. At fixed $t\ge2$ this gives

$$
d_t\sim C_t r^{-(t-1)},\qquad
C_t=\frac{\lambda^t}{e(1-e)^{2t-3}}.
$$

The first contraction contributes $\lambda/[re(1-e)]$. Each subsequent one contributes $\lambda/[r(1-e)^2]$. For growing depths use the exact recursion. Replacing every multiplier by its leading term without bounding accumulated errors can give a wrong limit.

## 2. Why intermediate sampling noise becomes negligible

Let $X_j$ be the random share in one founder arm and $x_j$ its deterministic counterpart. Conditional on $X_j$, the next count has distribution $\mathrm{Bin}(N,F_r(X_j))$. The last count is a mixture of binomials. Replacing it by a single binomial requires proof because the intermediate projects share ancestry.

**Uniform approximation.** For fixed $e$, as $N,r\to\infty$, the total variation distance between the law of $NX_t$ and $\mathrm{Bin}(N,x_t)$ tends to zero uniformly over $t\ge2$ and both founder arms.

**Proof.** For any $j\ge1$, the conditional binomial mean share is at least $e$. Conditional variance is at most $1/(4N)$, so $P(X_j<e/2)\le1/(Ne^2)$ by Chebyshev's inequality. On the complementary event the difference formula gives

$$
|F_r(X_j)-F_r(x_j)|\le L|X_j-x_j|,\qquad L=\frac{2\lambda}{re^2}.
$$

Write $a_j=E|X_j-x_j|$. The conditional sampling error has mean absolute value at most $1/(2\sqrt N)$. Bound the difference in probabilities by one on the exceptional event. Then

$$
a_1\le\frac1{2\sqrt N},\qquad
a_{j+1}\le\frac1{2\sqrt N}+L a_j+\frac1{Ne^2}.
$$

Eventually $L<1/2$, so all $a_j$ are $O_e(N^{-1/2})$, with constants independent of depth. The expected absolute error in the final binomial parameter is at most $L a_{t-1}+1/(Ne^2)$.

To convert parameter error into total variation, differentiate the binomial mass $b_i(p)$. The derivative is $b_i(p)(i-Np)/[p(1-p)]$. Summing absolute derivatives and bounding mean absolute deviation by standard deviation gives, for $p,q\in[e,1-e]$,

$$
\operatorname{TV}(\mathrm{Bin}(N,p),\mathrm{Bin}(N,q))
\le \frac{\sqrt N}{2\sqrt{e(1-e)}}|p-q|.
$$

Integrate along the parameter interval and average over the mixing distribution. The resulting error is $O_e(r^{-1}+N^{-1/2})$. This bound controls every classifier, including ones that exploit rare counts. It needs both fixed positive switching noise and increasingly strong selection.

## 3. A classification limit

Let $\Phi$ be the standard normal distribution function. For any sequence of depths $t=t_N\ge2$ and ratios $r=r_N\to\infty$, if $\sqrt N\,d_t\to h\in[0,\infty]$, the optimal founder accuracy satisfies

$$
\boxed{\lim_{N\to\infty} A_t =
\Phi\!\left(\frac{h}{2\sqrt{e(1-e)}}\right).}
$$

**Proof.** The uniform approximation changes optimal accuracy by at most the mean of the two arm distances. For the proxy binomials, the likelihood ratio increases with the count. Its log divided by $N$ at count fraction $y$ is

$$
y\log(x_t^+/x_t^-)+(1-y)\log[(1-x_t^+)/(1-x_t^-)].
$$

For finite positive $h$, put $m=(x_t^++x_t^-)/2$. Taylor expansion around $m$ gives $d_t(y-m)/[m(1-m)]+O_e(d_t^3)$ uniformly over $y$. The decision threshold is $m+O_e(d_t^2)$, differing from the midpoint by $o(N^{-1/2})$. Under either arm the binomial central limit theorem gives the stated accuracy because the limiting share is $1-e$. For $h=0$ the binomial variation bound forces chance accuracy. For $h=\infty$, Chebyshev's inequality at the midpoint gives vanishing error. This proves all three regimes.

At fixed $t$ write $r=cN^{1/[2(t-1)]}$ for $c>0$. The limiting accuracy is

$$
\Phi\!\left(\frac{C_t}{2c^{t-1}\sqrt{e(1-e)}}\right).
$$

Slower divergence of $r$ yields accuracy approaching one. Faster divergence yields chance. For a desired accuracy $a$ strictly between one half and one, the leading project count is

$$
N\sim \frac{4e(1-e)[\Phi^{-1}(a)]^2}{C_t^2}\,r^{2(t-1)}.
$$

This is a large-ratio approximation. It can be inaccurate at realistic small sizes.

## 4. Checking the approximation in two ways

At $e=0.25,t=3,r=N^{1/4}$ the limit is 91.44%. Evaluating the full finite Markov chain gives

| Projects | Funding ratio | Optimal accuracy | Single-binomial approximation | Larger of the two arm TV errors |
|---:|---:|---:|---:|---:|
| 64 | 2.828 | 70.54% | 71.37% | 0.04992 |
| 256 | 4.000 | 76.38% | 77.04% | 0.02995 |
| 1,024 | 5.657 | 81.13% | 81.55% | 0.01523 |
| 2,048 | 6.727 | 82.99% | 83.30% | 0.01040 |

The finite proxy already performs well at 2,048 projects, while the infinite-size limit still overstates accuracy by more than eight percentage points. Most of the discrepancy here comes from approximating the deterministic gap by its leading power.

For larger populations the script simulates the conditional counts directly, so it avoids allocating an $N$ by $N$ matrix. The decision rule predicts A above the deterministic midpoint and B otherwise. It is asymptotically optimal. At finite sizes it is only a prespecified rule.

| Projects | Ratio | Simulated midpoint accuracy |
|---:|---:|---:|
| 10,000 | 10 | 86.22% |
| 1,000,000 | 31.62 | 90.04% |
| 100,000,000 | 100 | 90.92% |
| 10,000,000,000 | 316.23 | 91.18% |

Each row uses 100,000 independent simulated populations per founder arm with a seeded generator. The standard error is at most 0.112 percentage points per row. The large counts are a mathematical stress test, not observed project budgets.

## 5. What would change the conclusion?

If a fixed archive, shared failures or common teachers correlate switching across students, the conditional binomial law may fail. If the switch rate shrinks with population size, the uniform lower bound on the expected minority share disappears. If an observer gets intermediate records, the first round alone contains additional evidence about the founder. Each change requires a new calculation.

[Verification and simulation](scale.py) · [Research notes](README.md) · [Previous](14-funding-memory.md) · [Next](16-relay-experiment.md)
