# 5. Why pay to improve a research method?

The second team in the opening example pays up front and benefits later. A single opportunity ratio hides this delay. Model a rare lineage relative to ordinary projects that each produce one successor per round.

## Development and maturity

A developing project has $1-c$ relative slots because it invests in tools. Each successor retains the procedure with probability $q$ and, conditional on retention, matures with probability $a$. A mature project has $1+b$ slots with retention $s$. A retained successor restarts development with probability $d$. Loss returns the successor to the background. Write $k=(1-c)q$ and $m=(1+b)s$. In development-first order the count matrix is

$$
L=\begin{pmatrix}
k(1-a)&md\\
ka&m(1-d)
\end{pmatrix}.
$$

For $0<k<1,0<a,d<1,m>0$, the leading eigenvalue exceeds one exactly when

$$
m\left[(1-d)+d\,\frac{ka}{1-k(1-a)}\right]>1.
$$

**Proof.** The smaller eigenvalue is below $k(1-a)<1$. Thus $\det(I-L)<0$ exactly when the larger exceeds one. Expanding yields the inequality. Alternatively, a developer produces an expected number of first mature descendants equal to

$$
P=ka\sum_{n\ge0}[k(1-a)]^n=\frac{ka}{1-k(1-a)}.
$$

Each retained mature successor either remains mature or returns through development. The expected number of next mature descendants is $m(1-d+dP)$. These descendants may arrive in different rounds, so the expression tests invasion without specifying the per-round growth factor.

With $c=0.2,q=0.9,a=0.25,s=0.9,d=0.4$, we have $k=0.72,P\approx0.3913$. The mature opportunity premium must exceed 46.87%. A 30% premium still leaves a rare procedure in decline.

## Selection can discourage further revision

Holding $m$ fixed, more frequent restarts lower expected mature descendants because $P<1$. When $m>k$, per-round growth moves in the same direction. Write $\lambda=\rho(L)$. The characteristic equation is

$$
\lambda^2-[k(1-a)+m(1-d)]\lambda+km(1-a-d)=0.
$$

The positive leading eigenvector makes $\lambda$ a weighted average of the column sums, giving $k<\lambda<m$. Implicit differentiation gives

$$
\frac{\partial\lambda}{\partial d}
=-\frac{m(\lambda-k)}{2\lambda-\operatorname{tr}L}<0.
$$

Suppose strategies that revise more often also enjoy greater returns at maturity, $m=m(d)$. The total derivative is positive exactly when

$$
m'(d)[(1-d)(\lambda-k)+ka]>m(d)(\lambda-k).
$$

Competition can preserve a successful result while discouraging further work on the underlying procedure. Continued development must improve mature returns enough to cover the time spent rebuilding. This comparison assumes fixed strategies with a common background and no strategic interference.

## A fixed delay with spillovers

Consider $n$ development rounds followed by one payoff round. Each development round retains relative opportunities $k$. Payoff retention is $s$. Ordinary projects immediately receive fraction $\phi$ of the developer's total gain $B$, so relative opportunities at payoff are $(1+B)/(1+\phi B)$. If the same cycle repeats, write $K=k^n s$. The geometric growth factor per round is

$$
\Lambda=\left[K\frac{1+B}{1+\phi B}\right]^{1/(n+1)}.
$$

For $0<K<1,0\le\phi\le1,B\ge0$, invasion requires

$$
(K-\phi)B>1-K.
$$

- When $\phi\ge K$, no finite gain allows the developer to invade through this channel.
- When $\phi<K$, the threshold is $(1-K)/(K-\phi)$. It rises sharply near the boundary.

With $k=0.9,n=3,s=0.9$, we get $K=0.6561$. Without spillovers the threshold is 52.42%. Sharing half the benefit raises it to 220.31%. Sharing 70% prevents invasion even if all teams improve in absolute terms.

These spillovers distribute results. If the production procedure itself spreads, horizontal learning can raise adoption while the original developer declines. A subsidy multiplying development opportunities by $z$ each round breaks even for rare growth at

$$
z_*=\left[\frac{1+\phi B}{k^n s(1+B)}\right]^{1/n},\quad n\ge1.
$$

This calculation excludes fiscal cost, displaced projects and social welfare.

## A test of institutional rules

Randomize access to a reusable tool. Give only the developer its output in one condition, share output without the development history in a second, and share both in a third. Track the developer's share, adoption, independent editing gains and verified group output. Hold resources fixed and independently vary the duration of guaranteed development funding. If shared output raises group productivity while shrinking the developer's share, and sharing the process restores adoption, the experiment distinguishes the two transmission channels. Check for genuine development costs and preexisting differences between teams.

---

[Research notes](README.md) · [Previous](04-experiment.md) · [Next](06-thresholds.md)
