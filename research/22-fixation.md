# 22. A growth advantage does not guarantee survival

Consider a program with 32 project slots and one team that reuses diagnostic records. Other teams inherit the original check order. Suppose a shared reversal occurs in 20% of selection cycles. Under the allocation model below the reuse policy has a long-run relative growth advantage in an infinite population. In the finite program, its probability of eventually occupying every slot is only **4.51%**. Its risk of disappearing is 95.49%.

The neutral benchmark for one project is 3.125%. Selection improves its chance of fixation by about 44% relative to that benchmark while leaving extinction the most likely outcome.

[Finite-state solver](fixation.py) · [19 initial conditions](fixation_results.csv) · [Large-population model](21-shared-shocks.md)

## 1. Allocate a fixed number of slots

Keep only two pure policies from Chapter 21. At every cycle a single environment, stable or reversed, applies to all projects. Draw environments independently with reversal probability $s$. A project earns weight equal to its conditional probability of teaching the exact rule. Treat these weights as known to the allocator, as if each policy had many independent evaluations. There is no additional sampling of binary evaluation results in this model.

Let $a<1$ and $b>1$ be the weight of reuse relative to inheritance in the stable and reversed environments. From the [validation sample](validation_results.csv), using the underlying counts out of 32,768 rather than rounded proportions,

$$
a=\frac{6847}{7213},\qquad b=\frac{5670}{4359}.
$$

With $i$ reuse projects among $N$ let $x=i/N$. In environment $r\in\{a,b\}$ each of $N$ successor slots independently selects reuse with probability

$$
f_r(x)=\frac{rx}{1+(r-1)x}.
$$

The count chain has transition probabilities

$$
P_{ij}=(1-s)\operatorname{BinPMF}(j;N,f_a(x))
+s\operatorname{BinPMF}(j;N,f_b(x)).
$$

The mixture is outside the binomial because the environment is common. Drawing a separate environment for every child gives a different variance. The policy itself is inherited perfectly. No immigration, rediscovery or policy switching occurs. Thus both boundary counts are absorbing. From every interior state both boundaries have positive one-step probability. Finitely many states imply a uniformly positive chance of absorption each step and finite expected absorption time.

## 2. Three distinct comparisons

**Long-run log growth.** In the deterministic large-population model the expected log ratio changes by $(1-s)\log a+s\log b$. It vanishes at $s_{\log}=-\log a/\log(b/a)\approx16.53\%$.

**One-cycle share growth.** For a current interior frequency $x$, expand the conditional change in mean share.

$$
E[X_{t+1}-X_t\mid X_t=x]=w(x)[s-h(x)],
$$

$$
w(x)=\frac{x(1-x)(b-a)}{[1+(a-1)x][1+(b-1)x]},
\qquad h(x)=\frac{1-a}{b-a}[1+(b-1)x].
$$

The positive factor $w$ leaves the sign to $s-h(x)$. The threshold rises linearly from 14.44% near zero to 18.78% near one. At intermediate reversal probabilities reuse can gain expected share when rare and lose expected share when common. This describes a conditional expectation. It does not imply permanent coexistence in a finite population.

The endpoint values agree with the two allocation boundaries in Chapter 21. To see why, differentiate the pooled log payoff $G(x)=(1-s)\log[1+(a-1)x]+s\log[1+(b-1)x]$. Then $x(1-x)G'(x)$ equals the conditional change above. An organization that deliberately restores a fixed mix can exploit the interior maximum. A finite population without that intervention eventually reaches a boundary.

**Fixation relative to neutrality.** Write $u_i(s)$ for the probability of reaching $N$ before zero. With equal weights the frequency is a bounded martingale, so $u_i=i/N$. In the selected chain the appropriate comparison depends on the entire path until absorption.

## 3. A formula for the fixation threshold

Let $Q$ be the interior transition matrix. The matrix $V=(I-Q)^{-1}=\sum_{k\ge0}Q^k$ records expected visits to interior states before absorption, including the initial state. Summing conditional share changes until absorption yields

$$
u_i(s)-\frac iN=\sum_{j=1}^{N-1}V_{ij}(s)w(j/N)[s-h(j/N)].
$$

The final share is either zero or one, hence its expectation is $u_i$. Finite expected absorption time justifies interchanging expectation and summation.

**Proposition.** For every interior starting count there is exactly one $s_i$ at which $u_i(s_i)=i/N$. It satisfies

$$
s_i=\frac{\sum_j V_{ij}(s_i)w(j/N)h(j/N)}
{\sum_j V_{ij}(s_i)w(j/N)}.
$$

Thus the break-even point is a weighted average of the local thresholds at the states actually visited. The weights themselves depend on the crossing.

**Proof.** The identity gives opposite signs at $s=0$ and $s=1$. The inverse matrix is continuous throughout the interval. Couple two chains by common uniform draws for the environment and the slots. Increasing $s$ can only change stable cycles to reversed ones, and $f_b(x)>f_a(x)$ in the interior. Both maps increase with $x$. The higher-$s$ chain therefore stays weakly above the other. With positive probability the first environment differs and all slot uniforms fall between $f_a(x)$ and $f_b(x)$, sending the chains immediately to opposite boundaries. This proves strict monotonicity, hence uniqueness. Rearrange the identity at the root to obtain the formula.

In particular $h(1/N)\le s_i\le h(1-1/N)$. When $N=2$ there is only one interior state so $s_1=h(1/2)$. These statements do not require an asymptotic diffusion approximation.

## 4. A numerical counterexample to a single threshold

The table compares the reversal frequency needed to reach neutral fixation odds from three starting positions. The last column gives fixation from a single reuse project at 20% reversal probability.

| Slots | One reuse project | Half reuse | All but one reuse | Single-project fixation at 20% |
|---:|---:|---:|---:|---:|
| 4 | 16.14% | 16.58% | 17.01% | 25.93% |
| 8 | 15.97% | 16.57% | 17.16% | 13.65% |
| 16 | 15.90% | 16.57% | 17.22% | 7.53% |
| 32 | 15.86% | 16.57% | 17.26% | 4.51% |
| 64 | 15.83% | 16.56% | 17.28% | 3.07% |
| 128 | 15.81% | 16.56% | 17.29% | 2.44% |

With $N=32,s=0.16$, reuse has **negative** asymptotic log growth. One reuse project nevertheless fixes with probability 3.168%, slightly above 3.125%. Starting from half the population gives 48.67%, below 50%. At $s=0.17$, log growth is positive, yet 31 reuse projects fix with probability 96.802%, just below their neutral benchmark of 96.875%. These small differences demonstrate mathematical distinctions conditional on the estimated weights. They are too small to interpret as robust empirical rankings without propagating estimation uncertainty.

At $s=0.20$ the expected time to either boundary is 8.68 cycles from a single reuse project and 40.18 cycles from an even split. These are unconditional stopping times, not waiting times conditional on success.

## 5. Verification and limitations

The solver computes $u$ and expected absorption time $\tau$ from $(I-Q)u=P_{\mathrm{interior},N}$ and $(I-Q)\tau=\mathbf1$, then bisects the monotone fixation probability. It checks both recursions, neutral fixation, relabeling symmetry, a rational two-project calculation and the independent expected-visit expression at every reported crossing.

~~~sh
python -B research/fixation.py
python -B research/fixation.py --write
~~~

The probabilities use numerical linear algebra with fixed estimated weights. They do not incorporate uncertainty in the Boolean experiments. A real allocator may observe a handful of noisy outcomes, allow failed strategies to reappear, or cap the number of slots per team. In particular, if every project is judged on just one trial, a generation with no successes needs an explicit fallback rule. That rule affects selection and cannot be inferred from mean success rates alone.

[Research notes](README.md) · [Previous](21-shared-shocks.md) · [Next](23-noisy-funding.md)
