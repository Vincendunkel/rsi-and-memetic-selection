# 36. Can an extra communication link prevent a discovery?

Three teams have finished searching independently. Each can now copy a neighbor's current operation or improve its own. In the six-label model, **33.57% of initially unsolved groups reach the optimum on a directed ring**, compared with **30.88% under complete communication**. A single extra link can help some groups and hurt others. Which operation reaches a particular team first matters.

[Paired enumeration](network_transfer.py) · [Results for two through six labels](network_transfer_results.csv)

## The update rule

Each team uses [one enabled operation](34-donor-choice.md). Independently draw a uniform initial label and uniform permutation $\pi_i$ for each team. Run each alone until it stalls. Write $s_i$ for its terminal label and set $x_i(0)=s_i$. Lower labels are better. In each synchronous round team $i$ keeps the best of its current label, its proposal and the labels sent by its incoming neighbors.

$$
x_i(t+1)=\min\big(\{x_i(t),\pi_i(x_i(t))\}\cup\{x_j(t):j\to i\}\big).
$$

Proposals use the label held at the **start** of the round. Each team stores one current operation and keeps its original interface. There are no new founders. We compare the ring $A\to B\to C\to A$, the ring plus $A\to C$, and all six directed links on exactly the same starts.

On any fixed graph each nonstationary round reduces the integer sum of labels by at least one. Consequently there are at most $\sum_i s_i$ changing rounds. At a fixed point $x_i\le x_j$ on every edge $j\to i$. Strong connectivity forces consensus. A common label $z$ is stable exactly when $\pi_i(z)\ge z$ at every team. Several such labels can exist.

## Two minimal examples for the three-team comparison

In both examples A and B have identity interfaces. Tuples list labels in A, B, C order. The initial labels are already stalled.

**A link prevents discovery.** Start at $(1,2,3)$. C swaps 0 and 2 and fixes everything else.

| Round | Ring | Ring plus A to C |
|---:|---|---|
| 0 | (1, 2, 3) | (1, 2, 3) |
| 1 | (1, 1, 2) | (1, 1, 1) |
| 2 | (1, 1, 0) | (1, 1, 1) |

On the ring C receives 2 long enough to propose 0. With the shortcut C immediately adopts 1. Consensus at 1 is permanent. The ring eventually reaches consensus at 0.

**A link enables discovery.** Start at $(2,3,4)$. C swaps 0 with 2 and 1 with 3. On the ring C adopts 3 and then produces 1, permanently skipping 2. With the shortcut C adopts 2 and produces 0. Both results spread to all teams. These examples use the smallest label counts giving the respective strict differences in the exhaustive comparison below.

## Holding the teams fixed

Exclude groups with an initial zero because they already have the optimum and it must spread. For six labels this leaves 19,443,408,769 of the 80,621,568,000 ordered starts. The last two columns compare **final labels**, including changes between two suboptimal outcomes.

| Protocol | Reach zero | Better than ring | Worse than ring |
|---|---:|---:|---:|
| Ring | 33.566% | 0 | 0 |
| Ring plus A to C | 32.671% | 5,293,144 | 184,563,514 |
| All directed links | 30.876% | 14,533,272 | 553,624,086 |
| Shared archive | 36.990% | 682,768,806 | 0 |

The direction of the average difference is a finite calculation. The examples establish that graph inclusion alone gives no universal ordering of individual runs. They do not imply that sparse communication always improves expected outcomes.

## What preserving alternatives changes

Give every team access to a shared archive initially containing all $s_i$. For each archived label $z$, team $i$ may test $\pi_i(z)$ on a copy when $z\le s_i$. That restriction prevents a team from testing a starting operation worse than its own pre-contact state. Store every strictly better result and retain the original. Continue until no new label appears. This protocol allows more storage and potentially more tests. It is a benchmark for what is reachable under these extra permissions.

Construct a directed graph **on labels** with an edge from $z$ to $\pi_i(z)$ whenever $\pi_i(z)<z\le s_i$. The final archive consists exactly of the labels reachable from the seeds. Every new entry follows an edge, and processing each entry under every eligible interface traverses every reachable edge. The final minimum is independent of test order.

Every label adopted under the live update is in this closure. The seeds are present, copying moves an existing label, and an improving local proposal follows an eligible edge since $x_i(t)\le s_i$. Induction proves the claim. Thus the archive's minimum weakly beats every live schedule using the same improving moves. If archived labels can be relayed without adoption and each eligible test eventually occurs, any strongly connected communication graph realizes the same closure. Connectivity still affects delays.

The difference is experimentally testable. Keep the teams and interfaces fixed and vary whether a superseded operation can still be forwarded and tested. Track both the best label and the number of trials and messages needed to find it. The table does not price those resources.

## Verification

Run **python -B research/network_transfer.py**. Each team is grouped by its stalled label and the vector of improving proposals at or below that label. Larger inputs cannot be tested in either protocol. Replacing a failed proposal by the current label leaves the update unchanged. The program weights all triples by their exact founder multiplicities and checks the archive bound on each. Through four labels it also compares the entire joint outcome distribution with a calculation retaining the full permutations.

[Research notes](README.md) · [Previous](35-donor-policy.md) · [Next](37-archive-budget.md)
