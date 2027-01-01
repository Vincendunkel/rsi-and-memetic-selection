# 14. Can funding spread a method and erase its history?

An auditor sees the same procedure in nine out of ten projects. Did the projects inherit the founder's convention, or would the funding rule have driven either starting population to the same behavior?

[Chapter 12](12-finite-memory.md) randomly chose eligible teachers. Here all teachers are eligible, and the funding rule explicitly favors one of the two variants. We randomize the founder independently of that rule. This lets us compare three quantities that a single adoption curve cannot separate.

## 1. Three measurements

Assign the founder either A or B with equal probability, and initialize every project to that variant. Each A project receives $r$ times the teaching opportunities of each B project. Assume $r\ge1$ and symmetric switching probability $0<e<1/2$. Use $r$ only for teaching slots. A project with more compute need not have more students.

Let $p_t^+$ and $p_t^-$ denote the expected shares of A under the two assignments. Write

$$
S_t=(p_t^++p_t^-)/2,\qquad D_t=p_t^+-p_t^-.
$$

- $S_t$ measures how common the funded variant is across equally weighted founder arms.
- $D_t$ measures how much changing the founder changes one random project's probability of using A. When $D_t\ge0$, the best possible founder prediction from that one project has accuracy $(1+D_t)/2$.
- $A_t$ is the best accuracy from observing the entire current population, with the funding rule known. It depends on the distributions of counts, not only their means.

All projects use some variant. A rise in $S_t$ is a shift toward A within the method family. No quality advantage is assumed.

## 2. An exact result for deterministic shares

In the large-population recursion, put $\lambda=1-2e$. Each founder arm follows

$$
p_{t+1}=F_r(p_t)=e+\lambda\frac{rp_t}{1-p_t+rp_t}.
$$

**Proposition.** For every fixed $t\ge2$, increasing $r$ above one strictly increases $S_t$ and strictly decreases $D_t$. At $t=1$ both statistics are independent of $r$.

**Proof for the share.** The map increases with $p$, and for interior $p$ its derivative with respect to $r$ is $\lambda p(1-p)/(1-p+rp)^2>0$. After the first step both arms lie strictly inside the interval. Induction gives the result for each arm.

**Proof for the contrast.** Order states as A and B. Before normalization the count matrix is

$$
M(r)=\begin{pmatrix}r(1-e)&e\\re&1-e\end{pmatrix}.
$$

Let $a_t(r),b_t(r)$ be the column sums of $M(r)^t$. Normalizing the two columns and subtracting their top entries gives

$$
D_t(r)=\frac{\det(M(r)^t)}{a_t(r)b_t(r)}
=\frac{(r\lambda)^t}{a_t(r)b_t(r)}.
$$

Interchanging A and B sends $M(r)$ to $rM(1/r)$, so $b_t(r)=r^t a_t(1/r)$. Expand $a_t(r)=\sum_i c_i r^i$. Each coefficient sums nonnegative path weights grouped by how many times the path has an A parent. For $t\ge2$ at least two coefficients are positive because both staying and switching have positive probability. Therefore

$$
D_t(r)=\frac{\lambda^t}{a_t(r)a_t(1/r)},\qquad
a_t(r)a_t(1/r)=\sum_i c_i^2+
2\sum_{i<j} c_i c_j\cosh((j-i)\log r).
$$

The denominator equals one at $r=1$ and increases strictly with $|\log r|$ thereafter. This proves the contrast result, including the symmetry $D_t(r)=D_t(1/r)$. For $t\ge2$, $r\to\infty$ gives $S_t\to1-e$ and $D_t\to0$.

This is a theorem about a random project. For any finite $r$ and finite $t$, the two deterministic shares remain distinct. An observer who could measure either limiting frequency with infinite precision would know the founder. A finite cohort requires a separate calculation.

## 3. Finite cohorts and the absolute-priority limit

With $N$ projects and $i$ current A users, sample each new project's parent independently in proportion to its teaching weight. Conditional on $i$, the next count has law $\mathrm{Bin}(N,F_r(i/N))$. Let $u_t,v_t$ be the count distributions starting from $N,0$. Expected shares use their first moments. In general $E[F_r(p)]\ne F_r(E[p])$. A coupling with the same uniform draws preserves the ordering of the counts in $r$ and in the initial condition. Thus mean adoption is nondecreasing in $r$ and $D_t\ge0$.

Exchangeability makes the count sufficient for an observer of the current variants alone. Hence

$$
A_t=\frac12+\frac14\sum_{j=0}^N |u_t(j)-v_t(j)|.
$$

**Absolute priority.** In the limit $r\to\infty$ at fixed $N$, the A parents collectively capture the entire teaching pool whenever at least one A exists. Define $H=\mathrm{Bin}(N,1-e)$ and $L=\mathrm{Bin}(N,e)$. The only distinct rows of the transition matrix are $H$ for positive counts and $L$ for zero. The initial difference is $u_1-v_1=H-L$. Propagating this signed measure through the two-row kernel multiplies it by $L(0)-H(0)=(1-e)^N-e^N=:k_N$. Therefore for $t\ge1$,

$$
u_t-v_t=k_N^{t-1}(H-L),\qquad D_t=\lambda k_N^{t-1},\qquad
A_t-\tfrac12=(A_1-\tfrac12)k_N^{t-1}.
$$

A larger cohort creates more opportunities for a switch into A. Absolute priority then amplifies that switch even when the founder used B. For every fixed $t\ge2$, $A_t\to1/2$ as $N\to\infty$ under absolute priority. At $N=1$ the funding rule has no effect, as expected.

## 4. A fixed-budget comparison

For $N=32,e=0.10,t=5$, direct iteration of the count distributions gives

| Relative A opportunities | Mean A share | Founder contrast $D_t$ | Best founder accuracy from all projects |
|---:|---:|---:|---:|
| 1 | 50.00% | 0.32768 | 90.20% |
| 1.25 | 58.35% | 0.30500 | 89.13% |
| 2 | 74.06% | 0.16502 | 78.79% |
| 4 | 85.75% | 0.02634 | 57.46% |
| 16 | 89.38% | 0.00026 | 50.09% |
| Absolute priority | 90.00% | 0.0000011 | 50.00007% |

The finite table illustrates one setting. The deterministic proof does not establish monotonicity of optimal cohort classification for every finite population. The final row follows from the exact two-row formula.

## 5. An intervention that separates ancestry from incentives

Randomize the founder and which variant earns extra slots independently. Include equal funding. Match final task quality and cost in a pilot. Give the two procedures different but observable orders of equally informative checks, following [Chapter 10](10-transmission.md). Keep all training slots fixed and observe teacher choices. Estimate $S_t$ after coding A as the rewarded variant and $D_t$ by contrasting the two founder assignments within the same funding rule.

If the rewarded variant rises while the randomized founder contrast falls, behavior increasingly reflects the current institution. Measure conditional parent-to-child switching directly to check whether the funding policy also changed $e$. A neutral founder marker, measured separately from the rewarded behavior, can test whether the rest of a lineage survives the behavioral change. An independent editing evaluation is still required before claiming an improvement in research ability.

[Calculation and exact checks](funding_memory.py) · [Research notes](README.md) · [Previous](13-allocation.md) · [Next](15-scale.md)
