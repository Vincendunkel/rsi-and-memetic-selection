# 6. How much recursive effort will competition favor?

Let $x\ge0$ measure standardized effort spent revising the research procedure each round. Treat effort as an observable trait. No assumption about an agent's desire to improve is required.

## Linking opportunities, transmission and gains

Let returns diminish as $f(x)=1-e^{-x}$. Funders reward visible returns with intensity $\lambda\ge0$. Developers capture benefits on scale $B>0$. Write

$$
r(x)=e^{\lambda B f(x)-cx},\quad
q(x)=e^{-\mu x},\quad
g(x)=G f(x)-\delta.
$$

Here $c>0$ is effort cost in log opportunities, $\mu\ge0$ measures additional transmission loss due to complexity, $G>0$ bounds gross gains and $0<\delta<G$ is loss per round. The increment $g$ applies to lineages that retain the strategy. A lost strategy returns to the background $x=0$ without automatically transferring its accumulated ability. Visible benefits and real gains can differ. Skipping experiments looks efficient even if some deserve another attempt. Use this model over windows with a stable scale for gains.

Assume strategies can disappear into the background but cannot transform into one another. With $h=c+\mu$, log retained opportunities are

$$
F(x)=\log[r(x)q(x)]=\lambda B(1-e^{-x})-hx.
$$

For two positive strategies present initially, the common normalization cancels.

$$
\frac{p_t(x)}{p_t(y)}=\frac{p_0(x)}{p_0(y)}e^{t[F(x)-F(y)]}.
$$

For a finite set, the largest $F$ wins among retained positive strategies, subject to competition with the background. A continuous optimum describes available variation. An absent strategy cannot appear through selection alone. If the initial density assigns positive mass to every neighborhood of a unique positive optimum, the relative mass outside any such neighborhood decays exponentially. Continuity and the negative tail of $F$ ensure a strict gap from the maximum outside that neighborhood.

## Two thresholds

From $F'(x)=\lambda B e^{-x}-h$ and concavity,

$$
x_*=\begin{cases}
0,&\lambda B\le h,\\
\log(\lambda B/h),&\lambda B>h.
\end{cases}
$$

For a positive optimum, set $z=\lambda B/h>1$. Then $F(x_*)=h[z-1-\log z]>0$, allowing invasion from rarity. Realized gains along the retained lineage are

$$
g(x_*)=G(1-1/z)-\delta\quad(z>1).
$$

Write $\epsilon=\delta/G$.

| Region | Selection | Ability along a retained lineage |
|---|---|---|
| $z\le1$ | No advantage to positive effort | Loss dominates |
| $1<z<1/(1-\epsilon)$ | Positive effort can invade | Net decline |
| $z=1/(1-\epsilon)$ | Positive effort can invade | Gains offset loss |
| $z>1/(1-\epsilon)$ | Positive effort can invade | Net growth |

The intermediate interval has width $\frac{h}{B}\frac{\delta}{G-\delta}$ on the incentive axis. If $\delta\ge G$, no finite effort gives positive growth. At $\delta=0$ the thresholds coincide. Setting $\mu=0$ removes extra transmission loss while retaining direct cost.

Take $c=0.6,\mu=0.4,B=1,G=3,\delta=1$. The thresholds are 1 and 1.5. At $\lambda=1.2$, effort is about 0.1823 and the retained opportunity multiplier is 1.0178, yet ability falls by 0.5 per round. At $\lambda=2$, effort is about 0.6931 and ability rises by 0.5. In the first case, doing nothing would have lost a full unit. **Beating a control and improving on the previous generation are different outcomes.**

## What happens to adoption?

With just the optimal positive strategy and the background, and no rediscovery, Chapter 1 gives

$$
p_*=\frac{e^{F(x_*)}-1}{e^{F(x_*)+\mu x_*}-1}.
$$

For $\mu>0$ and $z=1+\eta$ near the boundary, $F(x_*)=h\eta^2/2+O(\eta^3)$ and $\mu x_*=\mu\eta+O(\eta^2)$. Hence $p_*\sim h\eta/(2\mu)$. At the other extreme, $p_*\sim z^{-\mu}\to0$ while $g(x_*)\to G-\delta>0$. Continuity gives at least one interior peak in adoption. Stronger rewards favor more complex strategies that are harder to transmit. A positive floor on copying probability changes this limit.

At $z=2,5,20$, equilibrium shares are about 45%, 50% and 30%. Retained lineages gain 0.5, 1.4 and 1.85 respectively. Falling adoption can accompany faster improvement. When $\mu=0$, an invading strategy reaches fixation and the peak disappears.

## Which conclusions generalize?

Let $F_\lambda(x)=\lambda b(x)-k(x)$, with strictly increasing, strictly concave $b$ and increasing convex $k$. Assume differentiability, zero values at zero, $b'(x)>0,k'(0)>0$ and $k'(x)/b'(x)\to\infty$. Suppose a strictly increasing net gain $g$ crosses zero at $x_c>0$. The first-order condition gives

$$
\lambda_{\rm invest}=\frac{k'(0)}{b'(0)},\qquad
\lambda_{\rm gain}=\frac{k'(x_c)}{b'(x_c)}>\lambda_{\rm invest}.
$$

The two thresholds therefore survive changes in functional form. Declining adoption at high effort requires additional transmission assumptions.

If returns to effort eventually turn negative, excessive rewards can also reverse real growth. Set $g(x)=G(1-e^{-x})-\delta-\gamma x$ with $\gamma>0$. When $G>\gamma$ and $G-\gamma-\delta-\gamma\log(G/\gamma)>0$, the maximum is positive while both ends are negative. Strict concavity gives two positive roots. Growth occurs only between them.

## Can a short experiment detect the thresholds?

Near $z=1+\eta$, retained opportunities take about $2\log2/(h\eta^2)$ rounds to double. For $z=1.2,h=1$, the exact expression $\log2/F(x_*)$ gives 39.2 rounds. This applies to unnormalized retained counts or sufficiently rare shares far below equilibrium.

First randomize effort levels and estimate $r(x),q(x),g(x)$ separately. Then allow competition in fresh groups and compare predicted rankings, shares and blind gains with observations. Estimate thresholds on training groups and test them on held-out groups. Drop the peak prediction if complexity leaves retention unchanged. Strong frequency dependence calls for a different model.

---

[Research notes](README.md) · [Previous](05-investment.md) · [Next](07-population.md)
