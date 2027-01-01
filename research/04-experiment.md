# 4. An experiment to separate transmission, invention and recursion

## Define the outcomes first

For the failed-experiment routine, require retrieval of a relevant failure, recognition of changed conditions and a justified decision to skip or retry. Code copying, learning from demonstrations and shared archives need separate channel identifiers. Reserve unseen tasks for evaluation.

1. **Adoption $p$.** Measure the fraction executing the complete rule in novel situations. Report both project-weighted and compute-weighted shares.
2. **Editing ability $A(E)=E_T[Y(E(T))-Y(T)]$.** Editor $E$ modifies common target $T$ within a fixed budget. Score $Y$ on fresh tasks. Prespecify how failures and timeouts count.
3. **Ability to improve editors $R(E)=E_F[A(E(F))-A(F)]$.** First let $E$ modify another editor $F$. Then give the original and revised versions of $F$ the same new targets and equal resources. Prevent $E$ from seeing or editing the final answers.

An increase in $A$ may reflect better repairs to ordinary programs. An increase in $R$ requires better edits to other editors. Both measures have finite depth. Claims about self-improvement additionally require evidence of modification and transmission within actual lineages.

## Two levels of randomization

**Populations.** Randomize independent project groups across the transfer and funding conditions in the main essay. Fix total slots per group and the training cost per slot. Performance funding changes how many slots each parent receives. In no-transfer groups retain financial identities while clearing cross-round model state, prompts, logs, retrieval stores and program copies. Record scores, allocations, realized descendants and behavior before and after peer contact. Report four arm means and interaction contrasts for $p,A,R$ each round. If groups share teachers or logs, randomize and cluster at that higher level.

**Lineages.** Sample parents each round with known probabilities, including projects that lost funding. Use a separate equal evaluation budget for paired copies of editor $E_t$.

| Branch | Intervention | What it tests |
|---|---|---|
| Self-edit | Retain the editor's own revision | Effect of the proposed change |
| Frozen | Run the same proposal process, restore the original and clear temporary state | Extra compute and context |
| External edit | Let fixed ancestor $E_0$ edit a copy of $E_t$ | Whether the target itself became easier |
| Rollback | Remove the designated revision while preserving other changes | Unrelated changes traveling with the revision |

Isolate branches. Verify restored state and log access. Roll back interdependent changes as a block before testing components. Anonymize and shuffle versions for paired evaluations of $A$ and $R$. Fix the number of rounds in advance. In a separate transfer test, randomize new students to revision demonstrations or equally long shuffled controls, then test students and their successors.

## Does the editor get better at editing?

Let $D(E,F)=A(E(F))-A(F)$. Compare current and frozen editors on the same unfamiliar editors. Then cross old and new editors with old and new targets, using independent copies in all four cells.

$$
J=\tfrac12\sum_{k\in\{0,t\}}[D(E_t,F_k)-D(E_0,F_k)].
$$

Report each cell alongside $J$, the average editor advantage on these two targets. To measure the within-lineage effect, set $F_t$ to an isolated copy of $E_t$. Check whether $D(E_t,E_t)>0$ and whether it exceeds $D(E_0,E_t)$. Repeat over the presampled lineages to avoid selecting only survivors.

Independently randomize retention of the first self-edit $Z$ and permission for a second edit $W$. Let $A_{zw}$ be ability after both rounds under assignment $(z,w)$. Estimate

$$
\Psi=E[A_{11}-A_{10}-A_{01}+A_{00}].
$$

Additive gains give $\Psi=0$ even if both rounds help. A positive interaction means the first change raised the return to the second, possibly because the target became easier. Repeat with identical external editors $F$ in round two and restore $F$ in the frozen condition. The interaction then reduces to $E[R(E^{(1)})-R(E^{(0)})]$. Comparing the two designs separates changes in the target from changes in the editor. Recursion can also exhibit diminishing returns.

## Interpret results before seeing them

| Observation | Interpretation | Remaining alternative |
|---|---|---|
| High $q$ but $q-u$ near zero | Common behavior | Shared background or rediscovery |
| $p$ rises and $A$ falls | Diffusion diverges from performance | Label drift or harder assignments |
| Fixing composition removes the gain in $A$ | Stronger existing methods can explain the mean | Missing categories or noisy measurement |
| Self-edit raises $A$ with uncertain change in $R$ | Better ordinary editing | Low power or ceiling effects |
| $R$ rises and rollback leaves it unchanged | The named revision may be dispensable | Redundancy or another channel |
| Positive within-lineage gain, better common-target editing and weaker descendants after random removal | Evidence for transferable recursive improvement in this setting | Generalization, persistence and net costs |

Prespecify a meaningful effect $\delta$. With $n$ independent groups per arm and common endpoint variance $\sigma^2$ across group means, the interaction standard error is $2\sigma/\sqrt n$. A normal approximation for a two-sided 5% test at 80% power gives $\lceil4(1.96+0.84)^2\sigma^2/\delta^2\rceil$ groups per arm. A standardized effect of 0.5 requires about 126 groups per arm. Estimate variance in independent pilots and report the detectable effect if resources are limited. Repeated tasks do not replace independent groups. Equivalence requires an interval within prespecified margins.

Log group, seed, round, parent, version, transfer channel, realized slots, training and evaluation costs, pre-contact and post-contact labels, funding score, blind target ID, raw outcomes, failures and rollbacks. Preserve complete trajectories before fitting the [lineage model](03-lineages.md).

---

[Research notes](README.md) · [Previous](03-lineages.md) · [Next](05-investment.md)
