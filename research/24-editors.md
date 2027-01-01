# 24. Does a better repair program make better repair programs?

An editor accepts a change to its own list of available operations. It now repairs more ordinary targets. Does it also make more useful changes to **other editors**?

In a finite model with 20 possible editors and 720 ways to assign operations, ordinary repair success rose from 50.00% to 61.85% after one self-edit. The average improvement delivered to a target editor fell slightly, from 11.85 to 11.68 percentage points. Of the 11,376 accepted changes, 5,376 increased the ability to improve editors and 6,000 decreased it.

These are exhaustive counts in a constructed program family. Their purpose is to test an inference. A successful self-edit alone cannot establish that an editor has become better at producing the next improvement.

[Executable model](editors.py) · [Results](editors_results.csv) · [Experimental question](04-experiment.md)

## 1. Two kinds of target

**Ordinary program.** A six-branch Boolean program returns one bit per branch. One branch gives the wrong answer. The editor can try exactly three single-branch corrections and compare each with a reference output. Let $S$ denote its three enabled branch indices from $\{0,1,2,3,4,5\}$. An editor fixes a target exactly when the faulty branch is in $S$. The test distribution puts weights $w=(6,5,4,3,2,1)$ on the branches. The repair probability is

$$
A(S)=\frac{1}{21}\sum_{j\in S} w_j.
$$

The script checks the formula by executing all three trial patches for all 64 reference output tables, every fault location and all 20 editors. Different reference tables give the same score since the task is determined entirely by the location of the defect.

**Another editor.** A target editor $F$ also has three enabled operations. When the source uses action $j$ on an editor, it proposes inserting branch $\pi(j)$ into the target's repertoire. The permutation $\pi$ specifies the interface between ordinary actions and editor changes. If the proposed branch is already present, the proposal leaves the target unchanged. Otherwise it replaces the greatest index in $F$. This removal rule favors common faults because the weights decline with index. It is a fixed part of the design.

The source tries all three proposals on separate copies. The evaluator retains the target with the highest $A$, keeping the original if there is no strict improvement. Write $B_\pi(S,F)$ for the resulting target. Each source receives the same number of proposal slots and access to the same exact score. Program evaluation is deterministic. There is no budget advantage from testing duplicates.

The ability to improve editors is the average change in their repair success,

$$
R_\pi(S)=\frac{1}{20}\sum_F [A(B_\pi(S,F))-A(F)].
$$

This implements the nested comparison in Chapter 4 under very strong evaluator access. It measures improvements on a known finite distribution, without an out-of-distribution or blind generalization claim.

## 2. Retention and rollback

For each pair $(S,\pi)$, let the editor operate on a copy of itself. One branch keeps $S'=B_\pi(S,S)$. The rollback branch restores $S$. Both start from exactly the same search. Compare $A(S')-A(S)$ and $R_\pi(S')-R_\pi(S)$ with the same interface and common target editors. Only the three-action repertoire changes. The algorithm that evaluates candidates, the test distribution and the interface remain fixed.

For every interface give each of the 20 initial editors equal weight. For every initial editor give each of the 720 permutations equal weight. A uniform interface is a sensitivity model. It is not an estimate of how interfaces in deployed AI systems are distributed.

| Cases | Count | Repair before | Repair after | Mean target gain before | Mean target gain after |
|---|---:|---:|---:|---:|---:|
| All | 14,400 | 50.00% | 61.85% | 11.85 pp | 11.68 pp |
| Accepted | 11,376 | 47.56% | 62.55% | 12.15 pp | 11.95 pp |
| Unchanged | 3,024 | 59.18% | 59.18% | 10.69 pp | 10.69 pp |

The ordinary increase is partly built into the acceptance rule. Its size depends on which useful proposals are reachable. The sign of the change in $R$ is unrestricted by that rule. The small negative mean combines sizeable groups with opposite signs. The revised editors still improve their targets on average.

**A distinct-target check.** In each pair remove both the old and new editor from the common target set, removing the shared identity once when unchanged. Evaluate both branches on the same remaining targets. The mean change in the target gain is −0.222 percentage points across all cases and −0.281 points among accepted edits. This removes direct overlap with the source identities. The target family and scoring rule are still familiar.

## 3. Two one-step examples

Write a permutation as the sequence of insertion labels assigned to actions 0 through 5. The target-gain numerator below sums repair gains in units of one weighted test across 20 targets, so its denominator is $20\times21=420$.

| Interface | Self-edit | Repair numerator out of 21 | Target-gain numerator out of 420 |
|---|---|---:|---:|
| (0,1,2,3,5,4) | (0,1,5) to (0,1,4) | 12 to 13 | 66 to 65 |
| (0,1,2,4,3,5) | (0,3,5) to (0,3,4) | 10 to 11 | 48 to 54 |

In the first example action 5 enables insertion of branch 4. The editor uses that action and removes action 5 in the process. Its next menu offers branch 5 in place of branch 4. In the second example action 3 enables the winning insertion of branch 4 and survives. The new action 4 also enables insertion of branch 3.

## 4. How often does the winning operation disappear?

For an accepted edit, let $h=\max S$ be the removed action and $z$ the branch inserted. The operation that produced the change disappears exactly when $\pi(h)=z$. Conditional on $S$ and its menu $\pi(S)$, the winning insertion depends only on that menu and $S$. The three assignments of its preimage are equally likely. Therefore

$$
P(\text{winning operation lost}\mid\text{accepted})=\frac13.
$$

The same argument gives $1/k$ with $k$ enabled actions whenever the removed index is determined independently of the within-menu assignment and the winning label is unique. The probability says how often that operation is lost, not how damaging the loss will be.

| Among accepted edits | Cases | Mean change in target gain | Increased | Decreased |
|---|---:|---:|---:|---:|
| Winning operation lost | 3,792 | −1.658 pp | 1,188 | 2,604 |
| Winning operation kept | 7,584 | +0.517 pp | 4,188 | 3,396 |

The two groups have identical average ordinary repair gains. Operation loss predicts the direction of the mean change here, but it is neither necessary nor sufficient for a decrease. The comparison is conditional on which operation was dropped. A direct preservation intervention would be needed to estimate what saving the operation would accomplish at fixed capacity.

## 5. Two controls on the interface

**Identity.** With $\pi(j)=j$, a self-editor only proposes actions it already possesses. All 20 self-edits leave the source unchanged even though these editors can improve other targets. The capacity to improve an unfamiliar editor does not imply access to a useful change in one's own repertoire.

**Fresh interface.** Freeze the outputs of self-editing and redraw the evaluation interface uniformly, using the same redraw for both branches. For every fixed three-action editor, each insertion menu occurs in exactly $3!\,3!=36$ permutations. Thus $E_{\pi_{\rm new}}[R_{\pi_{\rm new}}(S')-R_{\pi_{\rm new}}(S)]=0$ for every pair. The original result depends on the shared interface between revision and later work. Randomizing that mapping removes the association by symmetry.

## 6. Reproduction and limits

~~~sh
python -B research/editors.py
python -B research/editors.py --write
~~~

The first command prints six summaries and two examples. The second regenerates the CSV. The script independently checks proposal scores by executing the repair routine, counts accepted and rolled-back cases, verifies the conditional one-third identity and tests the two interface controls. The CSV uses probability units for gains and their differences.

This experiment edits a small list inside a fixed algorithm. It cannot establish that agents autonomously invent editing procedures or that the long-run feedback threshold in [Chapter 9](09-feedback.md) has been crossed. The relevant next comparison is between changes that preserve the operation responsible for an improvement and changes that discard it, charging both for the capacity they use.

[Research notes](README.md) · [Previous](23-noisy-funding.md)
