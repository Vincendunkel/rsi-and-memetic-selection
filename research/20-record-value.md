# 20. The value of a diagnostic record at matched sample size

[Chapter 19](19-validation.md) found that passing on a diagnostic example improved recovery compared with discarding it. But that gave the student one extra example. Would a fresh example have done just as well?

In 24,576 new paired synthetic populations, the estimated difference between the diagnostic and an independent record at matched sample size was **−0.012 percentage points**. The approximate simultaneous interval ranged from −0.090 to +0.065 points. When teachers instead spent their remaining budget as efficiently as the two specified acquisition policies allowed, reuse led by **1.14 points**. The comparison changes because buying a fresh label leaves less capacity for other teaching.

[Code](record_value.py) · [All 45 rows](record_value_results.csv) · [Task definition](17-stopping.md)

## 1. Cross the decision and the record

Keep the Boolean learner, noise rate, two teaching rounds and 30-query budget from Chapters 17–19. Use the same 46.66% reversal mixture as Chapter 19 and new seed 20083. Draw two independent diagnostic contexts $U,V$ from the local environment. Their noisy labels come from the fitted teacher. They can match by chance.

One diagnostic determines the order of the two checks. Read both fitted bits, then use the order that would have stopped earlier on that context, retaining the inherited order on ties. The other context does not influence this decision. Hold the teacher, ordinary demonstration stream, action noise and student's tie priorities fixed across conditions. Repeat with the roles of $U$ and $V$ exchanged and average the two results within each population.

For the matched comparison reserve four queries, two for each diagnostic. Both are read in full. Use the remaining 26 queries to produce the longest affordable prefix of ordinary demonstrations under the chosen order. The first three arms below have exactly the same number of emitted records within each comparison.

| Arm | Extra context and label when U determines order | Queries available for ordinary demonstrations |
|---|---|---:|
| Same | U with its own label | 26 |
| Fresh | V with its own label | 26 |
| Mismatch | U with V's label | 26 |
| Omit | No extra record | 26 |

Mismatch exchanges the labels across the two paired roles. Its marginal label counts are preserved. An exchanged label can still be correct by chance. The comparison isolates the value of the context-label link under this intervention. It does not simulate uniformly incorrect supervision.

## 2. What can differ when the number of records is matched?

For a fixed block let $m(U)$ be the ordinary prefix length when U selects the order. Let $f(m,U)$ be the exact-recovery indicator after fitting the first $m$ ordinary demonstrations plus the labeled record U. The learner never sees the selected order explicitly. The within-block same-minus-fresh contrast is

$$
D=\frac12\big[f(m(U),U)-f(m(U),V)+f(m(V),V)-f(m(V),U)\big].
$$

This is a difference of record effects across two prefixes. If both orders produce the same prefix length, the two terms cancel exactly. If the marginal effect of swapping U and V is independent of the prefix, they also cancel. Since $|D|\le1$,

$$
|E[D]|\le P(m(U)\ne m(V))\le P(\text{orders differ}).
$$

The right-hand side is a structural bound, not a prediction of a large effect. Under the mixture, the two probes selected different orders 24.49% of the time and yielded different lengths 23.51% of the time. Only 1.54% of the environment-specific paired comparisons gave a nonzero exact-recovery contrast, averaged with the same mixture weights. Positive and negative effects largely canceled.

There is no general equivalence theorem for diagnostic and fresh records. Here both are sampled identically before one is used for a decision. In a system that selects diagnostic cases for unusual difficulty, their marginal distributions would differ. The cancellation argument also relies on ordinary labels being invariant to check order and the student being blind to that order.

## 3. Matched results

| Arm | Mean examples | Exact recovery | Uniform accuracy |
|---|---:|---:|---:|
| Same | 20.96 | 17.89% | 74.89% |
| Fresh | 20.96 | 17.90% | 74.87% |
| Mismatch | 20.96 | 16.11% | 73.90% |
| Omit | 19.96 | 16.79% | 74.28% |

The outcome is equality with the founder's rule over all 256 contexts. Uniform accuracy gives partial credit for each correct context. The same record improves exact recovery by 1.10 percentage points relative to omission. A fresh record improves it by 1.11 points. Sending a mismatched example lowers it by 0.68 points relative to omission. Having another row in the training set is insufficient if its label no longer tracks the input.

## 4. Put the saved capacity back into the budget

Reserving four queries for every arm isolates the record comparison but wastes capacity for a teacher that only needs one diagnostic. Compare two additional policies under the same 30-query cap.

- **Reuse full** reads U in full, relays its label, and spends 28 queries on ordinary examples. It never consults V.
- **Fresh early** reads U in full to choose an order, then labels V using that order with early stopping. It relays V and spends the remaining 26 or 27 queries on ordinary examples. It discards U as a teaching record.

No arm chooses a policy after observing an evaluation score. The generator prepares both potential contexts to couple the comparisons. An unobserved potential input incurs no charge. Query counts exclude storage and fitting costs.

| Policy | Mean examples | Exact recovery | Uniform accuracy |
|---|---:|---:|---:|
| Reuse full | 22.50 | 19.61% | 75.72% |
| Fresh early | 21.50 | 18.47% | 75.15% |

The expected difference decomposes exactly by adding and subtracting the two matched conditions. Let $R,F_e,S,F$ denote reuse full, fresh early, same and fresh respectively.

$$
R-F_e=(R-S)+(S-F)-(F_e-F).
$$

In percentage points, $1.140=1.723-0.012-0.572$ up to rounding. Restoring the two queries to the reuse teacher accounts for most of the gross advantage. Early stopping on V recovers part of that advantage for the fresh teacher. The middle term measures which record is supplied at matched length. This decomposition does not claim a constant effect per added record.

## 5. Uncertainty and reproducibility

The unit is one independent population block. Average over both diagnostic roles, then form each policy difference using the paired stable and reversed outcomes with weights 0.5334 and 0.4666. The standard error is the sample standard deviation of these differences divided by $\sqrt{24576}$. Use a normal approximation with a Bonferroni multiplier of 2.773 for the nine mixture contrasts in the CSV.

| Comparison | Difference in percentage points | Approximate simultaneous 95% interval |
|---|---:|---:|
| Same minus fresh | −0.012 | [−0.090, +0.065] |
| Same minus mismatch | +1.779 | [+1.628, +1.931] |
| Mismatch minus omit | −0.682 | [−0.842, −0.521] |
| Reuse full minus fresh early | +1.140 | [+0.975, +1.305] |

The interval for same minus fresh includes zero. We did not prespecify an equivalence margin. The small estimated difference in this model does not establish equivalence across tasks.

~~~sh
python -B research/record_value.py
python -B research/record_value.py --write
~~~

The second command regenerates the CSV. The implementation caches cumulative candidate losses and verifies its selected programs against direct refitting on the first 32 blocks. It checks matched record counts and exact cancellation at equal prefix lengths throughout. The final three columns report block diagnostics repeated on each policy row within a scope. For the mixture they are weighted averages of the environment-specific event frequencies.

[Research notes](README.md) · [Previous](19-validation.md) · [Next](21-shared-shocks.md)
