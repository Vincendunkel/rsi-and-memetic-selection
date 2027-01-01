# What can we conclude so far?

**Competition can spread a research procedure without any agent wanting to improve itself. Whether that procedure makes future improvements easier is a separate, measurable question.** The models give conditions for these processes to reinforce one another. The experiments so far test how simple rules spread and how small programs modify their own sets of operations. They do not establish autonomous recursive improvement in AI research.

[Main essay](../README.md) · [All research chapters](README.md) · [Reproduction script](../reproduce.py)

## What a rise in adoption tells us

In the simplest model a rare method grows if $rq>1$, where $r$ is its relative number of successor opportunities and $q$ its retention probability. With twice as many opportunities and 60% retention, 20% adoption is stationary. Selection and loss are both active even though the observed share is flat. Peer learning, rediscovery and small populations change this prediction. [Chapter 1](01-dynamics.md)

A stronger funding preference can also make different founding populations converge toward the same procedure. In the [32-project example](14-funding-memory.md), after five rounds a fourfold preference raises the average funded share from 50% to about 86%, while the best inference about the original variant falls from 90% accuracy to 57%. A popular convention can reveal the present funding rule more clearly than its origin.

## What a rise in performance tells us

Funders can increase the average performance of a population simply by giving existing strong methods more descendants. The [frozen-method counterexample](02-selection.md) gives a positive interaction of 1.5 points between funding and transfer, although neither method can change. To identify improvements within a lineage, split the same editor into retained and rolled-back versions, give them identical unfamiliar editors to revise, and test those revised editors on fresh targets. [Chapter 4](04-experiment.md)

Competition can even select for an investment that slows decline without reversing it. In [one effort model](06-thresholds.md), the incentive ratio $z$ must exceed one for positive investment to pay. It must exceed $1/(1-\delta/G)$ for a retained lineage to gain ability, where $\delta$ is the amount lost each round and $G$ bounds gross gains. These cutoffs depend on the specified cost and benefit functions.

## What must survive across generations?

A student can learn the procedure for logging failures while inheriting an empty archive. When rediscovery resets accumulated results, the [population model](07-population.md) can maintain 80% adoption and show gains in every surviving lineage while average progress approaches zero. A shared archive can change the outcome if it preserves useful, nonduplicated gains. In a [connected finite memory model](08-memory.md), even one lossy channel can eventually bound the average stock under fixed increments. Protected stores, amplification and nonlinear feedback change the assumptions.

## When can an improvement sustain further improvement?

Track one useful revision as its contribution decays. Measure the additional improvements it directly enables before disappearing. In a nonnegative linear model with retention matrix $R$ satisfying $\rho(R)<1$, injection vector $u$ and innovation response $\kappa a^\top$, the lifetime total in units of the initial revision is

$$
\mathcal R=\kappa a^\top(I-R)^{-1}u.
$$

The linear update has a growing direction exactly when $\mathcal R>1$. The initial state must reach that direction. In [Chapter 9](09-feedback.md), two systems both have $\mathcal R=1.5$ and nearly identical early growth. One grows exponentially and the other approaches a fixed level because innovation saturates. Even genuine feedback does not settle how fast calendar-time progress will be.

## What has actually been tested?

These are paired synthetic studies of Boolean classifiers. The endpoint is exact recovery of a known function over 256 possible inputs. Each comparison is internal to its own study.

| Question | Result |
|---|---|
| Does pairing examples with the right decisions matter? | At 24 demonstrations per transfer, second-generation recovery was 58.50% with matched examples and 0.88% after shuffling. [Chapter 16](16-relay-experiment.md) |
| Can an equivalent procedure travel better? | Under a fixed query budget, early stopping raised recovery from 9.86% to 21.95%. With the same examples the two orders produced identical programs. [Chapter 17](17-stopping.md) |
| Can the advantage reverse? | Yes. Swapping input frequencies reversed which inherited order helped. The estimated frequency where two fixed policies tied shifted from 46.66% to 50.02% in a fresh run. [Chapter 18](18-environment.md) · [Chapter 19](19-validation.md) |
| Is a retained diagnostic unusually informative? | At equal sample size the estimated difference versus a fresh record was −0.012 percentage points, with an interval spanning zero. When saved queries could fund more teaching, reuse gained 1.14 points. [Chapter 20](20-record-value.md) |

## How institutions affect survival

Chapters 21–23 use the learner results as inputs to hypothetical funding rules. Shared changes across labs favor policies that avoid severe losses in bad rounds. A small population can still lose a policy with a long-run growth advantage. If funders see one trial per project, even the direction of selection can differ from the prediction using underlying success rates. The fallback after everyone fails can favor an incumbent even when both policies are equally good. [Shared shocks](21-shared-shocks.md) · [Finite populations](22-fixation.md) · [Noisy evaluation](23-noisy-funding.md)

## What happened when a program edited its own operations?

In a [finite editing experiment](24-editors.md), keeping a successful revision increased ordinary repair performance. Across all 14,400 starting configurations, including unchanged editors, average repair success rose from 50.00% to 61.85%. The average improvement these programs delivered to other editors fell slightly, from 11.85 to 11.68 percentage points. The software tested a fixed repertoire of changes with an exact evaluator. [Protecting the operation that proposed a change](25-preservation.md) improved first-round gains on other editors at a cost to ordinary repair. The advantage narrowed over repeated rounds, and all four policies eventually stopped.

The [old-versus-new actor comparison](26-counterfactual.md) found that a revised editor could be better at its own next step while doing slightly worse on other targets. At the same three-proposal budget the mean advantage on a copy of the revised editor was +1.782 percentage points. On targets different from both versions the contrast was −0.222 points. Restricting the sample to successful second rounds changed that latter estimate to +0.200 points.

A [one-step theorem](27-menu-drift.md) explains the average decline for any finite repertoire smaller than the available action set. It requires uniform random mappings, independent uniform source and target editors, strictly ordered branch values and greedy replacement. Editors with useful operations can accept more self-edits. Those changes also put useful operations at greater risk of replacement. Those assumptions can fail after the first step. [With the same mapping held fixed](28-lineage-drift.md), the decline persists at every possible step for single-action editors of any finite size. Exhaustive counts support it for all capacities through eight branches. For [editors missing two actions](29-two-holes.md), the mean decline holds in both rounds at any size. The probability of completing two successful self-edits approaches one as the action set grows. The general case with several enabled and at least three missing actions remains open.

[Rewarding self-edits](30-success-funding.md) can make the funded population improve even when successful lineages lose general editing ability on average. With six actions and four enabled, a fourfold reward restores the starting menu distribution after one round. Above that threshold the population gains. With only one action enabled, even exclusive funding of successes leaves a loss. These are model results, with no estimate yet for real institutions.

The first-round funding threshold can fail [in the next generation](31-repeat-funding.md). With two actions missing and equally spaced repair values, even allocating every second-round opportunity to repeat winners leaves a loss after the first payment restored the menu distribution. Starting at ten actions, different repair values can reverse that conclusion. Restoring proposal frequencies leaves the inherited history of the editors intact.

[Ongoing entry](32-renewal-selection.md) can sustain repeated success at the population level even with a fixed limit on each lineage. In one example, 1% new teams each round and twentyfold rewards sustain a 3.81% success rate. Most successes come from continuing teams. No lineage succeeds three times, and the stationary population accumulates no further net improvement.

[Copying one operation](33-horizontal-transfer.md) can restart a stalled editor. In the six-branch, three-operation example, 3.55% of all ordered pairs resume self-editing after contact. In 1.48% the recipient beats the best set obtainable from both pre-contact histories. Each accepted change still reduces the worst enabled index, imposing a finite limit even under repeated contact.

[Donor choice](34-donor-choice.md) can make a count of subsequent improvements misleading. For a single enabled operation and an untested recipient interface, the nearest better donor maximizes the chance of further edits. With many donors the best available operation can solve the task immediately, leaving no further edits to report.

With [a fixed budget after transfer](35-donor-policy.md), the strongest donor maximizes expected final repair performance when at most one attempt remains. With more attempts, a weaker donor sometimes wins. For linear and geometric weights it suffices to compare the two extremes among eligible donors. Uneven value gaps can make an intermediate donor optimal.

[Communication links](36-network-transfer.md) can help or prevent discovery when each team immediately adopts its best offer. Among initially unsolved three-team groups with six labels, 33.57% reach the optimum on a ring and 30.88% under full communication. Preserving alternatives in a shared archive raises the figure to 36.99% with extra storage and testing permissions.

Under [the same parallel testing limit](37-archive-budget.md), teams can protect every live success by giving those trials priority and trying archived alternatives in spare slots. At two rounds the six-label success rate rises from 29.37% to 35.76%. Mean actual trials per group rise from 1.48 to 1.76. Total trial cost and time limits answer different questions.

With a [single trial budget across teams](38-trial-allocation.md), an intermediate discovery can reactivate another team. In one two-test decision, an initial chance of 1/4 gives a final chance of 13/24, beating the 1/2 obtained by first taking a 1/3 chance. The population advantage of planning over a strong greedy rule is only 0.00074 percentage points at six labels and four tests.

## If the operation set can grow

[An expanding archive](39-frontier-speed.md) can grow without bound while its long-run rate of discovery is zero. Under a shared uniform success probability that persists until each task is solved, every finite task eventually succeeds almost surely but the mean wait is infinite. Occasionally drawing an independent new approach after failure restores positive speed in this model. The availability of further operations and independent approaches is assumed.

[Route diversity](40-route-diversity.md) can restore positive speed without adding teams when different approaches face independent obstacles. With four teams on separate routes and uniform prerequisite and route factors, the probability of no success in 32 rounds is 1.72% under a common prerequisite and 0.024% under private prerequisites. Each team has the same marginal success law in both models. The shared case has zero long-run speed and the private case has positive speed.

[Prize competition](41-route-incentives.md) can eliminate independent routes. In a four-lab example the first departure raises expected private winnings by 6.04% of the prize and group success by 7.5 percentage points. At a cost of 7%, all labs prefer the incumbent and long-run discovery speed is zero. For six or more labs, the immediate private premium exceeds the first-round group benefit under this prize rule.

[Coordinating which labs explore](42-route-lottery.md) matters even at the same average entry cost. In a four-lab game each lab explores half the time under two equilibria. Assigning exactly two entrants sustains about 0.887 levels per round. Independent fair coins leave one task in sixteen with no entrant. Those tasks eventually occupy almost all elapsed time under the persistent-difficulty assumption.

A [deadline for opening a second route](43-entry-delay.md) restores positive speed in this model. With four labs and a setup pause of one round, the optimal single switch comes after two failed rounds. Only one task in nine needs the switch. This timing assumes that no other information about difficulty is available.

With [random delays](44-deadline-tails.md), positive speed requires a finite average of the logarithm of one plus the planned delay. Even a finite deadline on every task can violate this. Under uniform difficulty, the mean delay among actual switches is determined entirely by the switch rate. Recording planned delays also captures policies that rarely trigger.

[Private costs can generate long delays](45-challenge-timing.md). In a head-to-head contest, failures make the incumbent easier to beat but also reduce the chance a challenge will be needed. With four labs a private cost of 0.40 leads to entry after four failures and 0.49 leads to 49. A payment conditional on a specific launch date can compensate both early and late entrants when failures are verifiable.

If a challenger can [skip early tests](46-effort-contract.md), paying for a launch after two failures can reward withholding effort. In a four-lab model, supplementing the launch payment with two rewards for verifiable early successes restores weak compliance. The minimum expected supplement within this payment family is 17/540 in prize units per assigned task.

## When institutions themselves spread

[Groups that reproduce after each completion](47-institution-growth.md) can favor an assignment rule with zero long-run discovery speed on a continuing lineage. With a 5% chance of one extra coordination round, the ranking of expected births reverses near 1.078 successors per completed task. The model assumes unlimited expansion and fresh tasks for each descendant.

With [fixed project slots](48-project-turnover.md), the same two rules exchange their invasion advantage when the stopping probability for an unfinished project crosses about 6.23% per round. The funder reallocates slots to the rules producing completions and discards unfinished tasks. This favors throughput even when abandoned work would block a continuing program.

When tasks are [mandatory after a handoff](49-mandatory-tasks.md), replacing a team can leave its underlying difficulty intact. At 10% turnover, coordinated assignments complete more mandatory tasks when half the replacements preserve their predecessors’ configurations. Independent choice wins if every replacement redraws all difficulties. These comparisons hold the assignment rule fixed within a task.

When institutions [inherit one another’s unresolved approaches](50-institution-mix.md), either rule can grow when rare in the same environment. A selected example has a unique interior stationary mix with 58.69% of new starts coordinated. The invasion advantages are below one part per million. The [full cohort dynamics](51-institution-stability.md) are locally stable at this point, but the slowest linear perturbation takes between 2.77 million and 3.31 million rounds to halve. With [a finite number of slots](52-finite-institutions.md) and no external entry, one rule eventually disappears almost surely. Of 4,096 simulated populations with 64 slots sampled from stationary occupancy, 158 retained both rules after 256 rounds and none did after 1,024.

A [feedback model](53-procedure-feedback.md) lets completed projects leave startup procedures that reduce the next group's setup delay. A change of 0.01 percentage points in setup probability across the full adoption range destabilizes the previous near-neutral example and makes both pure rules locally stable. This is a sensitivity calculation for an assumed feedback mechanism.

The [two stable regimes](54-feedback-region.md) also occur without centering the model on an existing equilibrium. Suppose setup delays fall from 5% to 2% with reuse. For handoff probabilities from 10% through 30%, either pure institution can resist rare entry and the interior stationary state is unstable. The current adoption share alone does not determine the effect of a temporary policy change.

[Symmetric changes during copying](55-institution-mutation.md) can remove stationary regimes. With 20% turnover and a fresh approach at every handoff, the model changes from three stationary mixtures to one near 308 changes per million new groups. At 400 per million, coordinated groups account for only 11.50% of completions. In a [deliberately tuned near-symmetric example](56-near-symmetry.md), the number of solutions goes from three to one, back to three and finally to one. All three changes occur within less than a billionth in copying probability. These counts leave transition times open.

## Can selection change the copying process itself?

A [perfectly inherited copying policy](57-rate-selection.md) that reduces switching between rules can spread at any stationary mixture where the two rules have unequal completion probabilities. This can reinforce either convention. With 20% turnover, halving the switching rate from 100 to 50 per million starts buys only 11 to 48 extra successor opportunities per million across three stationary mixtures. A small direct cost can change the outcome.

In [synchronized generations with changing priorities](58-periodic-rates.md), every balanced periodic schedule favors some switching over perfect copying. Two cycles with six changes in twelve generations select different rates. One peaks at 50% and the other has an interior optimum near 31.1% on a grid when the favored rule pays twice as much. The order of priorities matters even when their frequencies and number of changes agree.

## What would change the central conclusion?

The outstanding test in real research systems is whether a revision made by an editor improves its ability to produce *other improved editors*, at equal total cost. Track the revision into a new generation, withdraw outside updates, and remove the procedure, the accumulated records and the permission to revise in separate arms. A persistent advantage on common unseen targets that disappears when the responsible revision is removed would strengthen the recursive interpretation. A change explained entirely by more examples, extra funding or replacement of weaker projects would leave the evidence at the level of transmission and selection.
