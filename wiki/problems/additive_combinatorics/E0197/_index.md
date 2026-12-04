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
updated: 2026-12-04T04:07:56Z
---

# Problem 197

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0197/claims/_index|claims/]]: The 2 claim pages of Problem 197, one per claimant's result; the problem's standing derives from them.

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

## Current assessment

The literature on the problem has not been compiled here. William Kasel's
preprint proves that the dyadic split, the union of the blocks
$(2^{k-1},2^k]$ with $k$ even against its complement, does not witness the
answer yes, and records the problem as open
([[problems/additive_combinatorics/E0197/claims/2026_08_25_kasel|Kasel 2026]]).
A search on 2026-12-04 found no full solution earlier than the claim of
2026-12-03: the erdosproblems.com page and
[thread](https://www.erdosproblems.com/forum/thread/197), as read that day,
showed no proof claim, and the thread's one comment, Kasel's of 26 August
2026, presents his partial result and calls the problem open; the community
database
[teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/c1515ff370fa57e80c2122d72eeb4489f3529917/data/problems.yaml#L3661)
listed the problem as open at its update of 2026-12-03; in the public
LeftToSolve project, steps merged from 29 November to 2 December 2026 left
open a reformulation of the answer yes
([reduction](https://github.com/lefttosolve2/open-math-agents/blob/5d7db8f2ac7ff53d065aa9299ec91a2018dfa8f0/reductions/Erdos197.erdos_197.R1.H2.R1.lean));
and on arXiv, Kasel's preprint of 31 August 2026 calls the problem open. That
search did not cover journals, other arXiv papers or announcements elsewhere.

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
- [[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/_index|kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem]]
- [[../library/additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21|kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem / theorem_21]]

<!-- END problem library links -->
