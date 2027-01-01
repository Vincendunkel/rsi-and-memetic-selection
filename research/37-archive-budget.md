# 37. Can teams preserve discoveries under a fixed deadline?

In [Chapter 36](36-network-transfer.md) a shared archive reached more solutions, with no deadline on its tests. Here each team can test at most one operation and broadcast at most one result per round. With six labels and two rounds after initial sharing, the live network solves **29.37%** of initially unsolved groups. An archive that gives priority to the same live search solves **35.76%** and preserves every live success.

The two policies have the same capacity. They use different amounts of it. Across all three teams the average number of fresh tests rises from 1.48 to 1.76. The archive also needs memory.

[Verification code](archive_budget.py) · [Results by deadline](archive_budget_results.csv)

## A common clock

Use any finite number of teams, each with one operation and its own fixed interface. Let $s_i$ be team $i$'s label after it stalls alone. Start with all $s_i>0$. In one initial broadcast, everyone receives the seed labels. This is the first complete-network update of Chapter 36, since the seeds are already stalled. The deadlines below count **subsequent** rounds. Team $i$ already knows its seed cannot improve.

In every round a team can test one previously untested positive label below its own seed. It can broadcast an improving result or signal no improvement. All messages arrive at the end of that round. Tests are deterministic. A previously recorded result can be read without another trial. The objective is to discover label zero anywhere by the deadline. Stop counting fresh tests as soon as a round finds zero.

* **Live.** Start all live states at the best seed. If the live label is new to that team, test it. Otherwise use its cached result and leave the slot idle. The next live label is the better of the current population minimum and the team's proposal on its current label.
* **Replay.** Maintain the same live states. Prioritize any fresh test required by the live update. Otherwise test the largest eligible untested label in the shared archive. Store all improving results, even ones the live update discards.
* **Lowest first and highest first.** Each team always tests its smallest or largest eligible untested archived label, respectively. Neither reserves a slot for the live search.

The archive starts with all seeds. Eligibility for a team requires that the input be below its own original seed. The policies are public and deterministic. Every team can reconstruct which input each other team tested from the shared history. A single result per team suffices, including when replay uses a saved live result and tests a different input. A failure can be recorded as returning the input itself.

## A guarantee at every deadline

The live and replay policies have identical simulated live labels initially. Suppose they agree at the start of a round. Every required live input is in the archive since it came from a seed or an improving result. The team either knows the corresponding output or uses its reserved slot to learn it. Both policies then apply the same live update. Induction gives identical live trajectories until replay finds zero or completes the archive.

Every live discovery has therefore already been observed by replay at the same deadline or earlier. If the archive finishes first, Chapter 36's reachability argument covers all future live outcomes. The guarantee is pointwise and holds without a distribution on interfaces. Extra archive trials can improve the best result but cannot displace a required live trial. A deadline stated in actual total trials instead of parallel rounds removes this argument.

## A sharp bound on the time to exhaust an archive

Let $S=\max_i s_i$. Assume each team with an eligible untested input uses its slot. With full broadcast, **at most $S-1$ testing rounds** suffice to find zero or exhaust the archive, under any such ordering. If there are no eligible tests, no testing round is needed.

Choose a team $a$ with seed $S$. Write $B_i(t)$ for the number of eligible untested inputs just before round $t$, and $N_i(t)$ for the number of distinct newly archived positive labels below $s_i$ contributed during the round. Then

$$
B_i(t+1)=\max(0,B_i(t)-1)+N_i(t).
$$

Initially $B_a\ge B_i$ for every team. A newly archived label below $s_i$ is also below $S$, so $N_a(t)\ge N_i(t)$. The inequality persists. Whenever anyone has work, team $a$ tests a fresh label. It has at most $S-1$ possible positive inputs. Once everyone is idle the archive cannot grow.

For sharpness, take seeds $S$ and $S-1$ with $S\ge2$. The first team fixes $S$ and maps $j$ to $j-1$ for $1\le j<S$, completing the cycle with $0\mapsto S-1$. The other team uses the identity. Only one new lower label can be produced per round. Zero first appears in round $S-1$.

## Equal averages can conceal different winners

The calculation retains the 19,443,408,769 initially unsolved ordered groups from the six-label study. The last two columns compare success on the same groups at the same deadline.

| Rounds | Policy | Reach zero | Mean fresh tests | Extra successes over live | Live successes lost |
|---:|---|---:|---:|---:|---:|
| 1 | Live | 27.969% | 1.423 | 0 | 0 |
| 1 | Highest first | 27.969% | 1.423 | 1,052,362,320 | 1,052,362,320 |
| 2 | Live | 29.375% | 1.477 | 0 | 0 |
| 2 | Replay | 35.763% | 1.763 | 1,242,086,760 | 0 |
| 2 | Lowest first | 35.763% | 1.763 | 1,245,028,440 | 2,941,680 |
| 2 | Highest first | 36.040% | 1.777 | 1,388,502,144 | 92,487,792 |
| 4 | Replay | 36.990% | 1.812 | 1,193,890,842 | 0 |

The equal first-round rates have a symmetry explanation. Conditional on a team's initial stalled path, every untested label below its seed has the same probability of mapping to zero. The independently drawn hidden interfaces remain independent given the paths. All three archive rules and live search test once at every team with an eligible seed. Their chances of finding zero in that round coincide, although they need not solve the same instances.

At two rounds, highest first gives the largest average among these four policies. Replay is the option with a guarantee for each group. The calculation does not optimize over all adaptive policies.

Run **python -B research/archive_budget.py**. The script groups equivalent interfaces as in Chapter 36, enumerates unordered triples and restores their ordered multiplicities. It checks the live and archive endpoints against the previous chapter's separate algorithms, the backlog bound, the per-round capacity and the replay comparison. In cases with no eligible input the recorded first round has zero fresh tests.

[Research notes](README.md) · [Previous](36-network-transfer.md) · [Next](38-trial-allocation.md)
