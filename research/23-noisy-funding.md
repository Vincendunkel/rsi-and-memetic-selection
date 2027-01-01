# 23. What if funders see only one trial?

[Chapter 22](22-fixation.md) gave funders the conditional probability of successful teaching. In practice a project may be evaluated once. A perfect score and a zero are then common, and there may be no successes anywhere.

For two competing projects, a single evaluation per project can **reverse the predicted direction of selection**. Under the numerical inputs used here, reuse has a better than even chance of fixation above a 16.61% reversal frequency if funders know the conditional rates. With one trial each, the threshold rises to 21.82% under either of two symmetric fallback rules. The formulas below explain why.

[Solver](noisy_funding.py) · [78 numerical cases](noisy_funding_results.csv) · [Underlying learning experiment](19-validation.md)

## 1. Rate, realized score and allocation are three different things

Let $i$ of $N$ projects use diagnostic reuse and the rest inherit the original order. Conditional on a common environment, a reuse trial succeeds with probability $p$ and an inheritance trial with probability $q$. Use the two pairs of conditional rates estimated in Chapter 19. Projects draw fresh independent trials given the environment. Every project gets $m$ trials. The aggregate success counts satisfy

$$
U\sim\mathrm{Bin}(mi,p),\qquad V\sim\mathrm{Bin}(m(N-i),q),\qquad U\perp V.
$$

If $U+V>0$, draw $N$ successor slots independently, each assigned to reuse with probability $U/(U+V)$. The offered weights are the realized counts. This assumes each successful trial buys an equal opportunity. It does not model a panel ranking project reports or rewarding one winner regardless of its margin.

With no successes, compare three institutional choices in interior states.

| Rule | What happens when all trials fail? |
|---|---|
| Hold | Keep the present $i$ reuse projects and $N-i$ inheritance projects. |
| Lottery | Draw the next count from a binomial with probability $i/N$. |
| Incumbent | Give all slots to the original inheritance policy. |

As in Chapter 22, stop the contest when either policy occupies all slots. No lost policy returns. The incumbent rule applies only during competition.

Write $B_j(z)$ for the probability of $j$ successes in $N$ draws at probability $z$ and $R_{ij}$ for the fallback row. The conditional transition is

$$
P_{ij}=\sum_{u+v>0}P(U=u)P(V=v)B_j\left(\frac{u}{u+v}\right)
+(1-p)^{mi}(1-q)^{m(N-i)}R_{ij}.
$$

Average these rows over environments with weights $1-s,s$ before solving for fixation. Substituting the ratio of expected counts inside the binomial would discard evaluation noise. At fixed $N$ and positive rates, the law of large numbers recovers Chapter 22 as $m$ increases without bound.

## 2. One-step selection with a symmetric fallback

Hold and lottery have the same conditional mean after an empty round. Set $x=i/N$, $A=mi$, $B=m(N-i)$, $f(z)=1-p+pz$ and $g(z)=1-q+qz$. Then

$$
E[X_{t+1}-x\mid i,p,q]=
\frac{mi(N-i)}{N}(p-q)\int_0^1 f(z)^{A-1}g(z)^{B-1}\,dz.
$$

**Proof.** On a nonempty round, the share change is $[(1-x)U-xV]/(U+V)$ in expectation over slot draws. Replace the reciprocal by $\int_0^1 z^{U+V-1}\,dz$. Independence and differentiation of the probability generating functions give an integrand

$$
(1-x)Ap f^{A-1}g^B-xBq f^A g^{B-1}.
$$

The two outer coefficients $(1-x)A$ and $xB$ both equal $mi(N-i)/N$. Factor the common powers and use $pg-qf=p-q$. The fallback contributes zero expected change. This proves the identity.

Within one environment, expected share growth has the sign of $p-q$. Different trial budgets reweight environments through the integral. The incumbent rule subtracts $x(1-p)^A(1-q)^B$ from this drift. Even when $p=q$, that term favors the incumbent. Hold and lottery agree in mean but differ in variance, so their fixation probabilities need not coincide.

## 3. An exact two-project reversal

With $N=2,i=1,m=1$ there is one interior state. Conditional on the environment let $w$ be the probability of immediate reuse fixation and $l$ the probability of immediate loss. Under hold,

$$
w=p(1-q)+pq/4,\qquad l=q(1-p)+pq/4.
$$

If both succeed, the next two slots are fair independent draws. Under lottery add $(1-p)(1-q)/4$ to both $w$ and $l$. Thus $w-l=p-q$ in both cases.

Let bars denote the average over shared environments. Each unresolved round returns to the same interior state. Eventual fixation is $\bar w/(\bar w+\bar l)$ and the mean number of rounds is $1/(\bar w+\bar l)$. Fixation exceeds one half precisely when $E[p-q]>0$. The crossing equals the independent-project arithmetic crossing in Chapter 21 even though the environment here is shared.

If the allocator instead observes the conditional rates, $w-l=(p-q)/(p+q)$. Low-success environments carry more weight in this ratio. Using the same source rates gives the two crossings.

| Evaluation regime | Reversal frequency for 50% fixation | Fixation at 20% reversal |
|---|---:|---:|
| One trial, hold | 21.82% | 49.864% |
| One trial, lottery | 21.82% | 49.929% |
| Known conditional rates | 16.61% | 50.530% |

The effect at 20% is small. The general distinction is exact for two projects. The numerical crossings depend on estimated rates. No assertion about the ranking of real research labs follows from these percentages.

## 4. Separate the effect of the fallback from the effect of the policy

For eight projects, initially one reuse project, $m=1$ and $s=0.20$, all projects fail in 17.19% of first rounds. Compare the fitted model with a matched baseline in which both policies have the incumbent's conditional probability $q$ in each environment. Keep the fallback unchanged.

| Fallback | Equal-payoff fixation | Fitted fixation | Difference |
|---|---:|---:|---:|
| Hold | 12.500% | 12.587% | +0.087 pp |
| Lottery | 12.500% | 12.583% | +0.083 pp |
| Incumbent | 8.724% | 8.875% | +0.151 pp |

The incumbent rule gives reuse less than its starting share of 12.5% even under equal payoffs. The fitted success rates actually raise fixation relative to that institutional baseline. Comparing only with $1/N$ would conflate two effects.

With 32 projects and a single reuse project, at 20% reversal the hold rule gives fixation probabilities of 3.35%, 3.55%, 3.80% and 4.04% for one, two, four and eight trials per project. Known rates give 4.51%. Empty first rounds already occur only 0.23% of the time at one trial. Noisy scores still matter because uneven success counts alter how concentrated the next generation is. This ordering is numerical for these inputs. More evaluation also costs resources, so it does not establish an optimal trial count.

## 5. Verification and next experiment

~~~sh
python -B research/noisy_funding.py
python -B research/noisy_funding.py --write
~~~

The solver sums the joint count probabilities, verifies row sums, and checks the drift independently by Gauss–Legendre quadrature. The integrand is a polynomial of degree at most $mN-2$, within the exactness degree of the quadrature rule in exact arithmetic. Separate checks cover the three two-project formulas, neutral fixation under symmetric fallbacks and incumbent bias under equal payoffs. The CSV includes two reversal frequencies, three project counts and four finite trial budgets plus known rates. An empty-round probability of zero in a known-rate row means no fallback is needed.

A direct experiment would randomize the fallback independently of the evaluation budget. Measure both the empty-round frequency and the concentration of teaching opportunities after nonempty rounds. Include equal-payoff arms. If projects share test cases, their outcomes can remain correlated conditional on the environment. That would violate the independent count model and should be tested before using these thresholds.

[Research notes](README.md) · [Previous](22-fixation.md) · [Next](24-editors.md)
