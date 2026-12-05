---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic
title: Subgroups of the symmetric group counted against Sarid's leading term
desc: |
  The number of subgroups of S_n divided by Sarid's leading term L_n tends to
  1, and is eventually at least (1 - delta) L_n with no upper count; stated
  and proved in the separate Lean formalization.
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T07:53:40Z
---

***

## Statement

For $n\ge0$ let $s_n$ be the number of subgroups of the symmetric group $S_n$
on $n$ points, each subgroup counted once, so that conjugate subgroups count
separately. Put $R=\lfloor n/2\rfloor$ and $\varepsilon=n-2R$, let $G_R$ be the
number of subspaces of $\mathbb F_2^R$, of every dimension, and let

$$
M_n=n!\,G_R\,[y^R]\,(1+y/6)^{\varepsilon}\exp\!\left(\frac y2+\frac{y^2}6+\frac{y^4}{384}\right),
$$

where $[y^R]$ takes the coefficient of $y^R$ in the formal power series. This
is the leading term $L_n$ of Amir Sarid's manuscript. Then:

1. $s_n/M_n\to1$ as $n\to\infty$;
2. for every $\delta>0$ there is $N$ such that $(1-\delta)M_n\le s_n$ for every
   $n\ge N$.

Item 2 is the lower half of item 1, stated on its own because its proof uses
no upper bound on $s_n$.

The statements give no rate of convergence and no closed-form, saddle-point or
elementary approximation of $M_n$. That $M_n>0$ for every $n$ is not one of the
statements; the development proves it in the course of its proofs.

**Source.** The separate formalization identified on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|source card]]:
`Solution.lean` exports `Erdos1162.subgroup_count_asymptotic` (item 1) and
`Erdos1162.subgroup_count_benchmark_lower` (item 2), stated at lines 102-103 and
120-123 of `Challenge.lean`. Item 1 is the proposition
`SubgroupCountingAsymptotic` (`Challenge.lean`, lines 96-98): the real sequence
`Nat.card (Subgroup (Equiv.Perm (Fin n))) / subgroupCountBenchmark n` tends to
`1` along `atTop`. Item 2 is the eventual inequality
`(1 - δ) * subgroupCountBenchmark n ≤ Nat.card (Subgroup (Equiv.Perm (Fin n)))`
for every real `δ > 0`. Here $S_n$ is `Equiv.Perm (Fin n)`, the permutations of
$\{0,\ldots,n-1\}$, and $s_n$ is the cardinality of the type of its Mathlib
subgroups. $M_n$ is `subgroupCountBenchmark n` (`Challenge.lean`, lines
87-92): $R$ is the natural-number division `n / 2`, $\varepsilon$ is `n % 2`,
$G_R$ is `Nat.card (Submodule (ZMod 2) (Fin R → ZMod 2))`, and the coefficient
is `PowerSeries.coeff R` of
`(1 + C (1/6) * X) ^ ε * (exp ℝ).subst (C (1/2) * X + C (1/6) * X ^ 2 + C (1/384) * X ^ 4)`,
where the substituted series has zero constant term, so that the substitution is
the composition of power series. `Erdos1162/Statement.lean` (lines 26-53)
repeats these definitions for `Solution.lean`, word for word.

**Proof pointer.** The source's README locates the proof. For the lower bound,
`Erdos1162/ProfileSeries.lean`, `Erdos1162/SubspaceProduct.lean` and
`Erdos1162/CountingFormula.lean` prove that $M_n$ counts labeled
configurations of critical orbit layouts and binary subspaces exactly, and
`Erdos1162/ConfigurationEmbedding.lean` and
`Erdos1162/ConfigurationValidity.lean` turn all but a vanishing fraction of
them into distinct subgroups. For the upper bound,
`Erdos1162/OrbitDeletion.lean` and `Erdos1162/FixedPointDeletion.lean` prove
exact deletion counts, `Erdos1162/LargeTransitiveOrbitCount.lean` removes large
transitive orbits with the primitive order bounds of `Erdos1162/Babai*.lean`,
`Erdos1162/BochertMotion.lean` and `Erdos1162/PyberSplitting.lean`,
`Erdos1162/BinaryFixedWordNormalF32.lean` proves the coarse count, and
`Erdos1162/NativeBoundedCounting.lean` and `Erdos1162/NativeSharpCounting.lean`
finish the relative limit. `Erdos1162/FinalAssembly.lean` assembles both items.
The source says that the counting proof follows Sarid's critical family,
lower-bound construction, orbit-deletion method and boundedness induction.

**Read status.** Claims checked: the two target statements and the definitions
they reach were read clause by clause in `Challenge.lean` on 2026-12-05 against
the Statement above, and the definitions of `Erdos1162/Statement.lean` were
compared with them. The proofs were not read line by line. The
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure of both targets. The graded
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/_index|statement review]]
of 2026-12-05 finds both targets faithful to the Statement above. Together they
support acceptance of this external result, with no numerical tier. The paper
proofs in the project's `blueprint/` are accepted by no check here.

**Bears on.**

- [[../wiki/problems/group_theory/E1162/_index|Problem 1162]]: the first
  question, an asymptotic formula for the number of subgroups of $S_n$. Item 1
  gives $s_n\sim M_n$ with $M_n$ a coefficient formula and no rate. The source
  credits this asymptotic to Sarid, whose stronger claim, with relative error
  $O(2^{-cn})$, is on
  [[../wiki/problems/group_theory/E1162/claims/2026_10_01_sarid|its claim page]].
