# 52. How long can two institutions coexist in a finite population?

[Chapter 51](51-institution-stability.md) found local stability in a deterministic population, with a slow mode that takes millions of rounds to halve. With **64 project slots**, only 158 of 4,096 simulated populations still had both rules after 256 rounds. By round 1,024 every run had lost one rule.

For any fixed finite number of slots, eventual loss occurs with probability one under the copying assumptions below. The numerical times depend on the parameters. The proof does not give a useful practical deadline.

[Simulation](finite_institutions.py) · [Counts and intervals](finite_institutions_results.csv)

## Replace proportions by individual assignments

Use $N$ slots. Keep the same parameters as Chapter 51. Each unfinished project has handoff probability $h=0.0614$. Half of handoffs redraw the research approach. A new coordinated group C spends its first round in setup with probability 0.05. Independent groups I start research immediately. Each project has a conditional probability of success that persists until completion or a fresh draw. Trial outcomes are independent conditional on the project states.

Each completed project opens a new task. Each unfinished project selected for handoff keeps its task. Both types of vacancy independently sample the rule of a uniformly chosen finishing group, with replacement. If nobody finishes, sample from the population at the beginning of the round. This fallback is an explicit finite-population choice. A handoff can preserve the old approach even if the incoming rule changes. There is no external entry of institutional rules.

**Loss of a rule** means no slot carries that assignment rule. Projects can still use research approaches first chosen under the lost rule. A population containing only C or only I can therefore keep changing its approaches without restoring the other rule.

## Eventual loss and the order of limits

Conditional on the completion outcomes, suppose $k$ of $N$ projects finish. With probability $h^{N-k}\ge h^N$, all unfinished projects also vacate their slots. Let $p$ be C's share in the parent pool, including the fallback case. The chance that every new group gets the same rule is

$$
p^N+(1-p)^N\ge 2^{1-N}.
$$

Consequently each round has conditional probability at least $\epsilon_N=h^N2^{1-N}$ of reaching a single rule. If $\tau$ is the first round with only one rule, including round zero,

$$
P(\tau>t)\le(1-\epsilon_N)^t,\qquad E[\tau]\le1/\epsilon_N.
$$

Independence across rounds is unnecessary. The bound is uniform over the unfinished tasks and their histories. The single-rule sets are absorbing because no new rule enters.

Now initialize slots independently from the mixed deterministic stationary state. Write $B_N(t)$ for the probability both rules remain after $t$ rounds. Then

$$
\lim_{N\to\infty}\lim_{t\to\infty} B_N(t)=0,\qquad
\lim_{t\to\infty}\lim_{N\to\infty} B_N(t)=1.
$$

The first identity follows from absorption. For the second, fix any finite horizon. At initialization empirical averages converge to their stationary values. Conditional on the current slots, independent trial and handoff draws have empirical-average variance of order $1/N$ for bounded observables. Once the parent share is computed, the independent new assignments have the same variance bound. The completion share is a continuous ratio near the positive stationary completion mass, and the probability of using the fallback tends to zero. Induction over the fixed horizon gives convergence to Chapter 51's update. One can use its failure moments, retaining one additional moment per remaining round. Both limiting rule masses are positive, proving the second identity.

This argument gives no uniform approximation over horizons that grow with $N$.

## How the simulation starts

The main runs sample the beginning of a round from the deterministic stationary occupancy distribution. This accounts for the fact that slow projects occupy slots longer. Set $x=0.586883204353$, the coordinated share of **starts**. Let $F_j$ denote a fresh distribution of project success probabilities $p$. Use the inherited measure $H=F_x(1/w_x-1)$ of [Chapter 50](50-institution-mix.md) per unit fresh flow. For rule $j$ with setup probability $\theta_j$, the relative occupancy weights are

$$
\text{setup}=\theta_j,\qquad
\text{research}=\frac{1-h\theta_j}{h+(1-h)p}.
$$

Multiply their sum by the rule's share of starts and the measure $F_j+H$, then normalize across rules. The program samples by rejection from an equal mixture of $F_j$ and $F_x$. The inherited multiplier is at most one since $w_x\ge1/2$. The total occupancy weight is at most $1/h$. This gives a valid rejection bound. For comparison the CSV includes a second initialization with all slots starting fresh. Neither initialization conditions on both rules being present.

## What the runs show

Each row uses 4,096 independent simulated populations initialized from stationary occupancy. The middle columns give counts with both rules. The last column is the fraction with only C at the final observation, including a 95% Wilson interval for Monte Carlo uncertainty.

| Slots | At start | After $N$ rounds | After $4N$ rounds | After $16N$ rounds | C only at $32N$ |
|---:|---:|---:|---:|---:|---:|
| 8 | 4,026 | 1,956 | 136 | 0 | 58.45% (56.93–59.95%) |
| 24 | 4,096 | 2,321 | 172 | 0 | 58.20% (56.61–59.73%) |
| 64 | 4,096 | 2,414 | 158 | 0 | 59.08% (57.57–60.56%) |

The similarity between these fractions and the starting C share does not establish neutral selection. The deterministic invasion advantages were below one part per million. A few thousand simulations cannot resolve an effect of that size from fixation fractions alone. The intervals capture simulation variability under the specified model and do not include uncertainty about actual institutions.

Run **python -B research/finite_institutions.py**. Seeds are set separately by slot count and initialization. Checks cover stationary completion shares, the absorbing boundaries, conservation of the number of runs and a two-slot case with known one-step probabilities. Eliminating absorbed runs from further simulation is exact for the recorded rule counts.

[Research notes](README.md) · [Previous](51-institution-stability.md) · [Next](53-procedure-feedback.md)
