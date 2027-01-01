# 35. Which donor maximizes final performance?

A team has a fixed budget for further self-edits after one import. It wants the highest expected ordinary repair score when that budget runs out. [Chapter 34](34-donor-choice.md) showed that the nearest better donor maximizes the number of later edits. For final performance, the decision depends on both the value of the operation and the time left to exploit it.

**With at most one further attempt, choose the best donor.** With more attempts, a weaker donor can win. For linear or geometrically decreasing values, comparing the best donor with the nearest better donor is sufficient for any panel size. A six-label counterexample shows why the shape of the value scale matters.

[Exact decision calculation](donor_policy.py) · [63 settings](donor_policy_results.csv)

## A finite budget

Use the stalled one-operation recipient of Chapter 34. Its current label is $x$ and its own history leaves $b$ unused images of the uniform permutation. Every label below $x$ is unexposed as an input and available as an image. The team sees the donor labels but cannot probe their effects in its own interface before committing. If no donor is strictly better, it keeps $x$. Otherwise it copies one label $z<x$ and has $h$ attempts left. A failed attempt ends the run. The comparison holds the maximum number of attempts fixed and assigns no separate cost to an unused attempt.

Let $V_{b,h}(z)$ be expected final repair weight, before division by the common sum of positive weights. Use $0\le z<b$ and $w_0>w_1>\cdots>w_{n-1}$. The $z$ possible improving images each have probability $1/b$. Each consumes one image and leaves all lower labels available. Hence

$$
V_{b,0}(z)=w_z,\qquad
V_{b,h}(z)=\frac{(b-z)w_z+\sum_{i<z}V_{b-1,h-1}(i)}{b}.
$$

The empty sum is zero. This recurrence gives the optimal policy for arbitrary weights by evaluating all offered labels. It uses only the number of exposed images and the panel, with no access to hidden assignments.

## Why only the extremes can matter

Write $G_{b,h}(z)=V_{b,h}(z)-w_z$ and $\delta_z=w_z-w_{z+1}$. For adjacent labels $z,z+1<b$ and $h\ge1$, subtraction gives

$$
b\big(V_{b,h}(z+1)-V_{b,h}(z)\big)
=G_{b-1,h-1}(z)-(b-z-1)\delta_z.
$$

The first term is the expected future gain if the weaker operation leads to the stronger one. The second is the price of the lower direct value across the remaining failure outcomes. For one attempt the first term vanishes, so every adjacent comparison favors the stronger label.

The gain $G$ is nonnegative since the editor keeps only strict improvements. It also increases weakly with the label index. Indeed for $h\ge1$,

$$
b\big(G_{b,h}(z+1)-G_{b,h}(z)\big)
=G_{b-1,h-1}(z)+(z+1)\delta_z>0.
$$

For $h=0$ it is identically zero. If the adjacent gaps $\delta_z$ are nonincreasing, the right side of the first difference formula increases with $z$. Therefore $V$ is discretely convex. Its maximum over any offered subset occurs at one of its two extreme indices. This conclusion also holds after averaging over a hidden history length when the donor panel is independent of that history given $x$.

## Two small panels

**A weaker donor wins.** Take five labels, weights $(5,4,3,2,1)$, a recipient stalled immediately at 4, and donors 2 and 3. Then $b=4$. With three attempts,

$$
V_{4,3}(2)=23/6,\qquad V_{4,3}(3)=31/8.
$$

The weaker donor wins by $1/24$ in raw weight. With only one attempt, donor 2 wins. Both comparisons evaluate the same final objective.

**An interior donor wins.** Take weights $(20,16,12,11,2,1)$, a recipient stalled immediately at 5, and donors 2, 3 and 4. For four attempts,

$$
V_{5,4}(2)=73/5,\quad V_{5,4}(3)=223/15,\quad V_{5,4}(4)=847/60.
$$

Donor 3 wins. The drop from 3 to 4 is nine times the drop from 2 to 3. Comparing only the two extremes would overlook this option.

## How often does the decision change?

Draw a recipient and two donors independently from Chapter 34's stalled population. Break ties in favor of the stronger donor. Count all panels, including those without an eligible donor. The bonus compares expected final ordinary repair probability under optimal choice with always selecting the best available donor. Both policies have enough attempts to finish.

| Labels | Weights | Choose the weaker donor | Mean bonus |
|---:|---|---:|---:|
| 5 | Linear | 0.1176% | 0.000327 pp |
| 6 | Linear | 0.0565% | 0.000343 pp |
| 16 | Linear | 0.0313% | 0.000053 pp |
| 16 | Geometric | 1.5447% | 0.015278 pp |
| 24 | Geometric | 2.9995% | 0.021849 pp |

The exceptions are real but often small in these populations. Geometric weights $2^{n-1-j}$ assign half of the unnormalized infinite geometric series to the best action, making an extra chance to reach it more valuable. The comparison measures expected scores. An individual recipient can fare worse under the policy with the higher expectation.

Run **python -B research/donor_policy.py**. The program uses rational arithmetic for the recurrence and weights each two-donor panel by its exact founder count. Through eight labels it checks expected values by enumerating all remaining permutations, relabeling unused high images as arbitrary failure outcomes. The CSV's interior count scans all eligible triples for each possible recipient history length and terminal label. It is a count of configurations, separate from the two-donor population averages.

[Research notes](README.md) · [Previous](34-donor-choice.md) · [Next](36-network-transfer.md)
