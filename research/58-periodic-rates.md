# 58. How often should a lineage change its rule?

Two research systems can spend equal time favoring each rule and change priorities equally often, yet select different copying policies. At a twofold advantage for the favored rule, compare these repeating schedules. Each symbol marks one generation.

| Schedule | Changes per cycle including wraparound | Best switch probability | Growth per generation |
|---|---:|---:|---:|
| ++--++--++-- | 6 | 0.5 (exact) | 1.500000 |
| ++++-+-+---- | 6 | 0.311 (grid) | 1.502319 |

The difference between a boundary optimum and an interior optimum follows analytically. The grid estimates its size.

[Calculation](periodic_rates.py) · [Schedules and rates](periodic_rates_results.csv)

## A controlled change of clock

Keep the [inherited copying policy](57-rate-selection.md). To isolate timing, synchronize generations, remove procedure feedback and make the relative payoff external. In a plus generation C produces $w>1$ descendants per unit and I produces one. In a minus generation the payoffs swap. Each descendant independently switches its parent's rule with probability $\nu\in[0,1/2]$. No lineage senses which environment comes next.

For signs $\sigma_j=\pm1$ repeating every $n$ steps, let $A_j=M_\nu W_j$ where $W_+=\operatorname{diag}(w,1)$ and $W_-=\operatorname{diag}(1,w)$. The long-run log growth per generation is

$$
g(\nu)=\frac1n\log\rho(A_n\cdots A_1).
$$

Scaling all lineages by the same population control each round cancels in their relative growth. In a constant environment the previous symmetric-matrix argument favors zero switching for a lineage with access to the better rule. Now require an equal number of plus and minus signs.

## Perfect copying loses on every balanced cycle

At zero switching the product equals $w^{n/2}I$. Put $H_j=\sum_{k=1}^j\sigma_k$. Differentiate the product at zero, dividing by $w^{n/2}$. At position $j$ a switch loses one unit on the diagonal. A C parent that switches to I after selection has accumulated relative weight $w^{H_j}$ compared with following I throughout. The reverse switch has reciprocal weight. Summing gives

$$
\begin{pmatrix}
-n & \sum_j w^{-H_j}\\
\sum_j w^{H_j} & -n
\end{pmatrix}.
$$

The unperturbed product is scalar, so the larger eigenvalue of this derivative determines the right slope after division by $n$.

$$
g'(0^+)=\frac{\sqrt{(\sum_j w^{H_j})(\sum_j w^{-H_j})}}{n}-1>0.
$$

Cauchy–Schwarz is strict because the partial sums vary. The effect can grow with the length of a run, so the linear approximation need not hold far from zero.

## What favors some memory of the parent?

Write $r=1-2\nu$, $s=(w-1)/(w+1)$ and $m=(w+1)/2$. If $u_j$ is C's share minus I's before selection within a lineage, direct normalization gives

$$
u_{j+1}=r\frac{u_j+s\sigma_j}{1+s\sigma_j u_j},
\qquad
g=\log m+\langle\log(1+s\sigma_j u_j)\rangle.
$$

Average over the periodic composition. Near $r=0$ the update is a contraction since its derivative in $u$ is bounded by $r(1+s)/(1-s)$. Substituting twice gives $u_j=rs\sigma_{j-1}+r^2s(1-s^2)\sigma_{j-2}+O(r^3)$. With cyclic correlations $C_k=\langle\sigma_j\sigma_{j-k}\rangle$,

$$
g=\log m+rs^2 C_1+r^2\left[s^2(1-s^2)C_2-\frac{s^4}{2}\right]+O(r^3).
$$

Thus $C_1>0$ rules out complete randomization. Together with the zero-rate slope and continuity this puts every maximizer in the interior. Runs of equal length $L\ge3$ have $C_1=1-2/L>0$.

Both schedules above have $C_1=0$. The second has $C_2=1/3$. At $w=2$ the quadratic coefficient is $13/486>0$, proving that some memory helps. More generally the coefficient is positive for $s^2<2/5$ in that schedule.

## Why the first schedule peaks at one half

Let $S$ exchange C and I and $A=M_\nu W_+$. For equal runs of length $L$, the full two-run product is $(SA^L)^2$. Its per-generation growth is $\rho(SA^L)^{1/L}$. For $L=2$ the positive eigenvalue of $SA^2$ solves

$$
P(T)=T^2-(1-r^2)m^2T-w^2r^2=0.
$$

At $T=m^2$ this gives $r^2(m^4-w^2)>0$ whenever $r>0$, placing the positive root below $m^2$. For $L=1$ the polynomial is $T^2-(1-r)mT-wr$ and its value at $m$ is $r(m^2-w)>0$ for $r>0$. In both cases the unique optimum on the allowed interval is $\nu=1/2$. Allowing deliberate inversion above one half changes the policy space.

The script compares both endpoint derivatives with one-sided numerical differences on all 350 balanced binary words of lengths 2 through 10 at $w=2$. It searches 1,001 evenly spaced rates per table row. Neither uniqueness of interior optima nor a universal rule equating the best rate to the frequency of change follows. A test in project data would need the order of payoff changes, the timing of reproduction and a way to distinguish inherited variation from responses to advance information.

[Research notes](README.md) · [Previous](57-rate-selection.md)
