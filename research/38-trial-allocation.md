# 38. When should the next trial go to a team less likely to succeed?

Two tests remain for the entire network. One team has a one-in-three chance of finding the optimum immediately. Another has a one-in-four chance. In the example below, trying the second team first gives a **13/24** chance of success by the deadline, compared with **1/2** for the first. A useful intermediate result can make a third team productive again.

This reversal can occur even though a simple rule favoring immediate success performs almost as well on average in the small populations studied here.

[Decision program](trial_allocation.py) · [Exact probabilities](trial_allocation_results.csv)

## Count total trials

Keep the shared archive from [Chapter 37](37-archive-budget.md). Replace parallel rounds with a single budget of $h$ tests across all teams. Each result is known before the next choice. Charge one unit for testing one untried input at one team. Storage, coordination and communication are free. The objective is to find label zero within the budget.

We now observe the **raw output label** of every test, including a failed proposal. Only an output strictly below the input becomes available as a new operation. An output that fails the test still reveals something about the remaining permutation. Decisions use these observations and pre-contact histories. The hidden assignments of untested inputs remain unknown.

## Decision state

Team $i$ starts at stalled label $s_i>0$ after $\ell_i$ successful solo edits and a failed attempt. By [Chapter 34](34-donor-choice.md), its number of unused images is $b_i=n-\ell_i-1$. Every positive label below $s_i$ is available both as an untried input and as an unused image. The archive $A$ initially holds all stalled labels.

Maintain the following variables for each team.

* $U_i$ holds its untried positive inputs below $s_i$.
* $W_i$ holds its unused positive images below $s_i$.
* $b_i$ counts all remaining images, including zero and any images at least $s_i$.

Before success, zero remains an unused image at every team. The $b_i-1-|W_i|$ high images can be grouped together because none can improve any eligible input. Conditional on the observed assignments, each remaining permutation is uniform on its unused slots. Adaptive choices made from the observations preserve this property.

A legal action $(i,z)$ has $z\in A\cap U_i$. Remove $z$ from $U_i$ and reduce $b_i$ by one. If the result is $y\in W_i$, remove that image and add it to $A$ only when $y<z$. Write $D_y$ for this updated state and $D_H$ for a high output. With $V_h(D)$ the optimal probability of finding zero,

$$
V_h(D)=\max_{(i,z)}
\frac{1+\sum_{y\in W_i}V_{h-1}(D_y)+(b_i-1-|W_i|)V_{h-1}(D_H)}{b_i}.
$$

Use zero when no trial remains or no input is eligible. The numerator's one counts immediate success. The formula follows by conditioning on the next image and optimizing the remaining trials in each resulting state. With a single test left, choose the eligible team with smallest $b_i$.

## A reachable reversal with two tests left

Use five labels. A stalls at 3 after one successful solo move from 4. B and C stall immediately at 4. Initially only B and C can test label 3. Let B test 3 and return 1. Then let A test 1 and fail, returning either 1 or 2. Both histories have positive probability. The archive now contains 1, 3 and 4.

| Team | Unused images including zero | Legal inputs | Immediate chance |
|---|---:|---|---:|
| A | 2 | None | No trial available |
| B | 3 | 1 | 1/3 |
| C | 4 | 1, 3 | 1/4 |

If B tests 1, every failure leaves only C available. Total success probability is $1/3+(2/3)(1/4)=1/2$.

If C tests 3, its four equally likely images are 0, 1, 2 and 3. Zero solves the task. Image 2 makes input 2 available at A, where one of the two remaining images is zero. Images 1 and 3 leave a best final chance of one in three. Thus

$$
P(\text{success})=\frac14\left(1+\frac12+\frac13+\frac13\right)=\frac{13}{24}.
$$

Testing 1 at C would also give $1/2$. The advantage comes from the combination of team and input. C's intermediate result makes a previously idle team useful.

Starting before either shared trial, the optimal four-test probability for these histories is $215/288$. Greedy choice with the larger eligible input first gives $71/96$. The program verifies both fractions by replaying the policies on all $3!\,4!\,4!=3456$ hidden completions. Ties between teams use only the observed state.

## How often does planning help?

Use the three independent stalled founders of Chapter 36, conditional on no initial zero. Average over their stalled labels and solo trajectory lengths with the [exact founder counts](donor_choice.py). Both greedy policies first minimize $b_i$ among eligible teams. They break ties by preferring the largest or smallest eligible input across those teams, then by a fixed ordering of observed states.

| Total tests at six labels | Optimal | Greedy, largest input | Greedy, smallest input |
|---:|---:|---:|---:|
| 1 | 19.81002% | 19.81002% | 19.81002% |
| 2 | 29.83247% | 29.83247% | 28.963% |
| 3 | 35.06827% | 35.06827% | 34.750% |
| 4 | 36.10096% | 36.10022% | 35.93103% |

At four tests, the advantage over the better greedy policy is about **0.00074 percentage points**. A large conditional difference in a particular decision state can contribute little to the population mean.

Across three to six labels and one to four tests, no initial group strictly requires choosing a team with lower immediate success probability on the very first trial. The counterexample occurs after shared results have changed the available inputs. This finite observation leaves the general first-trial question open.

Run **python -B research/trial_allocation.py**. The program uses rational arithmetic for the decision recursion and the population weights. The CSV's last column counts initially unsolved ordered starts for which every choice maximizing the immediate chance is strictly inferior under optimal continuation. The study treats the interface model as known. Computing the full decision tree can itself be costly.

[Research notes](README.md) · [Previous](37-archive-budget.md) · [Next](39-frontier-speed.md)
