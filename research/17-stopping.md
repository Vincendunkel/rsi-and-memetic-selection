# 17. An arbitrary convention becomes useful under a query budget

When a teacher can stop after one check, the order of two logically interchangeable checks changes how many examples it can teach. Does that change what a second student learns?

In a paired experiment with 4,096 synthetic populations, reversing the order left both fitted programs identical in every population when each teacher delivered 20 examples. With a budget of 30 bit queries per teacher, the two schedules produced exact second-generation recovery rates of **21.95% and 9.86%**.

[Experiment code](stopping.py) · [Aggregate CSV](stopping_results.csv) · [Preceding experiment](16-relay-experiment.md)

## 1. The intervention

Reuse the Boolean learner from Chapter 16. It selects a pair of bits and a four-entry decision table by minimizing training errors with randomized tie priorities. Every teacher must query at least one bit. It queries the second bit only when changing that bit could change the action after the first observation. The script verifies this test for every input, both orders and all 448 programs by flipping the potentially unread bit.

The founder permits retry unless both relevant bits are zero. Choose the pair uniformly, then randomly assign one bit probability 0.75 of being one and the other probability 0.25. The remaining six bits are independent fair coins. All draws are independent across examples and the two teaching rounds, with replacement. The task is fixed within each population.

The high-probability bit is more likely to settle the founder's decision immediately. Label the convention that checks its **index position within the sorted pair** first as F, and the reverse convention as S. The assigned position is preserved when the student selects a different pair. As a result, F need not actually be faster for a particular fitted student. The intervention sets the order externally. It does not train the learner to discover the faster order.

For example, if the founder uses bits 2 and 6 and bit 6 is frequently one, F means higher index first. A student selecting bits 3 and 5 would check bit 5 first under F. It receives no direct indication that bit 6 mattered to the founder.

## 2. What the budget pays for

Each teacher processes an ordered stream of candidate contexts. It emits the longest complete prefix whose query costs fit the budget. A terminal incomplete example emits no label. Count only queries belonging to completed examples in the CSV. Any unused remainder is at most one query in the budget arms. There is no skipping expensive examples or revisiting the stream. The first teacher is the founder. The second teacher is the fitted first student.

The learner receives the full input context and an action independently flipped with probability 0.10. The intervention charges only collection of teacher decisions. Context storage, learner fitting and student evaluation are outside the query budget. This is a model of an annotation bottleneck. It cannot establish equal total compute efficiency.

Both schedules see the same candidate streams, action noise and tie priorities within a population. The second student has no first-round records. Its input contexts can coincide by chance with earlier examples. The evaluator compares the fitted rule with the founder on all 256 inputs. Uniform accuracy weights those inputs equally, independent of their frequency in the demonstration stream.

## 3. Expected supply of demonstrations

Let $q$ be the probability that a teacher needs a second query on an independent context. Each label costs one or two queries. With $b$ queries left, the expected number of complete labels obeys

$$
m_0=0,\qquad m_1=1-q,\qquad
m_b=1+(1-q)m_{b-1}+q m_{b-2}\quad(b\ge2).
$$

The characteristic roots of the homogeneous equation are $1$ and $-q$. Adding the linear particular solution and matching the two initial values gives

$$
m_b=\frac{b}{1+q}-\left(\frac{q}{1+q}\right)^2[1-(-q)^b].
$$

At $b=30$, the founder's expected output is 23.960 examples under F and 16.959 under S. The simulated means were 23.994 and 16.974. The same formula applies conditionally to a fitted teacher after recalculating $q$ from its own decision table and input distribution. The code checks the formula against the recurrence through 60 queries, including the deterministic endpoints.

## 4. Four schedules at equal query capacity

In the two-letter code, the first letter specifies the founder's teaching order. The second specifies the first student's teaching order.

| Schedule | First examples | First student exact | Second examples | Second student exact | Uniform accuracy of second student |
|---|---:|---:|---:|---:|---:|
| FF | 23.99 | 45.04% | 23.58 | **21.95%** | 77.44% |
| FS | 23.99 | 45.04% | 18.72 | 14.38% | 74.36% |
| SF | 16.97 | 30.32% | 23.05 | 14.87% | 73.89% |
| SS | 16.97 | 30.32% | 19.22 | 9.86% | 71.69% |

Relative to SS, FF produced an exact second student in 584 additional paired populations and lost exact recovery in 89 others. The mean difference is $(584-89)/4096=0.12085$. Its paired Monte Carlo standard error is 0.00605. A pointwise normal 95% interval is approximately 10.90 to 13.27 percentage points. This measures simulation uncertainty under the stated data-generating process.

Let $Y_{ij}$ indicate exact second-generation recovery under orders $i,j$. The paired interaction is

$$
E[Y_{FF}-Y_{FS}-Y_{SF}+Y_{SS}]\approx0.02563
$$

with standard error 0.00342. Combining both interventions produced a gain about 2.56 percentage points larger than the sum of their separate gains relative to SS. The fitting algorithm never changes. A positive interaction can arise through example supply and the nonlinear chance of learning a correct rule.

## 5. Controls and interpretation

**Fixed example count.** Both teachers emit exactly 20 examples. Under either order the first and second students recover the exact rule in 37.65% and 15.04% of populations, respectively. The founder averages 24.97 queries under F and 34.97 under S. Because the order never changes an action on a given context, equal prefixes and equal tie priorities imply identical fitted programs by induction. The script checks program identity in each generation. These arms are CC and CC_slow in the CSV.

**Matched prefixes.** In RR, at each transfer truncate both streams at the smaller feasible length for the same current teacher. The two orders produce identical labels on the retained prefix. Query counts in RR refer to the F order for that prefix. Second-generation recovery is 9.84%. Its closeness to SS here is incidental. Under a fixed count or a matched prefix, the two orders agree exactly within a population.

The mechanism operates through which records fit. Sample size and the distribution of the stopping prefix can both change. Attributing the entire effect to an extra independent example would require a separate randomized sample-size intervention.

**Consequence for transmission tests.** Chapter 10 recommended variants with equivalent costs. Here the variants have identical truth tables yet very different expected costs. A pilot that checks only accuracy would miss this. Measure per-example query usage under the actual input distribution before using an ordering convention as a neutral marker. If different teams face different frequencies of the two conditions, the convention favored by one budget can reverse in another environment.

## 6. Reproduction

~~~sh
python -B research/stopping.py
python -B research/stopping.py --write
~~~

The first command prints the table and paired diagnostics. The second also regenerates the CSV. The experiment uses seed 17003 and separate population indices. The table's difference_vs_SS and paired_se columns use the SS arm as the paired comparator. Programs, truth tables and the fitting routine come from [relay_experiment.py](relay_experiment.py).

Several task features differ from Chapter 16, including context frequencies, replacement and the loss used for reporting. Only within-study contrasts isolate the order intervention. No result here measures a change in the ability to design better research methods.

[Research notes](README.md) · [Previous](16-relay-experiment.md) · [Next](18-environment.md)
