# 8. Which transmission networks preserve accumulated gains?

## Looking backward from a stable population

Take the primitive opportunity matrix $M$ from Chapter 3 with stable frequencies $v$. Define a row-stochastic backward transition matrix

$$
P_{ji}=\frac{M_{ji}v_i}{\rho v_j}.
$$

Given current type $j$, this is the probability that its parent had type $i$. On each edge let $A'=c_{ji}A+G_{ji}$ with $0\le c_{ji}\le1$ and conditional mean increment $d_{ji}$. Within a parental type, allocation and destination must be independent of unobserved ability. The vector of conditional mean abilities follows

$$
m_{t+1}=R m_t+b,\qquad R_{ji}=P_{ji}c_{ji},\qquad b_j=\sum_i P_{ji}d_{ji}.
$$

Each row sum of $R$ is at most one. Treat missing probability as absorption into a state with no memory. This is a device for calculating mean retention. The actual process can lose a fraction of memory at every step.

## One lossy channel can change the asymptotic rate

**Proposition.** If any positive-probability edge has $c_{ji}<1$, then $\rho(R)<1$. For finite constant increments, all type means converge to $(I-R)^{-1}b$. With full retention on all active edges, the long-run rate vector is $\mathbf1\pi^\top b$ with $\pi_i=\ell_i v_i$.

**Proof.** Since $P$ is irreducible, each starting point can reach a lossy edge by a positive-probability path. Stop at the first such edge. Let $\epsilon_j>0$ be the product of transition probabilities along the chosen path from $j$ times the final edge's loss fraction. Let $n$ be the maximum path length and $\epsilon=\min_j\epsilon_j$. Then $\|R^n\|_\infty\le1-\epsilon$, so

$$
\|R^t\|_\infty\le(1-\epsilon)^{\lfloor t/n\rfloor},\quad
\|(I-R)^{-1}\|_\infty\le n/\epsilon.
$$

This bounds the absolute steady-state entries by $n\|b\|_\infty/\epsilon$. With full retention $R=P$ and $P^t\to\mathbf1\pi^\top$. Divide $m_t=P^tm_0+\sum_{k<t}P^kb$ by $t$ and take the limit to recover the edge-weight formula of Chapter 3.

**Closed classes.** A permanent archive can break irreducibility. Partition the backward graph into closed communicating classes. A lossy class has zero asymptotic rate. A lossless class has rate equal to its stationary mean increment, using time averages for periodic classes. If $T$ is the transient block of $R$, $U$ maps closed-class values into transient rows and $g_C$ lists closed-class rates, transient rates equal $(I-T)^{-1}Ug_C$. Expand the recursion and sum the geometric series using $\rho(T)<1$. This extension starts with a given backward process. The formula for $P$ cannot divide by a zero population share.

## Small losses and long transients

Let $c_{ji}=1-\varepsilon h_{ji}$ with bounded nonnegative $h$ positive on at least one active edge. Write $R_\varepsilon=P-\varepsilon D$, where $D_{ji}=P_{ji}h_{ji}$. Let $\bar h=\pi^\top D\mathbf1>0$ and $\bar g=\pi^\top b$. Keep other parameters fixed. Differentiating the simple dominant eigenvalue gives

$$
\rho(R_\varepsilon)=1-\varepsilon\bar h+O(\varepsilon^2).
$$

Split the inverse into the dominant projection and the remaining spectrum, which stays separated from one.

$$
m_\infty(\varepsilon)=\frac{\bar g}{\varepsilon\bar h}\mathbf1+O(1).
$$

Ancestry-weighted loss determines the scale of saturation. Weighting losses by current frequencies alone can mislead. If $\bar g=0$, the leading divergent term disappears. If the network changes with losses or several modes approach one together, the error estimate needs revisiting.

For fixed $\tau>0$, take $t=\lfloor\tau/\varepsilon\rfloor$ and bounded initial means. Summing the dominant geometric series with a bounded remainder yields

$$
\lim_{\varepsilon\downarrow0}\varepsilon m_t
=\frac{\bar g}{\bar h}(1-e^{-\tau\bar h})\mathbf1.
$$

The same curve describes early near-linear progress, intermediate curvature and eventual saturation. Runs much shorter than $1/(\varepsilon\bar h)$ have limited power to distinguish these regimes. Interruption and recovery tests can expose losses earlier.

## Which link should be repaired?

For $\rho(R)<1$, let $N=(I-R)^{-1}$ and $J=v^\top Nb$. Vary only retention on one edge, keeping increments, opportunities and frequencies fixed.

$$
\frac{\partial J}{\partial c_{ji}}
=(v^\top N)_j\, P_{ji}\,(Nb)_i.
$$

Differentiate $(I-R)m=b$ to obtain $(I-R)dm=dR\,m$. The factors measure cumulative weight passing through the destination, conditional probability of the channel and mean ability available from the source. Divide by marginal cost to rank small repairs. Preserving harmful history can lower performance. Changes to funding or innovation require additional derivatives.

## A minimal identification experiment

Make two copies of a parent and add a separately verified revision to one. Randomly assign identical successor training procedures, disable further innovation and measure the difference in parental ability $\Delta A$ and successor ability $\Delta A'$. With fixed transition types, unchanged increments and $\Delta A\ne0$, the ratio $\Delta A'/\Delta A$ identifies $c_{ji}$. If the revision changes destination type, conditioning on that outcome can bias estimates. Randomize channels directly and report the overall treatment effect. Vary revision size and origin to check proportionality. Persistent amplification, nonlinearity or complementarity between channels challenges this scalar retention model.

---

[Research notes](README.md) · [Previous](07-population.md) · [Next](09-feedback.md)
