# 12. Consensus can outlive the information that produced it

A research program has funding for 64 projects per round. Would preserving a larger pool of teachers help successors remember an original method? A snapshot of agreement can give the opposite answer to a test of historical memory.

![Agreement stays high with one teacher even as founder prediction approaches chance. A wider teacher pool lowers agreement and preserves more founder information in this example.](finite_memory.png)

The curves are finite-state probability calculations. There are no fitted parameters or agent observations.

## 1. A fixed number of successors

A fair random founder sign $Z$ specifies one of two equally useful procedures. All $N\ge2$ initial projects carry that sign. At each round choose $K$ distinct eligible teachers uniformly without replacement from the current $N$. Each of the next $N$ projects independently chooses one of those $K$ teachers uniformly with replacement. It switches the inherited sign independently with probability $e$, where $0<e<1/2$. Write $\lambda=1-2e$.

The pool is redrawn each round independently of behavior. This isolates concentration of teaching opportunities from selection on quality. Equal project counts fix the number of training slots. Maintaining more teachers may itself cost resources in a real program.

Let $X_{ti}$ be sign $i$ at round $t$, $M_t=N^{-1}\sum_i X_{ti}$ the mean sign, and $C_t=E[X_{ti}X_{tj}]$ for distinct uniformly sampled projects. Symmetry gives $E[ZM_t]=\lambda^t$ for every $K$. This expectation alone cannot distinguish teaching policies.

## 2. Two projects can agree for a recent reason

Two children choose the same teacher with probability $1/K$. Conditional on distinct teachers, their parents are a uniform distinct pair. Independent switching multiplies the expected product by $\lambda^2$. Hence

$$
C_t=\lambda^2\left[\frac1K+\left(1-\frac1K\right)C_{t-1}\right],\qquad C_0=1.
$$

Set $a=\lambda^2(1-1/K)$. Solving the affine recursion gives

$$
C_t=C_\infty+(1-C_\infty)a^t,\qquad
C_\infty=\frac{\lambda^2}{K(1-\lambda^2)+\lambda^2}.
$$

The probability of agreement is $(1+C_t)/2$. A smaller pool raises the stationary agreement rate. Under arbitrary fixed weights randomly permuted across projects independently of signs each round, the same derivation replaces $1/K$ by $\sum_i w_i^2$ for normalized weights. This substitution describes the pair moment. The full distribution can depend on higher moments of the weights.

For $K=1$, agreement equals $(1+\lambda^2)/2$ in every positive round. The two projects remember their common immediate teacher even after that teacher's sign has become nearly independent of the founder.

## 3. Bounds on recovering the founder

Let $Y_t$ denote the current cohort, $m_t=E[Z\mid Y_t]$ and $I_t=E[m_t^2]$. As in [Chapter 11](11-reconstruction.md), the best classification accuracy is $(1+E|m_t|)/2$. We have

$$
\frac{\lambda^{2t}}{1/N+(1-1/N)C_t}
\ \le I_t\ \le
\min\{1,N\lambda^{2t},K\lambda^{2(t-1)}\},\qquad t\ge1.
$$

**Lower bound.** Expand $E[M_t^2]=1/N+(1-1/N)C_t$. Apply Cauchy–Schwarz to $\lambda^t=E[m_tM_t]$.

**Upper bound.** Reveal the full genealogy to the observer. This cannot reduce the posterior second moment, by conditional Jensen's inequality. The genealogy is independent of $Z$. Conditional on it, every child has one parent. Tracing backward from the current cohort produces a branching tree with possibly uneven degrees after adjoining the common founder through noiseless edges. At each branching point the second moment of combined independent messages is at most their sum by Chapter 11. Every noisy edge multiplies the individual contribution by $\lambda^2$. Summing over the $N$ leaves gives $N\lambda^{2t}$. Alternatively reveal the signs of the $K$ eligible teachers at round $t-1$. They separate the root from the last generation conditional on the genealogy. The same argument gives $K\lambda^{2(t-1)}$.

Consequently any fixed population eventually forgets the founder under these assumptions. An accuracy advantage of at least $\delta>0$ above chance requires $N\ge4\delta^2\lambda^{-2t}$ and $K\ge4\delta^2\lambda^{-2(t-1)}$. These are necessary conditions. No amount of replication *after* a narrow teacher bottleneck can recover information lost before it.

## 4. Exact finite-time prediction

Let $i$ be the number of positive signs in the current cohort. The eligible pool contains $h$ positive teachers with hypergeometric probability. Conditional on $h$, the next positive count is binomial with success probability $p_h=e+\lambda h/K$. The transition matrix is

$$
Q_{ij}=\sum_{h=\max(0,K+i-N)}^{\min(K,i)}
\frac{\binom{i}{h}\binom{N-i}{K-h}}{\binom{N}{K}}
\binom{N}{j}p_h^j(1-p_h)^{N-j}.
$$

Exchangeability makes the count sufficient when the observer sees only current signs. Let $u_t$ and $v_t$ be rows $N$ and 0 of $Q^t$, respectively. Symmetry gives $v_t(j)=u_t(N-j)$. Pointwise selection of the more likely founder gives

$$
A_t=\frac12+\frac14\sum_j|u_t(j)-v_t(j)|,\qquad
I_t=\frac12\sum_{j:u_t(j)+v_t(j)>0}\frac{[u_t(j)-v_t(j)]^2}{u_t(j)+v_t(j)}.
$$

When $K=1$, the selected teacher's sign has correlation $\lambda^{t-1}$ with the founder. The final cohort is a noisy replication of that one teacher. Its two conditional laws are mixtures with their difference scaled by $\lambda^{t-1}$. Thus $A_t-1/2=\lambda^{t-1}(A_1-1/2)$.

For $N=64,e=0.1$ the exact transition model, evaluated numerically, gives

| Teachers | Pair agreement at round 10 | Founder accuracy at round 5 | Round 10 | Round 20 |
|---:|---:|---:|---:|---:|
| 1 | 82.00% | 70.48% | 56.71% | 50.72% |
| 4 | 65.41% | 75.31% | 58.30% | 50.89% |
| 16 | 55.27% | 87.27% | 63.08% | 51.41% |
| 64 | 51.83% | 96.47% | 70.40% | 52.25% |

The ordering of accuracy in this table is a numerical result for these parameters. The bounds do not by themselves establish monotonicity of optimal accuracy for all possible pool sizes and horizons.

## 5. An experiment that could distinguish the mechanisms

Randomize the eligible teacher count separately from founder assignment. Hold task distribution and successor budgets fixed. Estimate one-step switch rates on independent groups. Compare observed sibling agreement with the recursion, then test founder prediction on blinded held-out groups. Use independent populations as the units of replication. Do not report the many overlapping pairs as independent observations.

If agreement rises without a rise in historical accuracy, common recent ancestry is a candidate explanation. If preserving the archive prevents decay, the single-parent model omitted an information channel. If teacher selection depends on signs, the exchangeability argument may fail. Record teacher identities, eligibility and costs to test those possibilities directly.

[Verification and figure code](finite_memory.py) · [Research notes](README.md) · [Previous](11-reconstruction.md) · [Next](13-allocation.md)
