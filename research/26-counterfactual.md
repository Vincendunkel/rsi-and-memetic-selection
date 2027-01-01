# 26. Would the old editor have made the next improvement anyway?

A program changes itself twice. The second change works. How much of that second gain required the first change to the editor?

In the [finite program family](24-editors.md), a revised editor delivered **1.782 percentage points more** repair improvement than its predecessor on a copy of the revised target. On targets different from both versions it delivered **0.222 points less**. Selecting only successful second rounds changed the sign of the latter comparison.

[Executable comparisons](counterfactual.py) · [All nine summaries](counterfactual_results.csv) · [Proposed experimental design](04-experiment.md)

## 1. A paired intervention

Use the same original 20 three-action repertoires and 720 operation mappings as Chapter 24. Every editor can try three proposals. The evaluator accepts only a strict gain in ordinary repair probability $A$, measured over the same six weighted branch faults. Every target is a separate copy. The action map, evaluation, removal rule and proposal budget stay fixed.

For each starting editor $S$ and map $\pi$, let $T=B_\pi(S,S)$ be the first self-edit, including unchanged cases. Let

$$
D(E,F)=A(B_\pi(E,F))-A(F)
$$

measure how much editor $E$ improves target $F$. The experiment executes all four combinations for every starting configuration. Entries below are gains in percentage points, measured relative to the unedited target in each column.

| Editor making the change | Original target $S$ | Revised target $T$ |
|---|---:|---:|
| Original $S$ | 11.845 | 1.214 |
| Revised $T$ | 10.774 | 2.996 |
| Revised minus original | −1.071 | **+1.782** |

The second round on a lineage delivers $D(T,T)$. Its counterfactual is $D(S,T)$, where the first change remains in the target but the actor is restored. Both branches therefore face exactly the same remaining opportunities. On average 1.214 of the 2.996 points were attainable by the ancestor on the new target. The difference is a paired effect in this program family, not a claim that each successful trajectory can be divided into those proportions.

The interaction between actor and target version is

$$
I=[D(T,T)-D(S,T)]-[D(T,S)-D(S,S)].
$$

It averages +2.853 points. The revised editor has an advantage specifically on its own revised target. This can happen when an action that was useful for the original problem has already been applied and a new action becomes useful for the next step.

## 2. Count the cases where the new version is necessary

| Could the old editor improve $T$? | Could the new editor improve $T$? | Configurations |
|---|---|---:|
| No | No | 9,504 |
| No | Yes | 2,592 |
| Yes | No | 576 |
| Yes | Yes | 1,728 |

A positive second gain occurs in 4,320 cases. In 2,592 of those, or 60%, the predecessor would have made no improvement under the same rules. Conversely, in 576 cases the first edit closed off all the improvements that its predecessor could have made on the new target. These comparisons refer to the two specified editors and their allowed operations. Other algorithms may find additional changes.

Comparing gain sizes, the revised editor does better in 2,880 cases, ties in 10,848 and does worse in 672. The counts differ from the table because both editors can succeed by different margins.

## 3. The exact contribution of a newly available operation

Let $F$ be any fixed target repertoire. Define the improvement in weighted test units from proposing insertion $j$ as

$$
g_F(j)=
\begin{cases}
0,&j\in F,\\
\max(0,\max F-j),&j\notin F.
\end{cases}
$$

An accepted self-edit replaces one action, so its insertion menu loses one label $a$ and gains one label $b$. The two common labels have best gain $c$. The old and new editors achieve $\max(c,g_F(a))$ and $\max(c,g_F(b))$ respectively. Subtraction gives

$$
21[D(T,F)-D(S,F)]=(g_F(b)-c)_+-(g_F(a)-c)_+.
$$

Only improvements beyond the best shared option affect this comparison. The code checks the identity on both original and revised targets for all 11,376 accepted self-edits. If the editor remains unchanged, the contrast is zero by construction.

### Two cases with opposite conclusions

**A new possibility within the lineage.** Take $\pi=(0,1,3,4,5,2)$. The first edit changes $(0,4,5)$ to $(0,2,4)$. The ancestor cannot improve the latter. The new editor reaches $(0,2,3)$. Yet across all 20 common target editors the sum of gains falls by six weighted test units.

**A lost possibility within the lineage.** Take $\pi=(0,2,1,4,5,3)$. The first edit changes $(1,4,5)$ to $(1,2,4)$. The ancestor can next reach $(1,2,3)$, while the new editor stays put. Its gain summed across the common target panel nevertheless increases by 16 weighted test units.

## 4. How selecting success stories changes the result

For each original and revised pair, remove both source identities from the 20-editor test panel. Test both actors on the remaining common targets. For unchanged cases, remove the single identity once. Both actors then give identical results. All comparison targets share the model's evaluation distribution. These are different repertoires within the same family.

| Configurations included | Count | Effect on revised target | Effect on distinct targets |
|---|---:|---:|---:|
| All starts | 14,400 | +1.782 pp | −0.222 pp |
| First edit accepted | 11,376 | +2.255 pp | −0.281 pp |
| Positive second gain by revised editor | 4,320 | +6.892 pp | **+0.200 pp** |

The last row selects trajectories using a result achieved by the revised editor. It omits the 576 cases in which only the predecessor would have succeeded. It is a valid description of those successful trajectories and a biased way to estimate the intervention's effect across all starts.

## 5. What would count as stronger evidence?

Record the full starting cohort before any retention or publication decision. At each round preserve the old actor and give it a copy of the same revised target as the new actor. Record both editors' gains, including failures. Test them separately on unrelated editors and on a held-out task distribution. A positive within-lineage comparison supports a local feedback mechanism. A broader claim needs evidence that the change transfers beyond the particular sequence of edits that produced it.

The two-step effect here is compatible with the [finite stopping proof](25-preservation.md). All accepted changes reduce a bounded integer potential. A better next step can occur even when an indefinitely growing trajectory is impossible.

~~~sh
python -B research/counterfactual.py
python -B research/counterfactual.py --write
~~~

The CSV uses probability units, so multiply gains by 100 for percentage points. The script checks the two menu differences and independently sums the disjoint target panel. The source of variation is the complete set of finite configurations with uniform weights. No sampling confidence intervals or extrapolation to real research agents are implied.

[Research notes](README.md) · [Previous](25-preservation.md) · [Next](27-menu-drift.md)
