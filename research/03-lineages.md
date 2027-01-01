# 3. How much improvement survives along a lineage?

Sample a project in round $T$ and trace its ancestors. How much transferable ability did they add per round?

## A transmission matrix with gains

Columns index parents and rows index successors. Write $M_{ji}=w_i Q_{ji}$, where $Q$ is column-stochastic and $w_i>0$ measures relative opportunities. Each transition carries an increment $G_{ji}$ in ability. Reevaluate both versions on a common target distribution so that their differences can be added.

Assume full inheritance of accumulated ability. Conditional on current type, opportunities, transitions and the joint law of the next transition and gain are independent of earlier history and accumulated level. Otherwise expand the state or use the loss model below. Common rescaling each round cancels from normalized path weights. These are deterministic large-population results. In finite populations, a ratio of expectations can differ from the expected ratio.

Assume finite exponential moments near zero. For initial frequencies $x_0$, define

$$
K_{ji}(z)=M_{ji}E[e^{zG_{ji}}\mid i\to j],\qquad
Z_T(z)=\mathbf1^\top K(z)^T x_0.
$$

Here $T$ as a superscript denotes a matrix power and $\top$ denotes transpose. Expanding the product weights each path by its opportunities times the exponential moment of its total gain $L_T$. Thus

$$
E[e^{zL_T}]=Z_T(z)/Z_T(0),\qquad
E[L_T]=\partial_z\log Z_T(0).
$$

Derivatives at zero mean differentiating before evaluation. Assume $M$ is primitive, so some positive integer power is strictly positive. Let $\rho$ be its leading eigenvalue, with left and right eigenvectors $\ell,v$ normalized by $\mathbf1^\top v=\ell^\top v=1$. Then

$$
\boxed{\quad g=\lim_{T\to\infty}\frac{E[L_T]}T
=\left.\partial_z\log\rho(K(z))\right|_{0}
=\sum_{ji}\frac{\ell_jM_{ji}v_i}{\rho}\,E[G_{ji}].\quad}
$$

**Proof.** The simple leading eigenvalue stays isolated near zero. Its smooth spectral projection gives $Z_T(z)=\rho(z)^T[c(z)+O(\eta^T)]$ with $c(0)>0$ and $0<\eta<1$. On a smaller neighborhood the derivative of the remainder also decays exponentially. Differentiate the logarithm and divide by $T$. Differentiating $Kv=\rho v$ and multiplying by $\ell^\top$ cancels the terms involving $v'$, leaving $\rho'=\ell^\top K'v$. The edge weights sum to one, so $g$ lies between the smallest and largest mean increments.

Current frequencies are $v_i$. Interior positions on a long ancestral path have weights $\ell_i v_i$, obtained by summing over $j$. Equivalently, the backward transition $P(i\mid j)=M_{ji}v_i/(\rho v_j)$ has stationary distribution $\ell_i v_i$. A rare method can occur frequently in the ancestry of future projects.

## A cycle test

If ability depends only on type, $G_{ji}=A_j-A_i$. Each path telescopes to a bounded endpoint difference. Equivalently $K(z)=D(z)MD(z)^{-1}$ with $D_{ii}=e^{zA_i}$. Similar matrices have identical spectra, so $g=0$. The frozen methods in Chapter 2 satisfy this condition.

More generally, let $d_{ji}=E[G_{ji}]$. The flow $f_{ji}=\ell_jM_{ji}v_i/\rho$ has equal inflow and outflow at every node. Follow positive edges until a vertex repeats. Subtract the minimum flow on the resulting cycle, removing at least one edge, and repeat. This cycle decomposition gives

$$
\min_C\frac{\sum_{e\in C}d_e}{|C|}\le g\le
\max_C\frac{\sum_{e\in C}d_e}{|C|}.
$$

Positive growth requires a positive cycle. Its existence alone is insufficient. If every directed cycle sums to zero, any two paths from a fixed origin to a given vertex have equal sums because we can append the same return path. Thus $d_{ji}=A_j-A_i$.

When a procedure returns to a previous behavioral category, does blind performance return too? If it does not, the category may omit accumulated tools, knowledge or external memory. A positive cycle alone cannot identify who produced those gains.

## An exact reversal

Set $q=0.8,u=0.2$ in Chapter 1. Suppose user parents lose one unit per round while nonusers gain one. For example, a procedure rewarded for short-term output might discard negative results. These gains are hypothetical.

Let $a=rq,b=u,c=r(1-q),d=1-u$. The quadratic characteristic equation and the first diagonal entry of the dominant projection $(M-\rho_2 I)/(\rho-\rho_2)$, with second eigenvalue $\rho_2$, give

$$
\rho=\frac{a+d+\sqrt{(a-d)^2+4bc}}2,\qquad
\ell_1v_1=\frac12\left(1+\frac{a-d}{\sqrt{(a-d)^2+4bc}}\right).
$$

Consequently

$$
g=1-2\ell_1v_1=\frac{1-u-rq}{\sqrt{(rq-1+u)^2+4ur(1-q)}}.
$$

| $r$ | User share | Ancestral weight | Gain per round |
|---:|---:|---:|---:|
| 0.5 | 31.01% | 9.18% | 0.8165 |
| 1 | 50% | 50% | 0 |
| 2 | 68.99% | 90.82% | −0.8165 |

Funding increases adoption while reducing accumulated gains. The reversal point $r=(1-u)/q$ depends on symmetric gains and losses. With user loss $L>0$ and nonuser gain $H>0$, growth requires $\ell_1v_1<H/(H+L)$.

## Incentives across generations

Let $M_{ji}(\lambda)=Q_{ji}e^{\lambda S_i}$ with fixed transition and gain laws. For a path with $U_T=\sum_{t<T}S_{i_t}$, the relative weight is multiplied by $e^{\lambda U_T}$. Differentiating the finite sum gives

$$
\partial_\lambda \frac{E_\lambda L_T}{T}
=\frac{\operatorname{Cov}_\lambda(U_T,L_T)}T.
$$

The covariance includes cross-period terms. A single leaderboard cannot identify its sign. If $L_T=kU_T+b_T$ with $k>0$ and common $b_T$, the derivative is $k\operatorname{Var}_\lambda(U_T)/T\ge0$. Changes in training or transition probabilities require additional terms.

## Loss, ceilings and calendar time

**Loss.** Let $A'=c_{ji}A+G_{ji}$. Write $x$ for unnormalized counts and $y$ for total ability by type. With $C_{ji}=M_{ji}c_{ji}$ and $B_{ji}=M_{ji}d_{ji}$, conditional independence gives

$$
x'=Mx,\qquad y'=Cy+Bx.
$$

If $x_0=v$, then $m_t=y_t/\rho^t$ satisfies $m_{t+1}=Cm_t/\rho+Bv/\rho$. For $\rho(C)<\rho$ the limit is $(\rho I-C)^{-1}Bv$. This holds when $0\le c_{ji}\le1$ and at least one active edge loses ability, by strict spectral monotonicity for an irreducible upper matrix. Full retention recovers additive accumulation. A common multiplier above one gives exponential growth for positive initial ability and nonnegative gains, an additional assumption.

**Ceilings.** A success rate in $[0,1]$ gives $|L_T|\le1$, so its long-run linear speed must vanish. Report finite-window gains, cost to reach a target or difficulty calibrated with anchor tasks. The reversal example uses unbounded model units.

**Calendar time.** Write verified output per unit time as $V_t=C_t E_t/D_t$ for independently defined positive resource flow, efficiency and difficulty. Then $\Delta\log V=\Delta\log C+\Delta\log E-\Delta\log D$. With fixed resources, 5% efficiency growth and 8% difficulty growth, output per unit time falls by 2.78%. Relating $g$ to efficiency requires another model. Defining difficulty as the residual would remove independent predictive content.

---

[Research notes](README.md) · [Previous](02-selection.md) · [Next](04-experiment.md)
