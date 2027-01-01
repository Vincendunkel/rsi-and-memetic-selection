# 33. Can a stalled lineage teach another stalled lineage to improve again?

Two editors have exhausted their own improving moves. One copies a single operation from the other. In the six-branch, three-operation model, **3.55% of all ordered pairs** then produce at least one further improvement without another transfer. **1.48%** finish above the best ordinary repair score obtainable by freely combining every operation either lineage had ever enabled before contact.

These percentages measure different effects. A further edit can simply rediscover an operation already in the donor. Beating the pooled benchmark requires something more.

[Exhaustive calculation](horizontal_transfer.py) · [All 15 sizes and capacities](horizontal_transfer_results.csv)

## What travels

Use [Chapter 24's editor](24-editors.md) with $k$ enabled operations among $n$ labels, numbered from 0 in decreasing order of positive repair value. Operation $i$ repairs ordinary fault $i$. Inside a particular editor it proposes enabling label $\pi(i)$, where $\pi$ is a fixed permutation. Each self-edit chooses the smallest missing proposal if it improves on the worst enabled index, replacing that index. A failed attempt leaves the state fixed.

Draw two independent uniform initial sets and independent uniform permutations. Run each editor alone until it stalls. Denote the recipient's final set by $S$, its interface by $\pi$, and the donor's final set by $D$. Copy the smallest label $z$ in $D\setminus S$ if it is smaller than $h=\max S$. Otherwise do nothing. The donor stays unchanged. The recipient keeps its own interface, so the imported operation can propose something different in its new setting.

After an accepted transfer let $T=(S\setminus\{h\})\cup\{z\}$. Allow the recipient to run alone again until it stalls at $U$. There is no additional donor access. A recipient denied the transfer stays at $S$. A recipient given the same operation with further editing disabled stays at $T$. These comparisons separate the direct gain from all subsequent gains. They do not charge for searching the donor or running extra trials.

## An exact test for restarting

A recipient resumes self-editing if and only if

$$
\pi(z)\notin T \quad\text{and}\quad \pi(z)<\max T.
$$

Every retained old operation already proposed either an enabled label or a label above $h$, since $S$ was stalled. The only label lost is $h$, which exceeds the new maximum. Thus none of the old operations can supply the next improvement. The newly imported operation is the only possible cause. The same argument repeats after the next edit, so the chain follows successive images of $z$ until one fails the test.

This gives a simple intervention. Disable only the imported operation's ability to propose further changes while keeping its ordinary repair function intact. In this model the entire post-copy gain disappears.

## A stronger benchmark than either parent

Let $P$ contain the best $k$ distinct labels in $S\cup D$. It is also the best set obtainable from the **entire pre-contact enabled history** of both lineages. Each discarded label was the worst enabled at removal. All $k$ labels at that lineage's endpoint are strictly better, so the discarded label cannot enter the best $k$ of a larger pool containing that endpoint.

Consequently, if $A(U)>A(P)$, some retained operation was never enabled by either lineage before contact. This argument concerns enabled operations. A label may already have been part of the underlying interface. The model has a fixed vocabulary.

The effect is possible exactly when $n-k\ge2$. If only one label is missing, an accepted copy exhausts the [bound on accepted edits](28-lineage-drift.md). For the converse, let $B$ contain the first $k-1$ labels, possibly none. Take

$$
S=B\cup\{k+1\},\qquad D=B\cup\{k\}.
$$

The donor has the identity interface. The recipient swaps $k$ and $k-1$ and fixes everything else. Both start stalled. Copying $k$ activates a proposal for $k-1$, which gives the optimal set and strictly beats the pool. This example has positive probability under uniform sampling.

**The original length bound survives.** Each accepted transfer or self-edit strictly decreases the recipient's maximum. Counting its entire history, even arbitrarily many donor visits cannot produce more than $n-k$ accepted changes under this rule. Contact breaks a local stall while preserving a global limit.

## How often does it happen?

For $n=6,k=3$ each side has 14,400 equally likely starting configurations. The denominator below includes unchanged pairs. Repair weights are $w_j=6-j$.

| Event | Ordered pairs | Share of 207,360,000 |
|---|---:|---:|
| Direct copy improves the recipient | 86,730,120 | 41.826% |
| At least one later self-edit succeeds | 7,358,256 | 3.549% |
| Final set contains a label outside the two terminal sets | 3,220,200 | 1.553% |
| Final repair score beats the best pooled set | 3,067,344 | 1.479% |

Conditional on an accepted copy, 8.48% resume self-editing. Averaged over all pairs, copying adds 4.759 percentage points of ordinary repair probability. Later self-edits add 0.301 points. These are gains on ordinary faults. The study does not measure the recipient's ability to improve unrelated editors.

The program groups donors by final set and recipients by final set, permutation and number of prior edits, weighting every pairing by its exact multiplicity. Through four labels it also scans all ordered pairs directly using a separate score-based implementation. Run **python -B research/horizontal_transfer.py**. The CSV also counts pairs where both endpoints were suboptimal before contact and the recipient reached the optimum.

[Research notes](README.md) · [Previous](32-renewal-selection.md) · [Next](34-donor-choice.md)
