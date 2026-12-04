---
name: problems/additive_combinatorics/E0197
title: Problem 197
desc: |
  Asks whether the positive integers can be split into two sets, each of which
  can be permuted to avoid monotone three-term arithmetic progressions.
tags:
- Arithmetic progressions
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T02:58:46Z
---

# Problem 197

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0197/claims/_index|claims/]]: The 1 claim page of Problem 197, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Can $\mathbb{N}$ be partitioned into two sets, each of which can
be permuted to avoid monotone 3-term arithmetic progressions?

**Status.** Claimed. The GitHub account `humanfia` claims a Lean 4 proof that
the answer is no: $\mathbb{N}$ cannot be split into two sets, each with an
enumeration that has no monotone 3-term arithmetic progression. Nothing of it
has been built or reviewed here, and the
[[problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia|claim page]]
records it.

**Source.** [erdosproblems.com/197](https://www.erdosproblems.com/197), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #197,
https://www.erdosproblems.com/197.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/197.lean).
It states the existence of such a split, the answer yes, as an open statement
(read 2026-12-04). The GitHub account `humanfia` states its negation, with the
same definitions, as `erdos_197` in a separate Lean 4 development whose proof
has not been built or replayed here; the
[[problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia|claim page]]
links it.

## Progress

Not yet compiled.

## Known Results

Not yet compiled.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/adenwalla_2022_avoiding_monotone_arithmetic_progressions_permutations_integers/_index|adenwalla_2022_avoiding_monotone_arithmetic_progressions_permutations_integers]]
- [[../library/additive_combinatorics/adenwalla_2023_generalisation_result_monotone_arithmetic_progressions_permutations/_index|adenwalla_2023_generalisation_result_monotone_arithmetic_progressions_permutations]]
- [[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|erdos_1979_old_new_problems_results_combinatorial_number]]
- [[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/_index|geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers]]
- [[../library/additive_combinatorics/geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers/proposition_11|geneson_2019_forbidden_arithmetic_progressions_permutations_subsets_integers / proposition_11]]

<!-- END problem library links -->
