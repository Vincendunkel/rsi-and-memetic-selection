# 27. Why a successful self-edit can reduce the ability to improve others

The six-branch example in [Chapter 24](24-editors.md) showed a small drop in the mean gain delivered to other editors. Is that a numerical accident of choosing three operations out of six?

**One-step theorem.** In the uniform finite family below, for every repertoire size $1\le k<n$ and strictly decreasing positive branch weights, greedy self-editing strictly increases mean ordinary repair success and strictly decreases the mean improvement delivered to an independent target editor. More strongly, at every positive gain threshold, the fraction of source-target pairs that reach it **cannot increase**.

The mechanism is selection of which menus get changed. Editors with useful menus have more chances to make a self-edit. After the edit, one of the menu entries is effectively replaced at random. Editors with poor menus more often keep their original menus. This asymmetric turnover reduces the average usefulness of the menus left behind.

[Integer verification](menu_drift.py) · [90 parameter settings](menu_drift_results.csv)

## 1. A family of small editors

There are $n$ branch indices $0,\ldots,n-1$ with weights $w_0>\cdots>w_{n-1}>0$. Let $W=\sum_j w_j$. An editor is a $k$-element set $S$ of enabled actions. Its probability of fixing an ordinary single-fault program is $A(S)=\sum_{j\in S}w_j/W$.

A uniformly drawn permutation $\pi$ maps enabled actions to insertion proposals. The menu is $Q=\pi(S)$. An insertion $j$ already in a target $F$ does nothing. Otherwise the insertion replaces the largest index $h=\max F$ only if $j<h$. Choose the best available improvement. The gain in ordinary repair probability is

$$
G(Q,F)=\max\left(\{0\}\cup\left\{\frac{w_j-w_{\max F}}{W}:j\in Q\setminus F\right\}\right).
$$

Choose the initial source $S$, permutation $\pi$ and evaluation target $F$ independently and uniformly. A self-edit applies $Q$ to $S$ and gives $S'$. Keep the original interface, so the next menu is $Q'=\pi(S')$. Both versions are scored on the same $F$. The evaluation target is sampled independently and may coincide with either version. Excluding source identities would change the sampling law.

Write $M=\binom nk$ and define three menu statistics, averaging over uniform target sets $F$.

$$
h(Q)=P(G(Q,F)>0),\qquad R(Q)=E[G(Q,F)],\qquad
V_\tau(Q)=P(G(Q,F)\ge\tau),\quad \tau>0.
$$

Because a uniform permutation maps every fixed source to a uniform menu, $Q$ and $S$ are independent. Thus $h(Q)$ is also the probability a self-edit is accepted given its menu. The expected ordinary gain $E[G(Q,S)]$ is strictly positive. For example, an initial set missing the best branch can receive a menu containing it.

## 2. What changes in the menu?

Condition on $S,Q$ and an accepted edit. The outgoing source action $h_S=\max S$ and the incoming action $z\in Q\setminus S$ are determined by the two sets. The permutation restricted to $S$ is a uniformly random bijection onto $Q$. The restriction to the complement is an independent uniform bijection onto the complement of $Q$.

Consequently $\pi(h_S)$ is uniform in $Q$ and $\pi(z)$ is independently uniform outside $Q$. The revised menu exchanges those two labels. Its $d=k(n-k)$ possible neighboring menus are equally likely. If the self-edit is rejected, the menu is unchanged.

For any menu score $V$, denote neighbors by $Q\sim Q'$. Pair the two directions of every undirected edge to obtain the exact identity

$$
E[V(Q')-V(Q)]=
-\frac{1}{Md}\sum_{\{Q,P\}:\,Q\sim P}
[h(Q)-h(P)][V(Q)-V(P)].
$$

Indeed, conditional on $Q$ the expected change is $h(Q)d^{-1}\sum_{P\sim Q}(V(P)-V(Q))$. Each initial menu has probability $1/M$. Adding the contributions in opposite directions proves the formula. It does not require adjacent scores to be strictly ordered.

## 3. A better insertion label improves the tail probabilities

Consider neighbors $Q=C\cup\{x\}$ and $P=C\cup\{y\}$ with $x<y$. Branch $x$ has higher weight. We show $V_\tau(Q)\ge V_\tau(P)$ for every $\tau>0$.

Count only targets on which the extra label reaches the threshold and the common menu $C$ does not. For any such target $F$ for label $y$, we know $y\notin F$ and $\max F>y$.

- If $x\notin F$, use the same target. Label $x$ is available and gives a strictly larger gain.
- If $x\in F$, replace $x$ by $y$ in the target. Its largest index is unchanged because it exceeds $y$. Membership of every label in $C$ is unchanged. Thus the common menu still misses the threshold and label $x$ now reaches it.

The two images are disjoint according to whether $y$ belongs to the new target. Each mapping is injective. This proves the tail ordering. The same argument for positive gain gives $h(Q)\ge h(P)$. Averaging the tails gives $R(Q)\ge R(P)$.

Every product in the edge identity is therefore nonnegative for $V=V_\tau$ and for $V=R$. This proves the weak tail inequalities.

## 4. Why the mean loss is strict

Take $C=\{0,\ldots,k-2\}$, empty for $k=1$, with $x=k-1,y=k$. The target $F=C\cup\{y\}$ receives a positive gain from $x$ and none from $C$ or $y$. It is absent from the injection's image. The second branch of the injection requires a target maximum strictly above $y$, whereas this target has maximum exactly $y$. The first branch produces a target without $y$.

Thus $h(Q)>h(P)$, and the tail inequality is strict for all $0<\tau\le(w_x-w_y)/W$. It follows that $R(Q)>R(P)$. At least one product in the edge sum is strictly positive, giving

$$
\boxed{E[A(S')-A(S)]>0,\qquad E[R(Q')-R(Q)]<0.}
$$

Rejected changes have zero effect, so the mean drop is also strict conditional on acceptance. This conclusion concerns a population average. Individual self-edits can raise both abilities, as the examples in Chapter 24 show.

## 5. Numerical checks

The script counts targets using integer weights, checks every positive attainable threshold on every edge, and evaluates the mean drift as a rational number. For $n\le6$ it also enumerates every permutation and source directly and compares the resulting fraction with the edge formula. The two profiles are linear weights $n-j$ and geometric weights $2^{n-1-j}$.

| Branches | Capacity | Linear weights, mean change in target gain | Geometric weights, mean change in target gain |
|---:|---:|---:|---:|
| 2 | 1 | −4.16667 pp | −4.16667 pp |
| 4 | 2 | −0.67130 pp | −1.64352 pp |
| 6 | 3 | −0.16402 pp | −0.36226 pp |
| 8 | 4 | −0.04460 pp | −0.12531 pp |
| 10 | 5 | −0.01281 pp | −0.04495 pp |

For the original six-branch weights, 72 of the 90 undirected edges contribute strictly to the mean drift. The exact difference is $-31/18900$ in probability units. These finite examples illustrate the size of the effect. The proof gives its sign for arbitrary finite size. It gives no universal asymptotic rate.

## 6. Why the theorem stops after one step

After selection the source is a function of the interface. The source and its menu need no longer be independent. Even conditional on the revised sets, the hidden mapping need not remain uniform. Iterating the one-step menu transition as a Markov chain would require a separate assumption about reshuffling those hidden assignments.

A fixed identity interface already breaks strictness. It gives $Q=S$ and no self-edit can succeed. A fresh independent evaluation interface makes the mean difference zero by symmetry. A preservation rule that protects the winning proposer can change which entry is removed, as in [Chapter 25](25-preservation.md). A lineage evaluating its own revised target is also outside the theorem because that target depends on the edit, as in [Chapter 26](26-counterfactual.md).

[Chapter 28](28-lineage-drift.md) follows the same mapping across rounds and gives a counterexample to the edge-by-edge argument after selection. The result here identifies a cost of one specific form of greedy self-editing under random interfaces. It does not imply that real research systems must lose general editing ability when they improve.

~~~sh
python -B research/menu_drift.py
python -B research/menu_drift.py --write
~~~

[Research notes](README.md) · [Previous](26-counterfactual.md) · [Next](28-lineage-drift.md)
