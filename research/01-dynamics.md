# 1. From one generation to long-run adoption

Each successor has one designated parent. A user of the method has $r>0$ opportunities to produce successors for every one available to a nonuser. Normalizing the total number of opportunities leaves the proportions unchanged. If a lab doubles its compute but still trains just one successor, the compute ratio alone cannot tell us $r$.

## Three outcomes hidden in the original table

Start with the large-population model in [Section 4 of the essay](../README.md). Let $a=rq$ and $b=r-1$. For $a,p_0>0$, take reciprocals and iterate $1/p_{t+1}=(1/p_t+b)/a$.

$$
p_{t+1}=\frac{ap_t}{1+bp_t},\qquad
\frac1{p_t}=\frac{a^{-t}}{p_0}+b\sum_{k=1}^t a^{-k}.
$$

- If $a>1$, then $r>1$. Every positive initial share converges to $p_*=(rq-1)/(r-1)$ with local contraction factor $1/a$. A method that spreads when rare declines when it starts above equilibrium.
- If $a=1$ and $r>1$, then $p_t=p_0/(1+tbp_0)$. Slow decay can look like persistence in a short experiment.
- If $0<a<1$, the share decays exponentially except when $q=p_0=1$ and the population has no competitors. If $a=0$, adoption disappears in one round. If $r=q=1$, all shares are stationary. Zero remains zero throughout this model.

With $r=2$ and $p_0=0.2$, the original examples become

| Retention | Round 1 | Round 10 | Round 50 | Limit |
|---:|---:|---:|---:|---:|
| 50% | 16.67% | 6.67% | 1.82% | 0% |
| 60% | 20% | 20% | 20% | 20% |
| 90% | 30% | 79.33% | 80.00% | 80% |

In the middle row, selection offsets transmission losses exactly. If we know $r$ and observe an interior equilibrium, then $q=p_*+(1-p_*)/r$. The equilibrium alone admits many explanations. Even as $r$ grows without bound, the limiting share approaches $q$.

## Selection, rediscovery and peer contact

Let $u$ be the probability that a nonuser's successor discovers the method independently before peer contact. The corresponding probability $q$ for a user's successor includes possible rediscovery. Write $s$ for the opportunity-weighted parental share and $x$ for adoption before peer contact.

$$
D=1+(r-1)p,\quad s=\frac{rp}{D},\quad
x=u+(q-u)s.
$$

The one-round change splits into selection, loss and acquisition.

$$
x-p=\underbrace{\frac{p(1-p)(r-1)}D}_{s-p}
-\underbrace{s(1-q)}_{\text{loss}}
+\underbrace{(1-s)u}_{\text{gain}}.
$$

Consequently $\partial x/\partial\log r=s(1-s)(q-u)$. Even high retention can leave little scope for funding to change adoption if controls routinely reconstruct the method. A causal interpretation requires comparable backgrounds and randomized exposure. If copying succeeds with probability $c$ and failed copies rediscover with probability $u$, then $c=(q-u)/(1-u)$ for $q\ge u$ and $u<1$. The two adoption rates alone cannot validate the assumption about failed copies.

For $0<u,q<1$, equilibrium solves

$$
(r-1)p^2+(1+u-rq)p-u=0.
$$

The polynomial is negative at zero and positive at one, giving exactly one interior root. For convergence, order the types as users and nonusers. The count matrix $M=\left(\begin{smallmatrix}rq&u\\r(1-q)&1-u\end{smallmatrix}\right)$ is strictly positive. Normalized iterates converge to its dominant right eigenvector. If $q<u$, the second eigenvalue is negative and the approach alternates.

Now let each remaining nonuser consult a uniformly sampled peer with probability $\beta$, allowing self-sampling. A user always teaches the method successfully.

$$
p'=H(x)=x+\beta x(1-x),\quad 0\le\beta\le1.
$$

The essay's constant adoption probability $h$ can represent an external source. In a closed population with $u=0$, the factor for growth when rare is $(1+\beta)rq$. For $r\ge1,q>0$, the map $F$ is increasing and concave. Except in the linear case, $F(p)/p$ strictly decreases because $F(0)=0$. A factor above one gives a unique positive equilibrium attracting every positive initial share. Otherwise adoption vanishes. For $r=1,\beta=0$, use $p'=qp$ directly.

## A method that fails when rare

Suppose adoption requires two independent demonstrations. Take $r=1,u=0$, sample twice with replacement and let nonusers adopt with probability $\beta x^2$.

$$
F(p)=qp+\beta q^2p^2(1-qp),\quad
\frac{F(p)}p=q[1+\beta x(1-x)],\quad x=qp.
$$

For $0<q<1,0<\beta\le1$ and $q(1+\beta/4)>1$, the positive equilibria are

$$
p_\pm=\frac{1\pm\sqrt{1-4(1-q)/(\beta q)}}{2q}.
$$

The condition implies $q>1/2$, and $F(1)<1$, so both roots lie in the interval. The map is increasing. The sign of $F(p)-p$ shows that shares below $p_-$ vanish and those above it approach $p_+$. At equality the roots merge and attract from above. With $q=0.9,\beta=1$, the threshold is 14.15% and the high equilibrium is 96.96%. Initial shares of 10% and 20% lead to opposite outcomes. Randomizing the initial density of demonstrators while holding contact counts fixed would test this prediction.

## Finite populations and changing conditions

**Sampling.** With $N$ independent draws per round, let $K_{t+1}\mid K_t=i$ follow $\mathrm{Bin}(N,F(i/N))$. In the original model with $q<1$, the chance of losing all users in one round is at least $(1-q)^N$. Eventual extinction has probability one, though the wait can be long. For the transition submatrix $Q$ on positive counts, survival through round $T$ has probability $e_i^\top Q^T\mathbf1$. Expected extinction times are $(I-Q)^{-1}\mathbf1$. Fixed quotas per parent require a different sampling model.

**Fluctuations.** Let $a_t=r_tq_t>0,r_t\ge1$. The linear growth exponent near zero is $\lim_T T^{-1}\sum_{t<T}\log a_t$ when it exists. A negative value implies extinction because $p_T\le p_0\prod_{t<T}a_t$. With $r=2$ and retention alternating between 0.9 and 0.2, the average multiplier is 1.1 but the two-round product is 0.72. A positive exponent alone does not imply a constant equilibrium.

For background see [Feldman and Cavalli-Sforza on cultural transmission](https://doi.org/10.1080/03014467500000791). The contact rules and parameter values here are illustrative.

---

[Research notes](README.md) · [Next](02-selection.md)
