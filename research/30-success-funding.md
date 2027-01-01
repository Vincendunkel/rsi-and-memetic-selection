# 30. Can funding successful self-edits reverse the population loss?

Suppose a funder observes only whether a team improved its own editor. It gives successful teams $r$ times as many successor opportunities as other teams, with $r\ge1$. Each successor inherits the revised editor and its interface. How well will that population edit unfamiliar targets?

With six actions and four enabled, **fourfold funding exactly restores the original distribution of proposal menus**. Larger rewards raise average performance above its starting level. With six actions and just one enabled, even funding successes exclusively leaves a loss. Both populations get worse on average within the lineages that actually edit themselves.

[Verification code](success_funding.py) · [Exact thresholds for 90 settings](success_funding_results.csv)

## Account for selection after the edit

Use the independent uniform initial conditions and one greedy round of [Chapter 27](27-menu-drift.md). Let $h(Q)$ be the probability of a successful self-edit given initial menu $Q$, and $P$ the operator averaging over the $d=k(n-k)$ menus obtained by exchanging one label. Conditional on success the revised menu is a uniform neighbor. On failure it stays at $Q$. All expectations below use the uniform distribution over initial menus unless specified.

Let $a=E[h]$. Measure the post-funding distribution relative to uniform, so a density of one at every menu means the initial distribution has been restored. A menu receives unchanged failures from itself and successful arrivals from its neighbors. Symmetry of the exchange gives the density

$$
f_r(Q)=\frac{1-h(Q)+r(Ph)(Q)}{1+(r-1)a}.
$$

This is proportional allocation in a population model. A finite contest with a random denominator can differ, as in [Chapter 23](23-noisy-funding.md).

Take $V$ to be the expected gain delivered to an independent uniform editor, or the probability that this gain reaches a specified positive threshold. Define

$$
D=E[(h-Ph)V],\qquad C=\operatorname{Cov}(Ph,V).
$$

Subtracting the original mean gives

$$
E[f_r V]-E[V]=\frac{-D+(r-1)C}{1+(r-1)a}.
$$

Here $D$ is the loss without funding, strictly positive for mean gain and nonnegative for every tail. The mean change **within successful lineages** is $-D/a$, since failures never move. The other term depends on where the successful lineages arrive. For mean gain a finite reward can reverse the loss exactly when $C>0$. The tie occurs at $r=1+D/C$. The contrast with the starting population and the paired change in successful lineages can therefore have opposite signs.

## A threshold independent of repair weights

Suppose $h$ is a constant plus a sum of individual label scores over the menu. Each present label is removed with probability $1/k$, and each absent one enters with probability $1/(n-k)$. Subtracting the uniform mean gives

$$
Ph-a=\lambda(h-a),\qquad
\lambda=1-\frac1k-\frac1{n-k}=1-\frac nd.
$$

Consequently

$$
f_r-1=\frac{r\lambda-1}{1+(r-1)a}(h-a).
$$

For any of the scores above, $D=(1-\lambda)\operatorname{Cov}(h,V)$. Thus when $\lambda>0$ the single multiplier $1/\lambda$ restores every menu frequency, and crossing it reverses the weak ordering of every gain tail. The mean inequality is strict on either side. For $\lambda\le0$ no finite positive reward restores the mean.

Three families admit this calculation.

* **One enabled or one missing action.** Any function of a singleton or its complement has the required form. Here $\lambda=-1/(n-1)$. Successful descendants remain below baseline even as $r$ tends to infinity.
* **Two missing actions.** Write $B$ for the two labels absent from the proposal menu, $u=n-1$, $v=n-2$, and $H=\{0,\ldots,v-1\}$. A target missing $u,v$ always resists improvement. A target missing $u,x$ with $x\in H$ resists exactly when $x\in B$. A target with both holes below $u$ resists exactly when its pair equals $B$. The number of resistant targets is therefore

$$
1+|B\cap H|+[u\notin B]=4-2[u\in B]-[v\in B].
$$

Dividing by $\binom n2$ gives $1-h$. This is additive in omissions and hence in included labels. For $n=4$ the eigenvalue is zero and success-only funding approaches a tie in the limit. For $n>4$ the exact multiplier is

$$
r_*=\frac{2(n-2)}{n-4}.
$$

It falls from six at $n=5$ toward two. [Chapter 29](29-two-holes.md) shows that two consecutive self-edits become typical in this family. The multiplier derived here applies to funding after the **first** round only. Even at the tie, uniform menus alone do not restore independence of the editor and its interface.

## What the funder would see

Linear weights decrease from $n$ to 1. The final column measures the change in average gain on independent editors relative to the original population.

| Actions | Enabled | Funding multiplier at equality | Change at threefold funding |
|---:|---:|---:|---:|
| 6 | 1 | No finite tie | −1.01010 pp |
| 6 | 3 | 3.065 | −0.00200 pp |
| 6 | 4 | 4 | −0.01031 pp |
| 8 | 4 | 2.048 | +0.01449 pp |
| 10 | 8 | 2.667 | +0.00038 pp |

At six actions and three enabled, changing to geometric weights moves the tie from $3681/1201$ to $6129/2021$. The additive result does not extend automatically to intermediate capacities. The code computes exact fractions for both profiles through ten actions and independently enumerates interfaces and editors at threefold funding through six actions. Run **python -B research/success_funding.py** from the repository root.

A useful empirical check is to report two estimates side by side. First, compare each successful editor with its own archived predecessor on the same unfamiliar targets. Second, compare the funded descendants with the original population. Multiply the paired change by the original success rate to recover the change under equal funding, since unsuccessful editors stayed fixed. Subtract this weighted change from the population contrast to isolate the effect of reallocating opportunities at fixed cost. These model multipliers are illustrative and have no calibration to real funding decisions.

[Research notes](README.md) · [Previous](29-two-holes.md) · [Next](31-repeat-funding.md)
