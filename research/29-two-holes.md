# 29. What if an editor already has all but two actions?

With $n\ge4$ possible actions and $k=n-2$ enabled, the probability of making two successful self-edits tends to one as $n$ grows. Yet in **both rounds**, the population delivers strictly less mean gain to independent editors than it did immediately before that round. The probability of delivering at least any specified positive gain weakly decreases.

These are finite-size comparisons within each population. They do not give a size-independent lower bound on the loss. The mechanism is easiest to see by tracking the two proposals an editor **cannot** make.

[Exact check](two_holes.py) · [Counts](two_holes_results.csv)

## One moving omission

Use the [fixed permutation model](28-lineage-drift.md). Start with independent uniform enabled set and permutation $\pi$. Label actions from 0 in decreasing order of positive repair weight. A self-edit adds the smallest missing action the current menu can propose, provided it beats the worst enabled action, which it replaces. Evaluate menus against independent uniform editors of the same capacity. The [first-round theorem](27-menu-drift.md) applies directly. At most two edits can succeed.

Write $u=n-1$, $v=n-2$ and $H=\{0,\ldots,v-1\}$. Two successes require the worst enabled index to fall from $u$ to $v$ to $v-1$. The initial missing actions are $x<y\le v$. Immediately before the second success the missing actions are $u$ and some $s\in H$. Afterwards they are $u,v$. The omitted proposals therefore change as follows.

$$
\{c,p\}\longrightarrow\{c,d\},\qquad
c=\pi(u),\quad p=\pi(s),\quad d=\pi(v).
$$

A larger omitted index is preferable because it leaves a more valuable label available. We will compare the distributions of $p$ and $d$ at fixed $c$. Lineages without a second success contribute zero change.

## Counting the histories

Let $F_c(p,d)$ count starts giving the indicated transition, for three distinct labels. Use brackets for indicators. Define

$$
A_p=\binom{v-[p<v]}{2},\quad
B_c(p)=[c<v]\,(c-[p<c]),\quad
C_c(p,d)=[c<v]\,(c-[p<c]-[d<c]).
$$

Then

$$
F_c(p,d)=(n-3)!\big(A_p-B_c(p)+[d<v][p\ne v]\big)
+(n-4)!\,C_c(p,d).
$$

To verify this, split the histories by which missing action enters first.

1. **Both holes in $H$, insert $x$ first.** Here $p=\pi(y)$. We need $p$ outside the pair, $c\ne y$, and $\pi(x)\ne x$. The first two restrictions leave $A_p-B_c(p)$ pairs. Each has $n-3$ choices for $\pi(x)$ before excluding $x$ itself, with $(n-4)!$ completions per choice. Subtract one choice whenever $x\notin\{c,d\}$.
2. **Both holes in $H$, insert $y$ first.** Now $p=\pi(x)$. To block $x$ initially and release it next, $\pi(y)=x$ is necessary and sufficient given $p$ outside the pair and $x\notin\{c,d\}$. Each such pair contributes $(n-4)!$. This restores the subtractions in case 1 and adds the pairs with $y=c$, of which there are $C_c(p,d)$.
3. **The initial hole $y=v$.** The first edit must insert $v$ itself, which the second immediately removes. This requires $d=x\in H$ and $p=\pi(x)\ne v$. The other images have $(n-3)!$ completions.

## Why local reversals do not rescue the population

Put $b_c(i)=(n-3)[i\ge v]+[i<c<v]$. The symmetric residual $C$ cancels. Subtraction gives

$$
\frac{F_c(p,d)-F_c(d,p)}{(n-3)!}
=b_c(p)-b_c(d)+[p=u][d<v]-[d=u][p<v].
$$

When $p<c<d<v$, this expression is positive. Such histories favor an improvement in the menu. There are exactly $\binom v3$ such triples. The count grows even though the aggregate effect has the opposite sign.

Sum over $d\ne c,p$ to obtain the excess mass at omission $p$ before the edit. The last two terms only move excess toward $u$ from $H$. For the first difference the sum is

$$
(n-1)b_c(p)-\sum_{i\ne c}b_c(i).
$$

For $c\in H$ the sum being subtracted is $2(n-3)+c$. At $p\in H$ the first term vanishes or equals $n-1$. In the latter case $c\ge1$, so the difference is nonpositive even for $n=4$. At $p\ge v$ the score $b_c(p)$ is maximal, giving a nonnegative difference. When $c\ge v$, only the other high index has positive score, with the same sign pattern.

Thus after matching unchanged mass, every surplus omission lies in $\{u,v\}$ and every deficit lies in $H$. Pair them arbitrarily within each $c$. Every matched change replaces a useful proposal with a worse one. Chapter 27's monotonicity result proves the tail ordering. For strict mean loss take $c=u$. There is positive mass moving from omission $v$ to omission 0. A target missing 0 and 1 then receives action 1 instead of 0, a strict loss. This completes the two-round proof.

## How often do both edits succeed?

For each pair in $H$, inserting $x$ first allows $v$ choices of $\pi(y)$ outside the pair. For each, there are $v$ choices of $\pi(x)\ne x$. One equals $y$ and permits $v$ choices for $\pi(u)$, the others permit $v-1$ each. Inserting $y$ first fixes $\pi(y)=x$ and leaves $v$ choices of $\pi(x)$, followed by $v$ choices of $\pi(u)$. Together these give $(v^3+v)(n-3)!$ starts per pair. Each of the $v$ pairs with $y=v$ contributes $v^2(n-3)!$. Therefore

$$
P(L=2)=\frac{\left[\binom v2(v^3+v)+v^3\right]\,(n-3)!}{\binom n2 n!}
\longrightarrow 1.
$$

| Actions | Probability of two successes | Reversed pairs |
|---:|---:|---:|
| 4 | 12.50% | 0 |
| 8 | 37.69% | 20 |
| 16 | 62.93% | 364 |
| 64 | 89.50% | 37,820 |

The check compares every directed count against direct enumeration through eight actions. Larger rows use the formula and verify the balances. Run **python -B research/two_holes.py** from the repository root. The remaining open family for repeated rounds has $2\le k\le n-3$.

[Research notes](README.md) · [Previous](28-lineage-drift.md) · [Next](30-success-funding.md)
