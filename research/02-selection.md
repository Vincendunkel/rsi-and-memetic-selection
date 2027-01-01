# 2. What does the funding rule select?

## Separating selection from transmission

Sample a parent project uniformly. Let $A$ be its expected gain on common targets under a fixed evaluation budget, $S$ its visible funding score, $w$ its number of successor opportunities and $B$ the mean ability of its successors. Parents with no successors contribute zero to weighted sums. Assume $\bar w>0$. Use realized counts or a large-population limit.

$$
\bar A'-\bar A=
\frac{\operatorname{Cov}(w,A)}{\bar w}
+\frac{E[w(B-A)]}{\bar w}.
$$

Add and subtract $E[wA]/\bar w$ from $E[wB]/\bar w-E[A]$. This application of the [Price equation](https://doi.org/10.1111/j.1420-9101.2012.02498.x) separates differences in offspring counts from learning, loss, reconstruction and innovation. Using an adoption indicator recovers Chapter 1. Prediction requires a model for $w$ and $B$.

When projects belong to organizations $g$, weighting organizations by project count gives the following decomposition of the first numerator.

$$
\operatorname{Cov}_g(\bar w_g,\bar A_g)
+E_g[\operatorname{Cov}(w,A\mid g)].
$$

Consider two organizations with two projects each. Their pairs $(A,w)$ are $(8,3),(10,2)$ and $(0,2),(2,1)$. Each within-organization covariance is $-0.5$. The between-organization covariance is 2. With perfect transmission, mean ability rises from 5 to 5.75 even as each organization favors its weaker project. Fixing total opportunities per organization would remove the between-organization difference in this example. A causal interpretation needs persistent organizational identities and evidence about allocation decisions.

## How hard should funders reward a score?

Allocate equal-cost opportunities in proportion to $e^{\lambda S_i}$. Let $E_\lambda$ denote the reweighted mean. Differentiating the quotient gives

$$
\frac{d\bar A'}{d\lambda}
=\operatorname{Cov}_\lambda(S,B)+E_\lambda[\partial_\lambda B].
$$

If extra slots leave each successor's training unchanged, the second term vanishes. What matters is the covariance between scores and **successor ability**. Consider two equally frequent types with $S=A=(10,6)$ and $B=(2,5)$. Doubling the higher scorer's opportunities lowers mean successor ability from 3.5 to 3. If more slots also dilute mentoring time, the second term matters.

Let $S=P+\theta V$, where $P$ measures visible output and $V$ measures replication. Near equal funding with fixed $B$ and $\operatorname{Cov}(V,B)>0$, a small increase in incentives improves successor ability exactly when

$$
\theta>-\frac{\operatorname{Cov}(P,B)}{\operatorname{Cov}(V,B)}.
$$

Fix measurement units beforehand. Strong incentives may change the ordering and behavior of projects. Once replication enters funding decisions, reserve a separate blind test.

## A positive interaction with frozen methods

In every arm half the parents use the method. Funding changes their opportunity ratio from 1 to 3. Without transfer $q=u=0.2$. With transfer $q=0.8,u=0.2$. Users always score 10 and nonusers zero. Neither method can change.

| Successor ability | Equal funding | Performance funding | Difference |
|---|---:|---:|---:|
| No transfer | 2 | 2 | 0 |
| Transfer | 5 | 6.5 | 1.5 |

Let $d$ be the fixed ability difference. Suppose transfer changes only $q,u$ and funding changes only $s$. Differencing $A_0+d[u+(q-u)s]$ twice gives

$$
I=d(s_1-s_0)[(q_1-u_1)-(q_0-u_0)].
$$

The interaction captures a real improvement in population composition. No procedure becomes better at revising itself. With transfer, long-run adoption is 50% under equal funding and $(1.2+\sqrt{3.04})/4\approx73.59\%$ under performance funding. The interaction persists indefinitely.

## Accounting for composition

Predefine categories $k$ with shares $p_k$ and conditional means $m_k$. Expanding the products gives an exact two-period decomposition.

$$
\Delta\bar A=\sum_k\frac{m_{k,1}+m_{k,0}}2\Delta p_k+
\sum_k\frac{p_{k,1}+p_{k,0}}2\Delta m_k.
$$

Apply this in each arm before taking the interaction contrast. If a category disappears, retest archived versions or report the unidentified contribution. Selection among unrecorded variants can still shift within-category means. [Chapter 4](04-experiment.md) proposes randomized editable and frozen copies of the same parent.

## What labels can identify

With no peer contact and constant $q,u$, variation in known $s$ identifies the intercept $u$ and slope $q-u$ of $x$. One value of $s$ gives only one constraint. For a behavioral label with sensitivity $a$ and specificity $b$,

$$
P(\text{label}=1)=1-b+(a+b-1)x.
$$

When $a+b=1$, the label is uninformative. Differential misclassification across funding rules can itself produce an interaction. Blindly audit logs in each arm, including cases where changed conditions make retrying the correct choice.

---

[Research notes](README.md) · [Previous](01-dynamics.md) · [Next](03-lineages.md)
