# 51. Does the mixed institution recover after a disturbance?

**Yes, locally, and very slowly.** In the deterministic example from [Chapter 50](50-institution-mix.md), the mixed state is locally exponentially stable under the full round-by-round update. The slowest linear mode takes between **2.77 million and 3.31 million rounds** to lose half its amplitude. A short simulation could easily mistake it for a permanent displacement.

This is a computer-assisted result for the specified parameters. It concerns small perturbations of the distribution of groups, including the stock of unfinished projects. It gives no guarantee of global convergence or persistence in a finite population.

[Bound calculation](institution_stability.py) · [Selected response coefficients](institution_stability_results.csv)

## 1. Follow the unfinished groups

Use $h=0.0614$ for handoff probability, $\rho=1/2$ for the probability of drawing a fresh approach on handoff, and $\theta=0.05$ for the chance of a setup round when starting C. Write $z=1-h$, $P=h/2$ and $y=1-p$, the conditional probability of failure in a research round. The fresh laws $F_C,F_I$ are expressed in $y$. Their moments are exactly the [uninterrupted survival probabilities](42-route-lottery.md).

At the beginning of a round, let $C,I,S$ be measures in $y$ for coordinated researchers, independent researchers and coordinated groups spending this round in setup. Total mass is one. Conditional on $y$, future trials are independent, so these measures retain the information needed from all past cohorts. Define

$$
B=y(C+I)+S,\qquad Y=\int(1-y)\,d(C+I),\qquad
x=\frac{\int(1-y)\,dC}{Y}.
$$

The mass of starts with fresh approaches is $L=Y+P\int dB$. Each rule also receives inherited approaches. The incoming measures and next state are

$$
M_C=x(L F_C+P B),\qquad M_I=(1-x)(L F_I+P B),
$$

$$
C'=z(yC+S)+(1-\theta)M_C,\qquad
I'=zyI+M_I,\qquad S'=\theta M_C.
$$

Thus assignment depends on this round's completions, with no assumption that the age distribution instantly adjusts to a new share.

## 2. Separate propagation from reassignment

Hold $x$ fixed in the update to obtain the linear Markov operator $A_x$. Every current state sends at least mass $P$ to the same fresh distribution of new groups, including their setup status. Subtract this common component. On signed perturbations of zero total mass, $A_x$ satisfies the total variation bound $\|A_x v\|\le(1-P)\|v\|$. Use the sum of the three variation norms.

At the stationary share $x_*$ of Chapter 50, write $A=A_{x_*}$. The derivative of the full update on this zero-mass space has the form

$$
J=A+v\,\ell/f,\qquad
\ell(C,I,S)=\int(1-y)\,d\big((1-x_*)C-x_* I\big).
$$

Here $f=f_I(x_*)=f_C(x_*)$ is the scaled completion probability from Chapter 50. Write $H=F_{x_*}(1/w_{x_*}-1)$ for the inherited measure per unit fresh flow in that chapter. Differentiating the incoming assignment at fixed population gives

$$
v=\big((1-\theta)(F_C+H),\;-(F_I+H),\;\theta(F_C+H)\big).
$$

The derivative of the completion share has denominator $Y$. The derivative of the incoming measures contributes a factor $L$. At equilibrium $Y/L=f$, giving the normalization above.

Define the response to a one-round change in assignment by

$$
k_{j+1}=\ell A^j v/f,\qquad K(s)=\sum_{j\ge0} k_{j+1}s^{j+1}.
$$

Outside $|\lambda|\le1-P$, the inverse of $\lambda-A$ exists. Solving the rank-one perturbation equation shows that $\lambda$ is in the spectrum of $J$ there exactly when $K(1/\lambda)=1$. Indeed the inverse exists whenever $1-\ell(\lambda-A)^{-1}v/f$ is nonzero, and otherwise $(\lambda-A)^{-1}v$ is an eigenvector.

## 3. Two bounds control the whole spectrum

The first bound uses the response to a permanent assignment change. With a fixed incoming share $x$, stationary completions have coordinated fraction

$$
b(x)=\frac{x f_C(x)}{x f_C(x)+(1-x)f_I(x)}.
$$

Differentiating the stationary state of $A_x$ sums the convergent response series $(1-A)^{-1}v$. With $g=f_C-f_I$ this gives

$$
G=K(1)=b'(x_*)=1+\frac{x_*(1-x_*)g'(x_*)}{f},\qquad
2.5\cdot10^{-7}<1-G<2.8\cdot10^{-7}.
$$

The second bound controls delays. Set $R=1.000001$ and

$$
W(s)=\sum_{j\ge1}k_{j+1}(1+s+\cdots+s^{j-1}).
$$

Section 4 bounds $\sum_{j\ge1}jR^j|k_{j+1}|<0.2$ and $W(s)>0.13$ on the real interval $[1,R]$. In particular $|W(s)|<0.2$ on the whole disk. Now

$$
1-K(s)=1-Gs+s(1-s)W(s).
$$

On $|s|=R$, the ratio $|1-Gs|/|1-s|$ is at least $(GR-1)/(R-1)>0.7$. This follows by squaring and minimizing over the angle, using $GR^2>1$. The perturbation has magnitude at most $0.2R|1-s|$. By Rouché's theorem there is exactly one zero in the disk, just as for $1-Gs$. It lies on the real interval $(1,R)$ since $1-K(1)>0$ and $1-K(R)<0$.

Call this zero $s_*$. The dominant eigenvalue is $1/s_*<1$. All other spectral values have modulus below $1/R$. The nonlinear update is continuously differentiable near this state since $Y>0$. The spectral radius bound makes some iterate a contraction locally, giving local exponential stability. Finally,

$$
s_*-1=\frac{1-G}{G+s_*W(s_*)},\qquad
2.1\cdot10^{-7}<s_*-1<2.5\cdot10^{-7}.
$$

The half-life of this linear mode is $\log(2)/\log(s_*)$. Other disturbances can decay much faster.

## 4. Reproducing the bounds

Run **python -B research/institution_stability.py**. The calculation propagates moments of the signed measures directly. Multiplication by $y$ shifts the moment index up by one. The first 501 moments therefore suffice for the first 500 responses. The following details specify the error allowances.

* **Stationary share.** Let $x_0=0.586883204353$. At $x_0\pm10^{-12}$ the signs of $g$ bracket zero with magnitudes above $10^{-20}$. The stationary series in Chapter 50 is truncated after 2,000 terms with tail at most $(1-P)^{2000}<10^{-26}$. A centered slope with step $10^{-4}$ lies between $-1.10\cdot10^{-6}$ and $-1.08\cdot10^{-6}$. The curvature bound $10^{-5}$ from Chapter 50 adds less than $1.1\cdot10^{-9}$ of slope error. The program finds $0.99<f_I(x_0)<1$. Since $f_I$ varies by at most $3|x-x_0|$ locally, these bounds imply the stated interval for $G$.
* **Inherited moments.** With $d=1-h\theta x_0/2$ and $s=1-P/d$, the density multiplier $1/w$ equals $(1-zy)/(d(1-sy))$. Expand the denominator geometrically and sum backwards through index 45,000. The omitted contribution for each initial moment through 500 is below $10^{-590}$, using $s\le1-P$. At 570 decimal digits each initial moment error is below $10^{-550}$, allowing for fewer than a million operations on bounded terms in the geometric sums. Each subsequent update multiplies the maximum moment error by at most ten, including an allowance for fresh rounding. Indeed the failure moment adds three inputs, the fresh scalar has coefficient at most one on the zeroth failure moment, and each fresh law has moments at most one. Over 500 steps a conservative raw response allowance is $10^{-40}$.
* **Centering error.** Write $r_j(x)=\ell_x A_x^j v_x$ before dividing by $f$. We have $\|v_x\|\le4$, and changing $x$ by $\epsilon$ changes $A_x$ by at most $2|\epsilon|$ in operator norm and $v_x$ by at most $6|\epsilon|$. The latter follows from $w_x\ge1/2$, $|\partial_x w_x|\le h\theta/2$ and $\|F_C-F_I\|\le2$. Telescoping the powers gives $|r_j(x_*)-r_j(x_0)|\le(10+8j)10^{-12}$. The total weighted allowance through $j=499$ is below 0.001.
* **Response tail.** The computed raw sum $\sum_{j<500}jR^j|r_j(x_0)|$ is below 0.16. The signed sum without $R^j$ exceeds 0.150. The remaining absolute weighted tail is at most $4\sum_{j\ge500}j(R(1-P))^j<0.013$. For real $1\le s\le R$ replacing $j$ by $1+s+\cdots+s^{j-1}$ in the finite signed sum costs at most $0.16(R^{500}-1)<0.0001$. Combining the allowances and dividing by $f$ gives the bounds on $W$.

The CSV reports selected impulse coefficients at the center. The proof uses all 500 coefficients and the infinite-tail bound. The weak restoring force makes population size and random sampling particularly relevant to interpreting this equilibrium.

[Research notes](README.md) · [Previous](50-institution-mix.md) · [Next](52-finite-institutions.md)
