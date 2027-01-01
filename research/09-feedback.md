# 9. Can recursive feedback offset transmission losses?

A fixed increment could come from regular updates by human engineers. What if a better editor also enables more verified improvements in the next round?

## Measure retention and innovation separately

Let $m_t\ge0$ measure effective editing ability relative to a frozen baseline across types. Keep type frequencies fixed as in Chapter 8. Let $R\ge0$ with $\rho(R)<1$ propagate old gains when new revisions are disabled. Current ability contributes $a^\top m_t$ to revision production. The vector $u$ distributes a unit of new improvement across successors. Both $a,u$ are nonnegative and nonzero. Here $u$ is a vector, distinct from the rediscovery probability in Chapter 1. Allow external updates $b\ge0$.

$$
m_{t+1}=Rm_t+u f(a^\top m_t)+b,\qquad N=(I-R)^{-1}.
$$

Feedback acts on aggregated ability. Applying a nonlinear function to each individual before averaging generally produces a different model. Fixed frequencies also exclude feedback from ability into allocations.

## How many direct improvements does a revision produce over its lifetime?

Take $f(y)=\kappa y$ with $\kappa\ge0$ and $b=0$. Inject one unit $u$ and temporarily prevent its offspring from generating descendants. After $k$ steps the original revision contributes $R^ku$. Its total direct production is

$$
\boxed{\mathcal R=\kappa a^\top (I-R)^{-1}u
=\kappa\sum_{k\ge0}a^\top R^k u.}
$$

This dimensionless measure uses additive units of effective improvement. Scaling $\kappa$ and inversely scaling $a$ leaves it unchanged. Fix the measurement scale or estimate the product. Even a productive revision has no feedback path when $a^\top Nu=0$.

**Threshold theorem.** For $L=R+\kappa ua^\top$, the spectral radius $\rho(L)$ lies above, at or below one exactly as $\mathcal R$ does.

**Proof.** For real $s\ge1$, the matrix determinant lemma gives

$$
\det(sI-L)=\det(sI-R)[1-\kappa a^\top(sI-R)^{-1}u].
$$

The subtracted quantity is $\kappa\sum_{k\ge0}a^\top R^ku/s^{k+1}$. When nonzero it decreases strictly to zero. Its value at one is $\mathcal R$. The spectral radius of a nonnegative matrix is a real nonnegative eigenvalue, proving all three cases. Growth above threshold requires an initial condition reaching the expanding direction. For primitive $L$, every nonzero nonnegative initial condition does so. Criticality alone does not establish acceleration.

Below threshold with constant external input, solving for the fixed point gives

$$
m_* = Nb+\frac{\kappa Nu\,a^\top Nb}{1-\mathcal R}.
$$

External help can be greatly amplified near criticality even though performance eventually decays after withdrawal. An impressive growth phase need not be self-sustaining.

## Saturation above threshold

Let $b=0,f(y)=\kappa y/(1+y/K)$ with $K>0$ representing a bottleneck. The derivative at zero is still $\kappa$. For $H=a^\top Nu>0$, a fixed point satisfies $m=Nu f(y)$ and $y=H f(y)$. A positive feedback level exists only for $\mathcal R>1$ and is given by

$$
y_*=K(\mathcal R-1),\qquad m_*=\frac{Nu}{H}y_*
$$

For strictly positive $a,u$ and $\kappa>0$, write $T$ for the update map. One step makes any nonzero nonnegative initial state strictly positive. Above threshold, choose $0<l<1<h$ so $lm_*\le m_1\le hm_*$. Strict concavity of $f$ and monotonicity give $lm_*<T(lm_*)\le m_*$ and $m_*\le T(hm_*)<hm_*$. Monotone upper and lower trajectories converge to the unique positive fixed point. At or below threshold, bound the initial state by a sufficiently large $CNu$. Since $f(CH)<C$, the upper trajectory decreases to the only fixed point, zero. For $\kappa=0$, decay follows directly from $\rho(R)<1$.

Take $R=0.8,a=u=1,\kappa=0.3,K=10$. Both linear and saturating models have $\mathcal R=1.5$ and an early multiplier near 1.1. The linear trajectory is $1.1^tm_0$. The saturating trajectory converges to 5 for every positive start. Removing feedback and adding one external unit each round gives $m_{t+1}=0.8m_t+1$, which also converges to 5. **Equal plateaus can have different causes, and equal early growth rates can lead to different limits.**

## Several innovation channels

Let nonnegative $U$ distribute several revision types and $V^\top$ read out new production. For $L=R+UV^\top$, the reproduction matrix is $W=V^\top N U$. The spectral radii of $L$ and $W$ again lie on the same side of one, including equality. For $s_2>s_1\ge1$, the entries of $V^\top(s_2I-R)^{-1}U$ are bounded by the corresponding entries at $s_1$ times $s_1/s_2$, by the geometric expansion. A positive spectral radius therefore decreases strictly. Apply $\det(I-AB)=\det(I-BA)$ and the preceding argument.

For one channel and fixed $\kappa,a,u$,

$$
\frac{\partial\mathcal R}{\partial R_{ji}}
=\kappa(a^\top N)_j(Nu)_i.
$$

Preserving existing ability and enabling further innovation can rank the same repairs differently. Let $R=0.5I$, population shares $(0.9,0.1)$, external increments and injection vector both $(1,1)^\top$, and $a=(0.1,0.9)^\top$. Repairing the first self-loop has nine times the marginal effect on the static mean. Repairing the second has nine times the effect on feedback. These groups retain knowledge independently.

## Estimating feedback without double counting

1. Pair randomized revisions with frozen copies. Disable the entry of new changes into the next round and estimate $R$ from residual differences.
2. Let current versions propose changes. Test those revisions on independent common targets, then remove them from the original lineage before continuing to track the initial revision.
3. Normalize by the injected effective gain and sum directly induced gains across rounds. If $\|R\|_\infty\le r_0<1$, truncating to $k=0,\ldots,T-1$ leaves at most $\kappa\|a\|_1\|u\|_\infty r_0^T/(1-r_0)$. Without a tail constraint, the finite sum gives only a lower bound in the nonnegative model.
4. Vary injection size to test saturation and withdraw external updates at random to test persistence. Resample independent groups while preserving correlations across rounds. Harmful revisions, substitution or gains requiring combinations can invalidate the nonnegative linear interpretation.

The factor $rq$ describes growth of rare users in the simplest model. The quantity $\mathcal R$ measures direct improvements produced by a unit of existing improvement over its lifetime. The spectral radius $\rho(L)$ measures the linear per-round multiplier. Calendar-time acceleration requires separate evidence about duration, resources and task difficulty.

---

[Research notes](README.md) · [Previous](08-memory.md) · [Next](10-transmission.md)
