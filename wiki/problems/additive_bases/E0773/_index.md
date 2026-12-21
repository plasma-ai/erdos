---
name: problems/additive_bases/E0773
title: Problem 773
desc: |
  Asks for the size of the largest Sidon subset of the squares
  $\{1,2^2,\ldots,N^2\}$, and whether it is $N^{1-o(1)}$.
tags:
- Number theory
- Sidon sets
- Squares
status: open
claim: none
parts: [size, near_linear]
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 773

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0773/claims/_index|claims/]]: The 2 claim pages of Problem 773, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** What is the size of the largest Sidon subset
$A\subseteq\{1,2^2,\ldots,N^2\}$? Is it $N^{1-o(1)}$?

**Status.** The order of growth remains open.
[[problems/additive_bases/E0773/claims/2026_12_10_gpt_6_2_astra|GPT-6.2 Astra in Epoch AI's report]]
and [[problems/additive_bases/E0773/claims/2026_12_12_holland|Holland]]
claim a negative answer to the second question. Holland claims an upper
bound strictly below $N^{1-10^{-120}}$ for every sufficiently large $N$.

**Source.** [erdosproblems.com/773](https://www.erdosproblems.com/773), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #773,
https://www.erdosproblems.com/773.

**References.**

- [AlEr85] Alon, Noga and Erdős, P., An application of graph theory to additive
  number theory. European J. Combin. (1985), 201-203.
- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.
- [LeTh95] Lefmann, Hanno and Thiele, Torsten, Point sets with distinct
  distances. Combinatorica (1995), 379-408.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/773.lean)
is the second question. Epoch AI and Holland each report a Lean disproof
of that assertion.

## Current assessment

Write $F(N)$ for the maximum in the first question. Since $F(N)\le N$,
the second question asks whether for every fixed $\varepsilon>0$ we have
$F(N)\ge N^{1-\varepsilon}$ for all sufficiently large $N$. A single
positive $\varepsilon$ with failure for arbitrarily large $N$ suffices for
a negative answer. Even Holland's claimed uniform bound leaves a gap above
the lower bound of order $N^{2/3}$.

The assessment covers the cited results, the two Epoch AI submissions and
Holland's manuscript and Lean statements. It includes no independent proof
review, replay or comprehensive literature search.

## Known Results

The
[[research/sidon_extension_interfaces/constants_and_polynomial_images|comparison of polynomial images]]
records the
[[../library/additive_bases/bosio_2026_large_b_2_g_subsets_first/theorem_1_1|bound of Bosio, Tarr and Riblet]].
At $g=1$ their statement gives the Lefmann–Thiele bound $F(N)\gg N^{2/3}$.

[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_773|Epoch AI's disproof]]
states the negation of the eventual lower bounds.
[[../library/additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/four_distinct_roots|Holland's stronger assertion]]
claims that at the stated threshold there must even be equal sums of
squares using four distinct roots.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/alon_1985_application_graph_theory_additive_number_theory/_index|alon_1985_application_graph_theory_additive_number_theory]]
- [[../library/additive_bases/alon_1985_application_graph_theory_additive_number_theory/remark_p203|alon_1985_application_graph_theory_additive_number_theory / remark_p203]]
- [[../library/additive_bases/bosio_2026_large_b_2_g_subsets_first/_index|bosio_2026_large_b_2_g_subsets_first]]
- [[../library/additive_bases/bosio_2026_large_b_2_g_subsets_first/theorem_1_1|bosio_2026_large_b_2_g_subsets_first / theorem_1_1]]
- [[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/_index|croot_2026_combinatorial_large_sieve_sidon_sets_distances]]
- [[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/corollary_1_2|croot_2026_combinatorial_large_sieve_sidon_sets_distances / corollary_1_2]]
- [[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/theorem_1_1|croot_2026_combinatorial_large_sieve_sidon_sets_distances / theorem_1_1]]
- [[../library/additive_bases/garaev_2026_sidon_sets_squares_cubes_quartics_short/_index|garaev_2026_sidon_sets_squares_cubes_quartics_short]]
- [[../library/additive_bases/garaev_2026_sidon_sets_squares_cubes_quartics_short/theorem_1|garaev_2026_sidon_sets_squares_cubes_quartics_short / theorem_1]]
- [[../library/additive_bases/garaev_2026_sidon_sets_squares_cubes_quartics_short/theorem_2|garaev_2026_sidon_sets_squares_cubes_quartics_short / theorem_2]]
- [[../library/additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/_index|holland_2026_fixed_power_saving_sidon_subsets_squares]]
- [[../library/additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/four_distinct_roots|holland_2026_fixed_power_saving_sidon_subsets_squares / four_distinct_roots]]
- [[../library/additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/theorem|holland_2026_fixed_power_saving_sidon_subsets_squares / theorem]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|epoch_ai_2026_lean_open_problems_results]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_773|epoch_ai_2026_lean_open_problems_results / erdos_773]]

<!-- END problem library links -->
