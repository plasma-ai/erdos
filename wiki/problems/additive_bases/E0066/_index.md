---
name: problems/additive_bases/E0066
title: Problem 66
desc: |
  For each real $c>0$ there is an infinite set $A$ of positive integers
  with $(1_A\ast 1_A)(n)\sim c\log n$ through all integers.
tags:
- Number theory
- Additive bases
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:05:49Z
---

# Problem 66

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0066/claims/_index|claims/]]: The 5 claim pages of Problem 66, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Is there $A\subseteq \mathbb{N}$ such that

$$
\lim_{n\to \infty}\frac{1_A\ast 1_A(n)}{\log n}
$$

exists and is $\neq 0$?

**Status.** Yes.
[[problems/additive_bases/E0066/claims/2026_12_12_fang|Chengyi Fang's Lean proof]]
gives every prescribed real limit $c>0$. For each $c$ one infinite set
of positive integers works as $n$ tends to infinity through all integers.

**Source.** [erdosproblems.com/66](https://www.erdosproblems.com/66), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #66,
https://www.erdosproblems.com/66.

**References.**

- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.
- [Ho07] G. Horváth, An improvement of a theorem of Erdős and Sárközy. Pollack
  Periodica (2007), 155-161.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/66.lean)
uses the indicator convolution `sumRep`.
[[../library/additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1|Fang's MathLab development]]
proves `Erdos66.prescribed_sumRep` and takes $c=1$ to deduce
`Erdos66.erdos_66`. The two Epoch AI submissions also state the latter
theorem in Lean.

## Current assessment

Write $r_A(n)$ for the number of ordered pairs in $A^2$ summing to $n$,
including a diagonal pair once. Removing zero from $A$ changes the count
by at most two, so either convention for $\mathbb N$ gives the same limits.
Fang groups the integers into blocks and restricts the digits of the
summands so that many target sums share one error estimate. For a fixed
starting stage $J$ and every $N>J$, a finite experiment gives a set
meeting the estimates at all stages $J\le j<N$. Each bound uses only a
finite prefix of the set. Compactness then gives a single $A$ with
$r_A(n)=c\log n+o(\log n)$ on the whole tail.

Counting only pairs $a\le b$ or only pairs $a<b$ gives half the ordered
count up to an error of at most $1/2$. Fang obtains any prescribed
positive limit $c$ under either convention by starting with ordered limit
$2c$.

Epoch AI credits
[[problems/additive_bases/E0066/claims/2026_12_10_gpt_6_2_astra|GPT-6.2 Astra]]
with a claimed proof for the limit $1/4$ and
[[problems/additive_bases/E0066/claims/2026_12_15_gpt_6_3_astra|GPT-6.3 Astra]]
with one for the limit $1$. The latter uses compactness.
[[problems/additive_bases/E0066/claims/2026_12_11_davis|Cinna Davis]]
uses blocks with restricted digits and claims that for each $c>0$ the
set can be chosen to have $r_A(n)\le c\log n$ eventually or the reverse
inequality eventually.
Conjectures.io reports a Lean proof of existence by
[[problems/additive_bases/E0066/claims/2026_12_11_jenw1n|JenW1N]].

## Known Results

[[../library/additive_combinatorics/erdos_1956_problems_results_additive_number_theory/inequality_6|Erdős's inequality (6)]]
gives $c_2\log n<r_A(n)<c_3\log n$ eventually for positive constants
$c_2,c_3$. His equation (7) gives a single leading coefficient away from an
exceptional set of density zero. His observation that the corresponding
asymptotic almost surely fails on the whole tail concerns that random model.

The fluctuation bound in [Horváth's abstract](https://real.mtak.hu/65700/),
specialized to $g(n)=c\log n$, has scale $\sqrt{\log n}=o(\log n)$ and is
consistent with this limit. Only the abstract was inspected.

[Fang's earlier abstract](https://doi.org/10.5281/zenodo.25058979) of
10 December 2026 claims prescribed asymptotics on long intervals.
[Davis's earlier construction](https://github.com/1337isnot1337/solved-conjectures/blob/0771d38163ffd870df62b3629d2ea43fb4f0b1dc/research/erdos-66-logarithmic-bases/README.md)
of 11 December claims $r_A(n)\sim\log n$ on a set of logarithmic density
one. Neither assertion requires the limit through all integers.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/_index|fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66]]
- [[../library/additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1|fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66 / theorem_1]]
- [[../library/additive_bases/jenw1n_2026_erdos_problem_66/_index|jenw1n_2026_erdos_problem_66]]
- [[../library/additive_bases/jenw1n_2026_erdos_problem_66/target|jenw1n_2026_erdos_problem_66 / target]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_66|davis_2026_solved_conjectures / erdos_66]]
- [[../library/additive_combinatorics/erdos_1956_problems_results_additive_number_theory/_index|erdos_1956_problems_results_additive_number_theory]]
- [[../library/additive_combinatorics/erdos_1956_problems_results_additive_number_theory/inequality_6|erdos_1956_problems_results_additive_number_theory / inequality_6]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|epoch_ai_2026_lean_open_problems_results]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_66_gpt_6_2_astra|epoch_ai_2026_lean_open_problems_results / erdos_66_gpt_6_2_astra]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_66_gpt_6_3_astra|epoch_ai_2026_lean_open_problems_results / erdos_66_gpt_6_3_astra]]

<!-- END problem library links -->
