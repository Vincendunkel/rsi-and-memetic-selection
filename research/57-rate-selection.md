# 57. Can selection change how faithfully institutions copy a rule?

At 20% turnover, an institution that halves its rate of switching rules from 100 to 50 per million starts can grow on **all three stationary branches** of the previous model. On one branch most groups coordinate. On another almost none do. The same pressure for fidelity can preserve different conventions.

[Calculation](rate_selection.py) · [Growth and cost thresholds](rate_selection_results.csv)

## Two things travel together

A project passes on an assignment rule (coordinated C or independent I) and a policy for copying it. Descendants inherit the policy exactly. Each descendant switches the assignment rule with the probability specified by that policy. The policy has no direct effect on project duration or success. There is no exchange of policies between lineages.

Freeze a stationary resident of [Chapter 55](55-institution-mutation.md) with switching probability $\mu>0$, completion share $y$ for C and start share $x=\mu+(1-2\mu)y$. Keep full renewal at handoff. Write $c=(1-h\theta)U_C$, $i=U_I$, $\theta=0.05-0.03y$ and $\bar q=xc+(1-x)i$. Each unit of starts eventually produces $\bar q$ completions. At stationarity each completion therefore funds $1/\bar q$ starts under the [slot allocation rule](48-project-turnover.md).

For a rare policy with switching probability $\nu$, the lifetime matrix mapping starts to descendant starts is

$$
K_\nu=M_\nu D/\bar q,\qquad
M_\nu=\begin{pmatrix}1-\nu&\nu\\ \nu&1-\nu\end{pmatrix},
\qquad D=\operatorname{diag}(c,i).
$$

The resident vector $(x,1-x)^\top$ is a positive fixed vector of $K_\mu$. Its largest eigenvalue is one. In the linearization, a change in the common procedure stock multiplies the already rare entrant mass, so the entrant block uses resident values throughout.

## A reduction principle

**If $c\ne i$, every $0<\nu<\mu$ grows when rare and every $\mu<\nu\le1/2$ declines.** This is a two-rule instance of the evolutionary reduction principle for modifiers of transmission.

To prove it, conjugate the numerator by $D^{1/2}$. The resulting symmetric matrix is

$$
D^{1/2}M_\nu D^{1/2}=D-\nu vv^\top,\qquad v=(\sqrt c,-\sqrt i)^\top.
$$

Increasing $\nu$ lowers every unit vector's quadratic form by the increment times its squared projection on $v$ (using the unnormalized dot product). For equality of the two maxima, a maximizing eigenvector at the higher rate must be orthogonal to $v$. It would then be an eigenvector of $D$ with both entries nonzero. This requires $c=i$. In that tie all policies are neutral and stationarity forces $x=y=1/2$. At zero switching the two backgrounds separate, so an entrant confined to the inferior rule cannot reach the superior one.

## The clock and the price of fidelity

Let $p_j(s)$ be the probability of finishing at age $s$ before handoff, including setup. For a calendar growth factor $b$, starts $s$ rounds earlier carry relative weight $b^{-s}$. Replace each diagonal entry in $D$ by $\sum_s p_j(s)b^{-s}$ and solve for spectral radius one. The radius decreases strictly with $b$ near one and equals the lifetime radius at one. Thus the growth tests agree in sign. The factors have different units.

If the entrant forfeits fraction $d$ of its successor opportunities, its lifetime radius becomes $(1-d)\rho(K_\nu)$. The largest affordable loss at neutrality is $1-1/\rho(K_\nu)$. Negative values in the table of results indicate a required subsidy.

For $h=0.2$, $\mu=0.0001$ and $\nu=0.00005$ the excess factors and break-even losses are in parts per million.

| Resident C completion share | Lifetime excess | Per-round excess | Affordable loss |
|---:|---:|---:|---:|
| 2.73% | 47.90 | 43.75 | 47.90 |
| 63.39% | 10.89 | 9.86 | 10.89 |
| 95.35% | 46.35 | 42.19 | 46.35 |

A copying check costing 20 opportunities per million reverses the result on the middle branch alone. The calculation sums 600 ages before setup. For $b\ge0.99$ the omitted discounted probability is bounded by $(0.9/0.99)^{600}/0.99$ over the sampled turnover rates.

The comparison holds the resident at its stationary state, even on an unstable branch. It cannot predict fixation, which branch a changing population follows, or whether reducing variation helps solve new tasks. The claim also depends on the policy staying linked to its descendants.

[Research notes](README.md) · [Previous](56-near-symmetry.md) · [Next](58-periodic-rates.md)
