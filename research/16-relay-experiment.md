# 16. Can a student recover a rule without the teacher's convention?

**A synthetic learning experiment.** A student sees records of failed trials and the teacher's retry decisions. A second student sees only new decisions produced by the first. With 24 examples per generation, the second student recovered the exact original rule in 1,198 of 2,048 simulated populations. Shuffling the original decisions among examples reduced that count to 18. The gap measures the information carried by paired examples in a small, specified learning problem.

[Run the experiment](relay_experiment.py) · [Aggregate results](relay_results.csv) · [Identification framework](10-transmission.md)

The learners are exhaustive Boolean classifiers. They do not edit themselves, run language models or decide how to allocate funding. This experiment evaluates one narrow measurement issue in the essay. The proposed agent experiment remains open.

## 1. The task and what the learner knows

Each trial is one of 256 distinct eight-bit contexts. The bits can be read as changed or unchanged conditions after a failure. Two conditions jointly matter. Exactly one of their four joint values blocks retry. The other three allow it. For example, a failure might remain relevant only when neither the input nor the environment has changed.

Each independent population draws a relevant pair uniformly from 28 possible pairs and a blocking cell uniformly from four values. A founder can inspect the two relevant bits in either order. Both orders cost two checks and give identical actions in every context.

The student knows that two bits suffice. It considers all 28 pairs and **all 16 binary truth tables** for each pair. It evaluates 448 candidate programs and chooses one with the fewest action errors. An independent random priority permutation resolves ties. Programs can ignore one or both bits, so the 448 programs implement 298 distinct functions. Tie-breaking is uniform over minimizing programs rather than distinct functions. This inductive bias is part of the experiment.

Checking the order is a separate task. A positive sign means reading the lower-index bit first in the student's chosen pair. A negative sign means reading the higher-index bit first. An order record contains this one sign only. It never reveals which pair to select. Both lookups are represented by a single table index in the implementation. Order is an annotation with no computational effect on the action.

## 2. A two-generation relay

For each sample size $m\in\{12,24,48\}$, generate 2,048 independent populations. Shuffle all 256 contexts without replacement. Use the first $m$ for the founder's demonstrations, the next $m$ for the first student's demonstrations and the remaining $256-2m$ for held-out scoring. Flip each demonstration action independently with probability 0.10 on each transfer. The second student receives only the first student's new demonstrations. No original label, evaluation score or fitted program is passed forward.

Run both founder signs within each population using identical contexts, action noise, tie priorities and fallback draws. The following paired conditions share those random draws.

| Condition | Action channel | Order channel |
|---|---|---|
| Actions only | Matched context and noisy action | No sign |
| Complete log | Same actions | Correct sign |
| Noisy log | Same actions | Each recorded sign flips independently with probability 0.40 |
| Shuffled actions | Permute the noisy founder actions across the first training set, then relay normally | No sign |

A student uses the majority of the available signs, breaking ties or filling an absent record with a fair random sign. The shuffle preserves the first sample's marginal action counts. Accidental correlations can remain, especially in small sets.

## 3. What the two students learned

Balanced accuracy averages the two conditional accuracies for retry and do not retry on held-out contexts. Exact recovery requires agreement with the founder on **all 256** possible contexts, including the training contexts. This stronger diagnostic uses an evaluator's truth table after training and never informs fitting. The true function depends on both bits, so no other pair can represent it exactly.

| Examples per transfer | First exact | Second exact | Second exact, shuffled | Second balanced accuracy | Second balanced accuracy, shuffled |
|---:|---:|---:|---:|---:|---:|
| 12 | 30.37% | 10.94% | 0.34% | 62.28% | 50.22% |
| 24 | 77.59% | 58.50% | 0.88% | 84.81% | 50.34% |
| 48 | 98.49% | 96.83% | 0.54% | 98.92% | 50.08% |

The first three conditions have identical actions by construction. At $m=24$, the paired effect on second-generation exact recovery is 57.62 percentage points. Its Monte Carlo standard error is 1.11 points, calculated from the standard deviation of the 2,048 paired differences divided by $\sqrt{2048}$. A normal approximation gives a pointwise 95% interval of about 55.44 to 59.79 points. This describes seed variation within the specified task distribution. It does not quantify uncertainty about real research agents.

**Recovery after an intermediate error.** Of the 1,198 exact second students at $m=24$, 1,196 had an exact first student and two followed an incorrect first student. The latter group reconstructed the correct function from an imperfect relay. With 12 examples, 11 of 224 exact second students followed an imperfect first student. Endpoint equality alone misses these histories.

## 4. How much of the arbitrary convention survived?

For each matched pair of founder assignments, let $T_g=(Y_g^+-Y_g^-)/2$ for the student's two order signs. Report the mean over populations. An alignment of zero can occur even when both students pick the same order consistently, provided the order is unrelated to the founder.

For the noisy log let $H\sim\mathrm{Bin}(m,0.6)$ count signs that agree with the immediate teacher. Ties have mean zero. A single transfer multiplies expected alignment by

$$
k_m=P(H>m/2)-P(H<m/2).
$$

Independent errors across the two rounds imply $E[T_2]=k_m^2$. The next table compares this prediction with the simulation.

| Examples | First alignment | Second alignment | Predicted second alignment | Second alignment counting only exact rules, with failures scored zero |
|---:|---:|---:|---:|---:|
| 12 | 0.5283 | 0.2778 | 0.2570 | 0.0313 |
| 24 | 0.6870 | 0.4644 | 0.4525 | 0.2778 |
| 48 | 0.8345 | 0.6909 | 0.6993 | 0.6675 |

The raw alignment is exactly zero with no logs and one with complete logs in this paired design. Those two results are implementation checks. In particular, complete logs produce perfect order alignment even when only 10.94% of second students recover the exact rule at $m=12$. If order is used as a marker of functional transmission, readers must also see the joint measure in the final column.

Because the action and order channels are independent by design, their population joint expectation factors into the exact recovery probability times $k_m^2$. A system that chooses its next check adaptively could violate this factorization. An order-dependent stopping rule would be a direct test of that boundary.

## 5. Reproduce or challenge the result

From the repository root, run the following commands with Python and NumPy.

~~~sh
python -B research/relay_experiment.py
python -B research/relay_experiment.py --write
~~~

The first prints the results. The second also regenerates the aggregate CSV. The reported runs used NumPy 2.5.4 and seed 16025 with a separate seed sequence for each sample size and population index. The script checks all 112 possible founder rules on the full noiseless domain, compares vectorized losses with a direct enumeration on a subset, and checks the paired channel invariants.

The CSV reports unconditional proportions. In generation two, exact_both and exact_after_miss partition exact_rule by the first student's status. In generation one, exact_both equals exact_rule and exact_after_miss is zero. The column paired_se uses the shared shuffle control. No inference treats the two founder signs or multiple held-out contexts as independent populations.

The main limitation is structural. The correct hypothesis class is supplied, the representation is fixed, and the learner has no incentive to innovate. Strong transfer here shows that a regularity in paired examples survives a relay under these conditions. It cannot establish recursive self-improvement.

[Research notes](README.md) · [Previous](15-scale.md) · [Next](17-stopping.md)
