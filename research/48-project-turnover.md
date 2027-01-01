# 48. Does the reversal survive a fixed research budget?

Yes, when the budget fixes the number of simultaneous projects and a funder can abandon unfinished tasks. In a four-lab model, each unfinished project faces a probability $h$ of being stopped at the end of a round. **The rule favored when rare changes at about 6.23% per round.** Below the threshold a coordinated entrant has the advantage. Above it an independently choosing entrant has the advantage.

This is a local comparison near a stationary resident population. The advantage is small near the transition. At 10% stopping probability the independent rule's expected replacement factor in a coordinated resident population is about 1.00078.

[Calculation](project_turnover.py) · [Twelve stopping probabilities](project_turnover_results.csv)

## How a rule gets another slot

Normalize a large deterministic population of project slots to mass one. Each slot supports one group of four labs. A group employs either coordinated assignment C or independent choices I from [Chapter 47](47-institution-growth.md). C spends one additional setup round with probability 0.05. Let $D_j$ be the total duration under rule $j$ if allowed to finish, including setup, and $G_j(z)=E[z^{D_j}]$.

At the end of a round, completed projects vacate their slots. Each unfinished project, including one in setup, is independently stopped with probability $0<h\le1$. Stopped projects leave no result. All vacancies go to new projects in proportion to the rules' shares of **that round's completions**. A new group copies the assignment rule and starts a fresh task. Completion mass is positive near either stationary resident studied here.

The funder counts completed projects and can discard unsolved ones. This changes the objective from the [single continuing lineage](42-route-lottery.md) that must finish every level before proceeding.

## Completion, occupancy and reproduction

Set $z=1-h$. A project taking $s$ rounds must survive $s-1$ stopping decisions. Its eventual completion probability and mean occupied rounds are

$$
q_j=\sum_{s\ge1}P(D_j=s)z^{s-1},\qquad
L_j=\sum_{t\ge0}P(D_j>t)z^t=\frac{1-zq_j}{h}.
$$

Thus $q_j=G_j(z)/z$ for $z>0$, with $q_j=P(D_j=1)$ at $h=1$. The occupancy formula follows by summing the geometric series through $D_j-1$ before taking the expectation.

In a stationary population using only rule $j$, the mass at age $t$ before its next round is $P(D_j>t)z^t/L_j$. New starts per round equal $1/L_j$ and completions per round equal

$$
Y_j=\frac{q_j}{L_j}=\frac{h q_j}{1-z q_j}.
$$

Each completion therefore funds $1/q_j$ new starts on average, including replacement of stopped projects. A rare rule $k$ completes with probability $q_k$ and faces the resident's funding ratio to first order. Its expected replacement factor is

$$
R_{k\mid j}=\frac{q_k}{q_j}.
$$

For a direct derivation, let $v_t$ be the mass of new rare starts. Its linearized recurrence has kernel $P(D_k=s)z^{s-1}/q_j$ at lag $s$. Variations in the funding ratio multiply the already small rare completion mass and only enter at second order. The kernel sums to $R_{k\mid j}$. Above one the renewal equation has a growing exponential solution. Below one, a finite seed gives finite total descendant mass by the geometric series over generations. This establishes the invasion criterion without claiming global convergence or finite-population fixation.

## Why there is a single threshold

For $0<h<1$, comparison of $q_C$ with $q_I$ is equivalent to comparison of $G_C(1-h)$ with $G_I(1-h)$. Chapter 47 proved that the break-even probability of an extra coordination round increases strictly with the transform argument $z$. Here $z$ is survival through an unfinished round. There it was set by reproduction under unlimited expansion.

With delay probability 0.05 the two rules tie at $h$ between 0.06234491 and 0.06234492. Since $Y_j$ increases strictly with $q_j$ at fixed $h$, the rule that can invade also has greater stationary output per slot when run alone.

| Stop after an unfinished round | C output per slot | I output per slot | Replacement factor for I entering C |
|---:|---:|---:|---:|
| 1% | 0.84985 | 0.82837 | 0.999696 |
| 5% | 0.85217 | 0.84949 | 0.999817 |
| 10% | 0.85446 | 0.86025 | 1.000775 |
| 50% | 0.86478 | 0.89048 | 1.015724 |
| 100% | 0.87083 | 0.90547 | 1.039773 |

At $h=1$ the institution only counts first-round results. At the opposite limit, $h\downarrow0$, both $q$ values approach one but output behaves differently. By monotone convergence $L_j$ tends to the mean uninterrupted duration. C retains positive output and I tends to zero. The stationary age distribution for I cannot be normalized at exactly zero stopping probability.

## Does higher output mean faster cumulative research?

A stopped task disappears from this funder's queue. If its solution is a prerequisite for future research, a replacement cannot simply be counted as progress past the missing step. The calculation predicts which rule earns more slots under the stated accounting. Measuring progress on mandatory tasks also requires tracking their identities, unfinished work and what survives reassignment.

Run **python -B research/project_turnover.py**. The program sums the first 6,000 age classes with a geometric bound on omitted occupancy. It checks the stationary flow identities, compares the linearization with small positive entrant masses and brackets the threshold. The numerical rates use the same underlying task distributions as Chapter 47.

[Research notes](README.md) · [Previous](47-institution-growth.md) · [Next](49-mandatory-tasks.md)
