# 34. Which donor makes a recipient most likely to improve again?

A stalled editor can copy from one of several better editors. **Choosing the smallest immediate improvement maximizes the probability of a subsequent self-edit** in the one-operation model. Choosing the largest immediate improvement minimizes that probability among eligible donors. The latter policy can still give a much better final result.

For example, with 128 labels and 16 donors, the two rules accept transfers equally often. The nearest better donor yields a subsequent self-edit in 23.47% of all panels, versus 1.66% for the best donor. The best donor leaves the recipient at a mean final rank of 0.0172, much closer to the optimum of zero than 0.1774 for the nearest better donor.

[Finite calculation](donor_choice.py) · [140 comparisons](donor_choice_results.csv)

## What the chooser knows

Each editor has one operation. Start with a uniform label and an independent uniform permutation, and follow strictly decreasing images until the first failure. Draw the recipient and $m$ donors independently this way. Copy one donor's terminal label $z$ only if it beats the recipient's terminal label $x$, so $z<x$. After copying, run the recipient's original interface without further imports as in [Chapter 33](33-horizontal-transfer.md). If no donor qualifies, keep $x$.

The chooser sees the donor labels and the recipient's observed history. It cannot test the recipient's hidden mapping on donor labels before choosing. Testing those mappings would change the information available. Report rank as the index divided by $n$. Lower rank means higher performance for any strictly decreasing weights, though **mean** rank corresponds to a linear scoring rule.

## What the stalled trajectory reveals

Suppose the recipient completed $\ell$ edits. The number of initial label and permutation pairs with this length and terminal label $x$ is

$$
N(x,\ell)=\binom{n-1-x}{\ell}(n-x-\ell)(n-1-\ell)!.
$$

Choose the $\ell$ larger labels on the path. Their descending order is forced. Of the images at least $x$, exactly $\ell$ have been used. Choose one of the remaining $n-x-\ell$ for the failed proposal and complete the permutation. Division by $n\,n!$ gives the joint probability.

After this history $b=n-\ell-1$ images remain unassigned. Every label below $x$ is still available as both input and output. An imported label $z<x$ therefore has probability $z/b$ of proposing an improvement. This proves the donor ordering for every observed history with eligible donors. It also holds if the chooser knows only $x$ because averaging over hidden histories preserves the ordering.

In fact, if $J$ counts subsequent edits, then for $1\le t\le z$,

$$
P(J\ge t\mid x,\ell,z)=\frac{\binom zt}{b(b-1)\cdots(b-t+1)}.
$$

Each choice of $t$ labels below $z$ specifies exactly one descending sequence. The probability increases weakly with $z$ at every depth. Thus the nearest better donor also maximizes expected subsequent edit count.

Conditional on reaching step $t$, its gain in index units is the spacing between the two smallest labels of that sequence, using $z$ as the upper endpoint for $t=1$. The mean spacing is $(z+1)/(t+1)$ by symmetry of the gaps in a uniform subset. The expected final index is

$$
z-\sum_{t=1}^z P(J\ge t\mid x,\ell,z)\frac{z+1}{t+1}.
$$

The initial copy and subsequent edits enter this expression differently. A donor at index zero leaves no room for a successful follow-up and gives the best attainable result immediately.

## Sampling a panel

Write $p_z$ for the donor's terminal mass obtained by summing $N(z,\ell)/(n\,n!)$. If $E$ is the mass of donor labels preferred to $z$, the probability of selecting $z$ is

$$
(1-E)^m-(1-E-p_z)^m.
$$

For the best donor, sum the mass below $z$. For the nearest better donor, sum the mass strictly between $z$ and $x$. A panel with no qualifying donor contributes zero gain and zero restarts. The table includes these panels.

| Donors at $n=128$ | Copy rate | Restart, best | Restart, nearest | Final rank, best | Final rank, nearest |
|---:|---:|---:|---:|---:|---:|
| 1 | 49.38% | 7.83% | 7.83% | 0.1441 | 0.1441 |
| 4 | 79.09% | 5.28% | 16.60% | 0.0620 | 0.1449 |
| 16 | 93.05% | 1.66% | 23.47% | 0.0172 | 0.1774 |
| 64 | 97.19% | 0.26% | 26.42% | 0.0026 | 0.1917 |

## What happens as the donor pool grows?

Take $m$ to infinity at fixed $n$ first. Every terminal label has positive probability. The best rule eventually supplies zero whenever $x>0$. The nearest rule supplies $x-1$. Now let $n$ grow.

The limiting terminal rank $X$ has density $f(y)=(1-y)e^{1-y}$ on $[0,1]$. For fixed $\ell$, applying the count above at $x=\lfloor ny\rfloor$ gives limiting density $(1-y)^{\ell+1}/\ell!$. Sum over $\ell$, justified by the [factorial bound on trajectory lengths](28-lineage-drift.md). In particular, $E[X]=3-e$ and $b/n$ tends to one in probability.

The nearest rule's direct gain tends to zero in normalized rank. Its restart probability tends to $E[X]=3-e$, about 28.17%. Conditional on limiting imported rank $y$, the probability of at least $t$ subsequent edits tends to $y^t/t!$. These tails are bounded by $1/t!$ since $z\le b$. Summing the expected spacings gives the limiting mean final rank given $y$,

$$
g(y)=y-\sum_{t\ge1}\frac{y^{t+1}}{(t+1)!}=1+2y-e^y.
$$

Integrating against $f$ gives $E[g(X)]=7-5e/2$, about 0.2043. The best rule reaches zero with zero restarts. A dashboard rewarding the number of subsequent improvements would prefer the rule that leaves more work undone.

This comparison does not establish that the best donor always minimizes expected final rank in a finite panel. Indeed $g$ decreases above $\log 2$, so the effect of a better starting point on the eventual result need not be monotone.

Run **python -B research/donor_choice.py**. The script uses integer trajectory counts and floating-point panel averages. For one and two donors through six labels it compares copy rates, restart rates and final ranks with a separate enumeration of recipient trajectories and donor endpoint tuples.

[Research notes](README.md) · [Previous](33-horizontal-transfer.md) · [Next](35-donor-policy.md)
