# 19. Can a diagnostic pay for itself by also teaching the student?

A teacher spends two queries to decide whether to keep an inherited check order. It now knows enough about one context to supply an extra training example. What happens if it gives that example to its student?

**Independent validation.** In a new set of 32,768 paired synthetic populations, an adaptive teacher that retained this example achieved 19.22% exact rule recovery. Keeping the inherited order achieved 17.95%. Discarding the example after using it to choose the order achieved 18.04%. These are averages for a prespecified mixture of the two environments in [Chapter 18](18-environment.md).

![Estimated exact recovery across mixtures of stable and reversed input frequencies. Reuse beats both fixed choices between about 22% and 64% reversal probability.](validation.png)

The shading marks where the **estimated means** favor reuse over both fixed orders. It is not a confidence band. The lines interpolate the same two sets of conditional results. They are not independent experiments at every point on the horizontal axis.

## 1. Freeze the comparison before changing the sample

Chapter 18 estimated a 46.66% break-even probability of environmental reversal for two fixed orders. We chose $s=0.4666$ for a fresh comparison before generating the validation sample. The new runs use seed 19071, independent of the earlier 8,192 blocks. This is an internal simulation check using the same learner and task generator. It cannot validate the model against an external population.

Each block generates a founder, a fitted first student, paired stable and reversed second-generation contexts, and a separate diagnostic context. The blocking rule, input distributions, 10% action noise, fitting algorithm and budget of 30 queries per teacher follow Chapter 18. Each policy uses the same candidate contexts, label errors and program tie priorities within a block. Only the second transfer changes across policies.

| Policy | Queries for diagnosis | Order for subsequent examples | Diagnostic record supplied to the student |
|---|---:|---|---|
| Inherit | 0 | Inherited | No |
| Reverse | 0 | Opposite | No |
| Pilot | 2 | Lower observed cost, inherit on ties | No |
| Reuse | 2 | Same as pilot | Yes |
| Reuse, fixed | 2 | Inherited | Yes |
| Discard, fixed | 2 | Inherited | No |

Both diagnostic bits are read even if one would have sufficed for a decision. They determine how many bits each order would have needed on this context. For reuse, the fitted teacher supplies its own action on that context with the usual independent 10% label noise. There is no oracle label. The extra record requires no new bit query. Its storage, transmission and the student's cost of fitting another example are outside the budget. The student receives only input-action pairs and no explicit order label.

## 2. Results by environment

Exact recovery means matching the founder on every one of the 256 possible inputs. The mixture column uses $0.5334$ times the stable result plus $0.4666$ times the reversed result.

| Policy | Stable | Reversed | Fixed mixture | Mean examples in mixture |
|---|---:|---:|---:|---:|
| Inherit | **22.01%** | 13.30% | 17.95% | 21.45 |
| Reverse | 14.46% | **20.85%** | 17.44% | 20.01 |
| Pilot | 19.84% | 15.98% | 18.04% | 21.51 |
| Reuse | 20.90% | 17.30% | **19.22%** | 22.51 |
| Reuse, fixed | 21.37% | 13.19% | 17.55% | 21.01 |
| Discard, fixed | 20.25% | 11.85% | 16.33% | 20.01 |

When the environment is known, a fixed policy wins in each of these two cases. A teacher that knows only the mixture can benefit from gathering and retaining local evidence. This comparison does not optimize over all possible sampling policies.

### What replicated?

The reversal in which fixed convention wins replicated. Its precise crossing moved. In the new sample, reversing instead of inheriting changes recovery by −7.556 points under stability and +7.550 points after reversal. The new crossing is 50.02%. At the originally chosen mixture, reversal trails inheritance by 0.51 points. Keep the old mixture for the comparison to avoid choosing a new test point after observing that difference.

For two policies $P,Q$ define $d_0,d_1$ as the differences of their stable and reversed recovery probabilities. A crossing occurs at $-d_0/(d_1-d_0)$ when signs differ. Applying this formula to reuse versus each fixed policy gives an estimated advantage over both from 21.82% to 64.47% reversal probability. The interval is descriptive and depends on the two environmental distributions, budget and learner.

## 3. Separate the effect of the record from the effect of the decision

In each block $i$ compare two policies using

$$
D_i=(1-s)(Y_{i,0}^{P}-Y_{i,0}^{Q})+s(Y_{i,1}^{P}-Y_{i,1}^{Q}),
$$

where $Y$ is an exact-recovery indicator. Estimate the standard error as the sample standard deviation of $D_i$ divided by $\sqrt{32768}$. This preserves both policy and environment pairing. The following intervals use a normal approximation with a Bonferroni multiplier of 2.773 across the nine mixture contrasts in the CSV. They quantify simulation noise for the fixed mixture. They do not cover the crossing estimates or model misspecification.

| Mixture contrast | Difference in percentage points | Approximate simultaneous 95% interval |
|---|---:|---:|
| Pilot minus inherit | +0.09 | [−0.14, +0.31] |
| Reuse minus inherit | +1.27 | [+1.02, +1.53] |
| Reuse minus reverse | +1.78 | [+1.48, +2.08] |
| Reuse minus pilot | +1.18 | [+1.03, +1.34] |
| Reverse minus inherit | −0.51 | [−0.83, −0.19] |

The pilot alone has an uncertain advantage over inheritance at the chosen mixture. Reuse and pilot choose identical orders, consume identical query budgets and relay identical ordinary records. They differ only in whether they pass on the diagnostic record. This isolates the contribution of that extra record, including its effect on the fitted program.

The two fixed diagnostic controls provide another decomposition. Starting from full-budget inheritance, reserving two queries and discarding the result costs 1.62 points. Relaying the diagnostic without changing the order recovers 1.22 points. Using its cost comparison to choose the order adds 1.67 points. The three changes sum to the 1.27-point net gain, up to rounding.

## 4. Interpretation and a boundary

The diagnostic is also an example of the method in use. A teaching system that omits diagnostic records can pay for information twice, once to select its own procedure and again to train its successor. Here a single record contributes most of the net gain along the pilot-to-reuse comparison.

The experiment does not show that diagnostic records are unusually informative. A new ordinary example at the same marginal cost might do equally well. To distinguish record content from quantity, a subsequent test should compare the retained record with a fresh example and with a label-permuted control, explicitly charging any additional queries.

## 5. Reproduction

~~~sh
python -B research/validation.py
python -B research/validation.py --write --plot
~~~

[Code](validation.py) · [All 45 rows](validation_results.csv) · [Research notes](README.md) · [Previous](18-environment.md)

The first command prints policy means and paired contrasts. The second regenerates the table and figure with NumPy and Matplotlib. A blank reference denotes a policy mean. Contrast rows subtract the named reference. Checks enforce one extra record for reuse at each order and agreement of the two additive decompositions within every block.
