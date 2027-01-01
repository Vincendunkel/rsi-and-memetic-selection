# 7. When surviving lineages improve, does the population follow?

Suppose one strategy competes with a background population. Write $a=rq>1$ with $0<q<1$ and $p_0>0$. Initially exclude rediscovery. Measure ability relative to a fixed background of zero. Users start with mean ability $A_0$. Each retained successor adds $g$ on average. Loss resets ability to zero. Within each type, opportunities and retention are independent of ability.

## Population growth with no rediscovery

Mean ability is $\bar A_t=p_t(A_0+tg)$. Exponential convergence in Chapter 1 gives

$$
\lim_{t\to\infty}\frac{\bar A_t-\bar A_0}t
=\lim_{t\to\infty}(\bar A_{t+1}-\bar A_t)=p_*g.
$$

The second limit uses $t(p_{t+1}-p_t)\to0$. If there is a common underlying trend, interpret these as excess gains relative to it. Preserving results after losing the procedure generally changes this equation.

| Incentive ratio $z$ from Chapter 6 | Stable share | Lineage gain per round | Population gain per round |
|---:|---:|---:|---:|
| 2 | 45.27% | 0.50 | 0.2263 |
| 5 | 50.13% | 1.40 | 0.7018 |
| 20 | 30.17% | 1.85 | 0.5582 |

For $\mu>0,G>\delta$, the population growth rate vanishes at the threshold for positive gains, becomes positive above it, then tends to zero at infinite incentives. A finite interior maximum exists even when additional effort never harms individual ability. At an interior optimum,

$$
-\frac{d\log p_*}{d\log z}=\frac{d\log g}{d\log z}.
$$

The proportional gain in lineage performance offsets the proportional loss of adoption. This argument establishes neither uniqueness nor a welfare optimum.

## Rediscovery can change the limit

A background successor now independently discovers the procedure with probability $u>0$ but starts with an empty archive and zero ability. Start at the stable share $p$ and let $D=1+(r-1)p$. Among users, the fraction who inherited the procedure continuously is

$$
\alpha=\frac{rqp}{Dp}=\frac{a}{D}
=1-\frac{u(1-p)}{Dp}<1.
$$

The last equality uses stationarity. For mean user ability $m_t$,

$$
m_{t+1}=\alpha(m_t+g),\qquad
m_t=\alpha^t m_0+\frac{\alpha g}{1-\alpha}(1-\alpha^t).
$$

**For every fixed positive rediscovery rate in this model, long-run population gain per round is zero.** Continuous lineages may improve each round, yet the number of consecutive retained transitions behind a random user has a limiting geometric tail with mean $\alpha/(1-\alpha)$. Sampling only surviving lineages misses the new users who start from zero.

The order of limits matters. Start each value of $u$ at its own stable share and set $m_0=0$. As $u\downarrow0$, $p(u)\to p_*(0)>0$ and $\alpha\to1$. Thus

$$
\lim_{u\downarrow0}\lim_{t\to\infty}\frac{\bar A_t(u)}t=0,\qquad
\lim_{t\to\infty}\lim_{u\downarrow0}\frac{\bar A_t(u)}t=p_*(0)g.
$$

For small $u$, $1/(1-\alpha)\sim a p_*(0)/[u(1-p_*(0))]$. With $r=2,q=0.9,u=0.01,g=1$, adoption is 80.25%, continuous retention among users is 99.86%, and the geometric waiting time is about 732 rounds. The exact exponential decay time is $-1/\log\alpha$. Dozens of rounds can look nearly linear even as the long-run trajectory saturates.

For other positive starting shares, $\alpha_t=ap_t/[ap_t+u(1-p_t)]$ approaches $\alpha<1$. Eventually the contraction factor stays bounded below one. Subtract the limiting fixed point from the recursion to obtain a contraction with a vanishing disturbance, proving convergence.

## A shared archive

Let fraction $\omega$ of each user's gain enter a common stock that all projects can use next round. Normalize population size to one. Public knowledge follows $H_{t+1}=H_t+\omega p g$. Only the private increment $(1-\omega)g$ requires uninterrupted transmission.

$$
\bar A_t=H_t+p m_t,\qquad
m_{t+1}=\alpha[m_t+(1-\omega)g].
$$

At positive rediscovery and stable adoption, population gain per round tends to $\omega p g$. If instead the archive loses fraction $\nu\in(0,1]$ each round, $H_{t+1}=(1-\nu)H_t+\omega pg$. The public stock approaches $\omega pg/\nu$ and long-run growth again vanishes. This assumes additive, nonduplicated knowledge and no feedback into allocations. If sharing erodes the developer's advantage, recalculate $r$ as in Chapter 5.

**A discriminating experiment.** Compare a template alone, a template with inherited logs, and a public repository from which every new project starts. Fix the base model, training cost and evaluation distribution. Randomly interrupt selected lineages and compare immediate ability after restart and subsequent slopes. Little decline after restart challenges the zero-reset assumption. A one-time boost from the repository followed by stagnation challenges linear accumulation.

Chapter 3 allowed every transition to inherit the previous level. Here some transitions erase it. Identical adoption histories and funding allocations can therefore accompany continued growth or saturation.

---

[Research notes](README.md) · [Previous](06-thresholds.md) · [Next](08-memory.md)
