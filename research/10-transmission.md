# 10. Did the student inherit the method or rediscover it?

Two students can independently learn to check failed experiments. Agreement with a teacher then tells us little about the route of acquisition. A more informative question is whether changing **which of two equally useful procedures the teacher demonstrates** changes the student's later decisions.

This note separates three estimands. Each requires different assumptions.

| Question | Observable contrast | Interpretation |
|---|---|---|
| Does exposure change adoption? | Demonstrations versus matched controls | Effect on use of the method |
| Does the particular demonstration matter? | Randomized version A versus B | Effect on the distribution of behavior |
| How often was the version faithfully transmitted? | Excess agreement with random assignment | Copying probability only under a specified channel model |

## 1. A study with observable variants

Construct tasks with two equally informative checks that must both run before a retry decision. Variant A checks the data conditions first. Variant B checks the execution conditions first. Show the same failures, final decisions, costs and explanations in both arms. Change only the order of the checks. Counterbalance presentation order separately from execution order. Use fresh task names and cases where one check alone would give the wrong answer. An independent pilot should establish an equivalence margin for cost and accuracy before the main test.

Randomize independent training groups to A, B or a matched control without a usable demonstration. For the transfer arms let $Z=+1$ denote A and $Z=-1$ denote B. Use balanced assignment. On unseen tasks, blinded raters code the complete routine as $Y=+1$ or $-1$ by execution order. Score missing, failed, incomplete and ambiguous routines as $Y=0$ under a prespecified rule. Record those subcategories separately. An observed order without the correct retry decision is insufficient. Use one prespecified probe per group for the simple probability model, or average bounded scores within groups for inference.

Let $p_z(y)=P(Y=y\mid Z=z)$ and let $p_C$ be the control distribution. The effect of offering a random demonstration on adoption is

$$
D= \frac{1}{2}\sum_{z\in\{-1,1\}} [1-p_z(0)]-[1-p_C(0)].
$$

The signed alignment contrast is

$$
T=E[ZY]=\frac{E[Y\mid Z=+1]-E[Y\mid Z=-1]}{2}.
$$

A universal preference for checking data first cancels in expectation. Conditioning on successful users after assignment can undo this advantage. Keep the zeros in both denominators. A positive $T$ concerns the demonstrated distinction. It does not establish that the useful part of the routine was inherited, that a model copied internal representations, or that the resulting editor improved.

## 2. What randomization alone identifies

Assume consistency, no interference between groups and random assignment. Let $Y_+,Y_-$ denote the two potential outcomes, with a common prespecified coupling of task and training randomness. Let $\theta=P(Y_+\ne Y_-)$. Randomization identifies the marginals but leaves their joint distribution unknown.

**Proposition.** With outcomes $-1,0,+1$, the sharp bounds over all couplings are

$$
\underbrace{\frac12\sum_y |p_+(y)-p_-(y)|}_{L}
\ \le\ \theta\ \le\
1-\underbrace{\max\{0,\max_y[p_+(y)+p_-(y)-1]\}}_{\text{unavoidable agreement}}=U.
$$

**Proof.** No coupling can match more than $\min(p_+(y),p_-(y))$ at each label. Match this much on the diagonal. The two residual distributions have disjoint supports and can be paired arbitrarily. This attains $L$. For the other direction, at least $p_+(y)+p_-(y)-1$ must coincide at label $y$. At most one label can force a positive overlap. Place that forced mass on its diagonal, then route the remainder off the diagonal. To see feasibility, let $s$ be the remaining total. Each residual row mass is at most $s$ minus the corresponding column mass. Any two or more rows together can reach every column. These are all the capacity conditions for a bipartite flow, so the remaining mass can be assigned with no further matches. This attains $U$.

Since $Y$ ranges from $-1$ to $+1$, $|T|\le L$. Equality need not hold. A teacher can change whether students perform a routine without shifting the average signed order. For example, $(0.4,0.2,0.4)$ versus $(0.1,0.8,0.1)$ in outcome order $(-1,0,+1)$ gives $T=0,L=0.6$.

These bounds concern **behavior changed by assignment**. If the two versions change motivation, task difficulty or access to resources, the effect can travel through those channels too. In stochastic systems even the fraction of changed individuals depends on the coupling. Report the distributional distance $L$ directly.

## 3. When does alignment measure transmission?

Suppose a common fraction $c$ of students exactly reproduces the assigned variant. Everyone else draws from the same arbitrary distribution $b$, independent of assignment. This distribution permits nonuse and strong preexisting preferences.

$$
p_z(y)=c\,\mathbf1\{y=z\}+(1-c)b(y).
$$

Then $T=c$, $L=c$, and $p_+(0)=p_-(0)$. Conversely, for these three outcomes, equal zero rates and $T\ge0$ suffice for **compatibility** with this model. Subtract $T$ from each arm's assigned cell. The residual masses agree cell by cell, are nonnegative and sum to $1-T$. Divide by $1-T$ to recover $b$ unless $T=1$, when the background is unobserved. Compatibility cannot prove the latent mechanism.

Allow a transmitting student to invert the assigned order with probability $e\le e_{\max}<1/2$, always performing both checks. Then $T=c(1-2e)$. Let $A=1-p_+(0)=1-p_-(0)$ and $M=(E[Y\mid+]+E[Y\mid-])/2$. The sharp interval is

$$
T\le c\le\min\left\{\frac{T}{1-2e_{\max}},\ A-|M|\right\}.
$$

**Proof.** Inversion gives the first upper bound. The background has total nonzero mass $A-c$ and signed mass $M$, so $A-c\ge |M|$. Conversely, for any allowed positive $c$, take $e=(1-T/c)/2$ and give the background unconditional masses $(A-c\pm M)/2$ for the two signs and $1-A$ for zero. Normalizing by $1-c$ constructs the channel when $c<1$. At $c=1$ there is no residual background. At $T=0$ only $c=0$ is possible under this error bound. Unequal zero rates, negative $T$ or an empty interval reject the population model. With sample data assess uncertainty before rejecting it.

## 4. A worked example

| Assigned version | Student B | No complete routine | Student A |
|---|---:|---:|---:|
| A | 0.10 | 0.20 | 0.70 |
| B | 0.50 | 0.20 | 0.30 |
| No demonstration | 0.15 | 0.60 | 0.25 |

Adoption rises from 40% to 80%, so $D=0.40$. The two signed means are 0.60 and −0.20, hence $T=0.40$. Randomization alone gives $\theta\in[0.40,1]$. Exact copying with a common residual distribution fits $c=0.40$. With inversion at most 20%, $M=0.20$ tightens the upper limit from $2/3$ to $0.60$. The same observed table supports transmission rates from 40% to 60% under that channel family. The control group need not equal the residual population of noncopiers.

A different experiment could yield $D=0,T=1$ if everyone already uses the method and perfectly follows the demonstrated order. Conversely $D=1,T=0$ if controls never use it and all exposed students learn the routine but choose the same order independently. The two contrasts answer different questions.

## 5. Sampling uncertainty and leakage

For $n$ independent groups per assigned variant, the difference of group means divided by two has a two-sided Hoeffding radius

$$
r_T=\sqrt{\log(2/\alpha)/n}.
$$

Each of $2n$ independent terms in the contrast has range length at most $1/n$. The bound follows by summing squared range lengths. At 95% confidence and $n=400$ the radius is about 0.096. Multiple tasks within one group do not increase $n$.

For simultaneous coverage of all six arm probabilities, use $r_p=\sqrt{\log(12/\alpha)/(2n)}$ by a union bound. A conservative outer confidence set for $\theta$ is $[\max(0,\hat L-3r_p),\min(1,\hat U+2r_p)]$. Each of the three absolute differences changes by at most $2r_p$, and the forced overlap changes by at most $2r_p$. This interval and the one for $T$ each have their own error budget. Split the budget to report them jointly.

If unrelated leakage can shift the signed contrast by at most $\eta$, a conservative lower bound on positive transmission under the inversion model is $\max(0,\hat T-r_T-\eta)$. The bound on leakage is a sensitivity assumption. Use sham demonstrations, randomized filenames, isolated caches and independently scored decision logs. An order preference that survives removal of every allowed teaching channel is evidence against the intended interpretation.

## 6. From one transfer to two

Randomize the founder's variant, train a student, then train a second student from the first student's behavior alone. Denote the resulting bounded labels by $Y_1,Y_2$. Under a linear conditional mean $E[Y_2\mid Y_1,Z]=b_2+k_2Y_1$ with no extra founder dependence,

$$
T_2=E[ZY_2]=k_2 E[ZY_1]=k_2T_1.
$$

This follows by conditioning and using $E[Z]=0$. The ratio is unstable near $T_1=0$. Estimate $k_2$ independently by randomizing the relay demonstrations, then test $T_2-k_2T_1$ in fresh groups. A direct founder effect $dZ$ adds $d$ to the contrast. Nonlinear response or omitted relay information can produce a residual too. A failed product test alone cannot diagnose leakage.

Finally, evaluate editing quality separately using [the common-target design](04-experiment.md). A faithfully transmitted convention can be useless. A valuable procedure may survive while its arbitrary ordering convention disappears.

[Exact checks and examples](transmission.py) · [Research notes](README.md) · [Previous](09-feedback.md) · [Next](11-reconstruction.md)
