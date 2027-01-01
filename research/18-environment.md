# 18. When should a student abandon an inherited convention?

A research procedure can transmit the right decision rule together with a check order suited to yesterday's conditions. If the conditions change, should the next teacher preserve that order, reverse it, or spend some of its teaching budget learning the local costs?

In 8,192 paired synthetic populations, preserving the founder's order improved exact recovery by 7.17 percentage points in a stable environment. Reversing it improved recovery by 8.19 points after a particular distribution shift. A short diagnostic helped after the shift. A longer diagnostic provided more useful information but consumed enough budget to erase its estimated net advantage.

[Simulation](environment.py) · [All 16 conditions](environment_results.csv) · [Earlier cost model](17-stopping.md)

## 1. Change the environment, keep the rule

Use Chapter 17's two-bit Boolean rule. Retry unless both relevant bits are zero. The other six bits are independent fair coins. At the first transfer one relevant bit equals one with probability 0.75, the other with probability 0.25. The founder checks the more frequently positive bit first. A one there resolves the decision immediately. The first student receives as many complete examples as fit in 30 bit queries, with independent 10% action noise. It fits a two-bit program by minimizing training errors.

Now freeze that student and let it teach a second student. In the stable environment the input probabilities stay unchanged. In the reversed environment the two relevant probabilities swap. The blocking rule and the marginal probability of retry, $1-0.75\times0.25=0.8125$, stay fixed. This intervention moves information between the two inputs without changing the base rate of the action.

Inherit means keeping the founder's convention of querying the lower or higher index first within the fitted pair. Reverse means using the opposite index order. A wrong first student may have chosen other bits or a different truth table. The convention therefore need not be fast for every student. **The order is imposed experimentally.** This study does not show that a learner spontaneously inferred it.

## 2. Pay for deciding whether to switch

Each second-round teacher has 30 queries. Neither fixed policy sees a diagnostic. A pilot of size $k$ reads both fitted bits on each of $k$ fresh local contexts, costing $2k$ queries. Those two values and the teacher's own truth table suffice to compute how many queries either order would have used. Choose the order with lower total observed cost, retaining the inherited order on ties. No pilot label is passed to the next student. The remaining $30-2k$ queries fund ordinary teaching.

A matched discard condition reserves the same $2k$ queries but always inherits. It identifies the value of using pilot information at fixed remaining capacity. The contrast with full-budget inheritance includes the price of gathering that information.

In each independent block, both environments share a first student. All second-round policies share underlying input draws, label noise and fitting tie priorities. The two environments transform common uniform draws using their respective bit probabilities. Pilot contexts are separate from demonstration contexts. The second learner sees only the emitted context-action pairs. Exact recovery requires equality with the founder over all 256 contexts.

## 3. Results

| Policy | Stable examples | Stable exact | Reversed examples | Reversed exact |
|---|---:|---:|---:|---:|
| Inherit | 23.45 | 22.50% | 19.06 | 13.93% |
| Reverse | 18.74 | 15.33% | 21.47 | 22.12% |
| Pilot 1 | 22.47 | 20.45% | 20.40 | 16.80% |
| Pilot 2 | 20.93 | 18.95% | 19.49 | 16.13% |
| Pilot 4 | 17.81 | 15.19% | 16.87 | 13.62% |

The first student is exact in 46.44% of blocks. All rows include imperfect first students. Conditional on an exact first student, a one-context pilot switches only when the inherited first bit is zero and the other bit is one. This has probability $0.25^2=0.0625$ in stable conditions and $0.75^2=0.5625$ after reversal. Across all fitted students the simulated switching rates are 15.33% and 40.97%, respectively. The difference illustrates why conditioning on exact intermediate programs changes the estimand.

### A decomposition after reversal

For any pilot, let $P,D,H$ denote the exact-recovery probabilities under the pilot, its matched discard condition and full-budget inheritance. Then $P-H=(P-D)+(D-H)$. The first term values the decision made with the pilot. The second measures the effect of taking capacity away from ordinary teaching.

| Pilot contexts | Information effect | Capacity effect | Net effect | Paired SE of net effect |
|---:|---:|---:|---:|---:|
| 1 | +4.24 pp | −1.37 pp | +2.87 pp | 0.27 pp |
| 2 | +4.59 pp | −2.39 pp | +2.20 pp | 0.25 pp |
| 4 | +5.32 pp | −5.63 pp | −0.31 pp | 0.19 pp |

The four-context net estimate is close to zero. Its approximate pointwise 95% interval spans zero. The information effect is specific to this cost-minimizing rule. More information need not help if a rule uses it poorly, or if a higher record count fails to improve functional fidelity.

## 4. How common must reversal be?

Suppose a program must choose between the two fixed policies before learning whether the environment changes. Let $s$ be the probability of the particular reversal studied here, independent of the first student's quality. Write $\Delta_0,\Delta_1$ for reverse minus inherit in stable and reversed conditions. The expected contrast is

$$
\Delta(s)=(1-s)\Delta_0+s\Delta_1.
$$

When $\Delta_0<0<\Delta_1$, the break-even point is $s_*=-\Delta_0/(\Delta_1-\Delta_0)$. Substitution gives **46.66%**. The paired delta-method standard error is 1.54 percentage points. Specifically, for block contrasts $d_{i0},d_{i1}$, divide the sample standard deviation of

$$
\frac{-\hat\Delta_1 d_{i0}+\hat\Delta_0 d_{i1}}{(\hat\Delta_1-\hat\Delta_0)^2}
$$

by the square root of the number of blocks. This uses both outcomes from each block and keeps their covariance. The threshold compares only two fixed policies. [Chapter 19](19-validation.md) keeps this mixture for an independent comparison and reports a revised crossing estimate of 50.02%. A policy that reads local evidence can outperform both in some mixtures. That possibility requires a separate comparison on independent runs.

## 5. Scope and reproduction

The environmental change swaps two marginal frequencies in a known synthetic task family. The payoff is the probability of exact rule recovery after two transfers. It excludes teacher training, storing contexts, compute outside the query budget and downstream economic value. A change in task semantics or correlated noise could alter the results.

Run from the repository root with Python and NumPy.

~~~sh
python -B research/environment.py
python -B research/environment.py --write
~~~

The first command prints the CSV to standard output and the break-even estimate to standard error. The second also regenerates the checked-in table. Seed 18035 and the block index determine independent random streams. The code verifies the one-context switching rule on all relevant pairs and input patterns, checks the environment swap and verifies that each teaching stream stops at the longest affordable prefix. Reported uncertainty describes Monte Carlo variation in this model.

[Research notes](README.md) · [Previous](17-stopping.md) · [Next](19-validation.md)
