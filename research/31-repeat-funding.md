# 31. Does a reward that works once keep working?

In the six-action model with four enabled actions, a fourfold reward for successful self-edits restores the original distribution of proposals after one round. Pay the same reward again and average gain on other editors falls **0.2133 percentage points below the starting level** under linear repair weights. Even giving all second-round opportunities to repeat winners leaves a loss of 0.2547 points.

The first payment restored one observable distribution. The recipients still carry the interface and the changes that produced their success. This chapter quantifies what that history costs.

[Exact calculations](repeat_funding.py) · [Two funding rules and two weight profiles](repeat_funding_results.csv)

## Setup and results

Keep the fixed permutation, independent uniform initial conditions and greedy edits of [Chapter 29](29-two-holes.md). There are $n\ge5$ labels, with $n-2$ enabled. At each round, a success multiplies a lineage's current mass by the reward and a failure leaves it unchanged. Normalize the population after allocation. Each descendant inherits both the enabled set and the same interface. Tests use fresh independent uniform targets of the original capacity.

Set the first multiplier to $r=2(n-2)/(n-4)$ as in [Chapter 30](30-success-funding.md). Allow **any** second multiplier $s\ge1$, including the limit of exclusive funding for two successes. Compare the final mean gain on other editors with the original mean.

* For equally spaced repair values, the final mean is strictly lower at every size and every such reward.
* For $5\le n\le9$, this holds for all strictly decreasing positive repair values.
* For every $n\ge10$, there are strictly decreasing values for which sufficiently strong rewards lift the final mean above baseline. The contrast arises entirely from how the evaluator values actions. The self-edit paths are identical.

## The second payment

Let $V$ be mean gain on independent targets for a given menu, $\mu$ its original population mean, and $I$ the indicator of two successful edits. Write $V_1,V_2$ for the scores after the respective rounds. All expectations use unweighted starting lineages. Define

$$
D=E[I(V_1-V_2)],\qquad C=E[I(V_2-\mu)].
$$

Only repeat winners move in round two. All have first-round weight $r$. The first funded mean equals $\mu$. Subtract the first funded population's centered total from the final centered total to obtain

$$
\mu_2-\mu=\frac{r[-D+(s-1)C]}{1+(r-1)P(L\ge1)+r(s-1)P(L=2)}.
$$

Here $L$ counts successful edits. Chapter 29 gives $D>0$. Thus recovery requires $C>0$ and the tie occurs at $s=1+D/C$. Exclusive funding gives $C/P(L=2)$. The rest of the proof determines the sign of $C$.

## Which proposals do repeat winners lack?

Write $u=n-1$, $v=n-2$, $m=\binom n2$, and $B=\{i,j\}$ with $i<j$ for the two omitted proposals. Set

$$
e_i=\begin{cases}
(n-4)i & i<v,\\
3(n-4) & i=v,\\
3(n-4)+1 & i=u,
\end{cases}
\qquad
J(B)=e_i+e_j+3[i=v].
$$

The last term applies only to the pair $\{v,u\}$. The number of starts ending in $B$ after two successes is

$$
N(B)=K-(n-3)!\,J(B),
$$

where $K$ is independent of $B$. To see this, sum Chapter 29's directed counts $F_i(p,j)+F_j(p,i)$ over $p$ outside $B$. In units of $(n-3)!$, the differences from the constant term are as follows.

| Pair | Contribution after removing the constant |
|---|---:|
| $i<j<v$ | $-(n-4)(i+j)$ |
| $i<v,\ j=v$ | $-(n-4)(i+3)$ |
| $i<v,\ j=u$ | $-(n-4)(i+3)-1$ |
| $i=v,\ j=u$ | $-6(n-4)-4$ |

For example, in the first row the sum of the two forbidden-pair counts in Chapter 29 is $(n-3)(i+j)+1$. The residual counts sum to $(n-3)(i+j-1)$ before division by $n-3$. All remaining terms are constant on that row. The overall constant follows from $\sum_B N(B)=m\,n!\,P(L=2)$.

## Break repair value into adjacent gaps

Let $\delta_t=w_{t-1}-w_t>0$ for $1\le t\le u$. An edit contributes gap $t$ exactly when it removes an index at least $t$ and inserts one below $t$. Count targets that a full menu could move across this gap but a menu missing $B$ cannot. Write $b_t=|B\cap\{0,\ldots,t-1\}|$. The lost count is

$$
H_t(B)=
\begin{cases}
(n-t)b_t+\binom{b_t}{2} & t\le v,\\
[j<u] & t=u.
\end{cases}
$$

For $t\le v$, a target can lack one low label paired with a high one, or two low labels. All its missing low labels must be unavailable to lose the crossing. For $t=u$, the target must still contain $u$, and both missing labels must be unavailable.

Since $V$ is a constant minus $\sum_t\delta_t H_t/(m\sum_i w_i)$ and repeat winners carry less mass on high $J$, the sign of $C$ is the sign of

$$
\sum_{t=1}^u\delta_t\operatorname{Cov}(J,H_t),
$$

with covariance over uniform pairs. For $n=5,\ldots,9$ the exact check finds all 30 gap covariances strictly negative. It also verifies the lost counts directly against targets through $n=12$.

### Why ten matters

For the last gap, $H_u$ indicates a pair without $u$. Its covariance has the opposite sign to the difference in mean $J$ between pairs containing $u$ and those without it. Multiplying that difference by $2(n-1)$ gives

$$
2(n-1)e_u+6-2\sum_{i<u}e_i=-n^3+15n^2-60n+76.
$$

This is 22 at nine and $-24$ at ten, then decreases strictly. For every $n\ge10$, making the last gap large enough relative to the others therefore gives $C>0$. The required relative size can depend on $n$.

### Why linear weights always lose

It remains to prove the equal-gap result for $n\ge10$. Write $T=\sum_i e_i$ and $\bar J=2T/n+3/m$. Conditional on a pair containing a specified label $i<v$, its mean penalty is

$$
A_i=\frac{T+(n-2)e_i}{n-1}.
$$

For $i=u$ add $3/(n-1)$ to this expression. Let $q=2/n$ be the probability of containing a specified label. The first gap contributes $(n-1)q(A_0-\bar J)$, while the last contributes $-q(A_u-\bar J)$. Pair one of the first gap's $n-1$ units with the last gap to get $q(A_0-A_u)<0$. Its remaining units are negative since $A_0<\bar J$.

For $2\le t\le v$, consider the two terms in $H_t$ separately.

1. The single-label terms have weights proportional to $t(n-t)$. The mean of $e_i$ for $i<t$ is $(n-4)(t-1)/2$. Under these weights the average of $t-1$ is at most $3(v-1)/4$. Indeed, dropping the decreasing factor $n-t$ raises the average to $2(v-1)v(v+1)/(3(v(v+1)-2))$. This is at most $3(v-1)/4$ for $v\ge8$. Thus the weighted mean label penalty is at most $3(n-4)(v-1)/8<T/n$, using $v/(v+2)>3/4$. Substitution into $A_i$ gives a mean below $\bar J$.
2. The two-label terms have weights proportional to $\binom t2$. Conditional on both labels below $t$, mean $J$ is $(n-4)(t-1)$. The weighted average of $t-1$ is $(3v-2)/4$, by summing binomial coefficients. Hence the mean penalty is below $\bar J$, since $v(v-1)/(v+2)>(3v-2)/4$ for $v\ge8$.

Both contributions are negative, proving the claim.

## Scale and verification

For the stress test, add 10,000 to every linear weight except the last. At ten actions the second reward must reach about 59 times the failure allocation to break even. Even exclusive funding then raises mean gain by only 0.000137 percentage points. At 64 actions the same stress test gives a loss. A sign reversal alone says little about practical importance.

Run **python -B research/repeat_funding.py**. The program compares the count formula with individual inherited trajectories through seven labels, checks the first funded distribution, and evaluates exact rational thresholds before rounding the displayed effects. This model ends after two possible edits. It cannot demonstrate indefinitely sustained improvement.

[Research notes](README.md) · [Previous](30-success-funding.md) · [Next](32-renewal-selection.md)
