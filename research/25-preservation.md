# 25. What does it cost to preserve the operation that made an improvement possible?

[Chapter 24](24-editors.md) found that one third of accepted self-edits removed the operation that proposed the winning change. That association leaves a practical question. If a system deliberately keeps the operation, which other capability has to go?

We replayed every self-edit from the same 14,400 starting configurations with a hard capacity of three operations. Protecting the proposer raised the first-round improvement delivered to target editors by 0.534 percentage points relative to greedy replacement. It cost 1.873 points of ordinary repair success. Repeated protection retained a smaller advantage on target editors and did not produce sustained growth.

[Implementation](preservation.py) · [All rounds and policies](preservation_results.csv)

## 1. An intervention on which operation survives

Recall that an editor has three action indices $S$. On ordinary repair tasks action $j$ addresses branch $j$. When modifying an editor it proposes inserting $\pi(j)$ under the fixed interface $\pi$. Ordinary success $A$ weights the six branch indices by $(6,5,4,3,2,1)/21$. A target editor's gain is its increase in $A$. Let $R$ be the mean gain delivered to all 20 common target editors, using the original Chapter 24 evaluator throughout.

Each policy first identifies the same greedy proposal for its current state. If no candidate improves the current editor, stop. Otherwise let $z$ be the winning insertion, $h=\max S$ the least valuable current repair action, and $p=\pi^{-1}(z)$ the proposer. Select a lock for this round only.

| Policy | Lock |
|---|---|
| Greedy | None |
| Protect | The proposer $p$ |
| Other 1 | The nonproposer with the lower insertion label |
| Other 2 | The nonproposer with the higher insertion label |

Remove the greatest unlocked index and insert $z$ only if the new repertoire strictly improves $A$. Otherwise decline the edit. Do not search for a different insertion after a rejection. A lock expires before the next proposal. Each policy uses the same three initial proposal slots and an index comparison to check the replacement. No policy receives a fourth action or information about $R$ during self-editing.

These interventions change how an editor updates **itself**. Its performance on outside editors is always measured with the same unrestricted replacement rule. A change in the evaluation rule would confound the ability of the resulting repertoire with a difference in test conditions.

## 2. Why the two alternative locks control for ordinary performance

Write $S=\{l,m,h\}$ with $l<m<h$. If the lock is not $h$, greedy removal remains possible. If the lock is $h$, the new action replaces $m$ when $z<m$, and the editor otherwise stays unchanged. Thus the immediate repair cost of protecting the proposer relative to greedy is

$$
A_{\rm greedy}-A_{\rm protect}
=\mathbf 1\{p=h\}\frac{h-\max(m,z)}{21}
$$

for a winning insertion $z<h$. The cost is zero for an unchanged greedy editor. It is never negative.

Condition on the initial editor and its menu $\pi(S)$. The assignment of the three menu labels to the action slots is uniform over all six bijections. Each of the three locked policies therefore locks $h$ with probability one third. The three policies have **identical distributions of first-round repair scores and acceptance** within each of the 400 editor-menu strata. The code checks the entire score multisets over the 36 interfaces in each stratum. The identity need not hold in later rounds, when prior choices have changed which states occur.

## 3. First-round results

| Policy | Accepted edits | Ordinary success | Average gain delivered to target editors |
|---|---:|---:|---:|
| Greedy | 11,376 | 61.845% | 11.681 pp |
| Protect | 10,368 | 59.972% | 12.216 pp |
| Other 1 | 10,368 | 59.972% | 11.765 pp |
| Other 2 | 10,368 | 59.972% | 10.873 pp |

The starting values were 50% and 11.845 points. Protecting the proposer performs better on $R$ than either alternative lock at matched first-round ordinary performance. Relative to greedy, it raises $R$ in 2,880 cases, lowers it in 912 and leaves it unchanged in 10,608. These are paired comparisons of fixed interventions. They do not imply that the proposer is always the best action to keep.

## 4. A smaller first step can open a longer path

Take $S=(0,3,5)$ and map $\pi=(0,3,4,5,1,2)$. Action 5 proposes inserting branch 2. Greedy replaces action 5 immediately. Protection removes action 3 instead. The next rows show ordinary success in weighted tests out of 21. A repeated state indicates that no further self-edit is accepted.

| Round | Greedy repertoire | Score | Protected repertoire | Score |
|---:|---|---:|---|---:|
| 0 | (0,3,5) | 10 | (0,3,5) | 10 |
| 1 | (0,2,3) | 13 | (0,2,5) | 11 |
| 2 | (0,2,3) | 13 | (0,2,4) | 12 |
| 3 | (0,2,3) | 13 | (0,1,4) | 13 |
| 4 | (0,2,3) | 13 | (0,1,3) | 14 |

Greedy's menu at round one is $\{0,4,5\}$. No offered insertion can improve $(0,2,3)$. The protected editor still has a low-value slot available for replacement. Inserting action 4 then gives access to insertion 1, which was previously unavailable. The script checks each transition and the stopping states. This example illustrates a change in reachability. It does not imply that the operation originally protected must remain present forever.

## 5. What happens after repeated self-edits?

Every accepted change strictly decreases the sum of the three indices by at least one. The largest possible sum is 12 and the smallest is 3. Hence all trajectories stop after at most nine accepted changes. A rejected change cannot become eligible later in this deterministic setting because the map, state and rule are fixed. Exhaustive replay gives the following terminal values.

| Policy | Ordinary success | Target gain | Reached the best repair set (0,1,2) |
|---|---:|---:|---:|
| Greedy | 65.323% | 11.297 pp | 7,416 |
| Protect | 63.698% | 11.436 pp | 5,456 |
| Other 1 | 63.714% | 11.586 pp | 5,753 |
| Other 2 | 62.841% | 10.540 pp | 4,883 |

Protect finishes with greater ordinary success than greedy in 27 cases, lower success in 2,867 and identical success in 11,506. Its terminal advantage over greedy on $R$ is 0.140 points. Other 1 now exceeds protection on both mean outcomes. All four terminal means of $R$ are below their common initial value. A first-round gain in the ability to improve others is insufficient evidence of persistent improvement.

## 6. Interpretation and reproduction

The opportunity cost here comes from a hard repertoire limit. Protecting a proposal channel competes with another use of the same slot. The comparison does not cover an external archive, an expanding action set, imperfect scoring or a system that can rewrite its evaluation rule. The six branch weights and all interfaces are stipulated. The experiment is a finite counterexample to a general claim that preserving the latest successful operation must always help.

~~~sh
python -B research/preservation.py
python -B research/preservation.py --write
~~~

Each CSV row records a policy and round. Counts of improvements and declines compare against greedy from the same starting configuration at that round. The script verifies strict ascent, capacity, the retained operation, all first-round matched strata and termination for every starting state.

[Research notes](README.md) · [Previous](24-editors.md) · [Next](26-counterfactual.md)
