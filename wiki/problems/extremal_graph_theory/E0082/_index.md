---
name: problems/extremal_graph_theory/E0082
title: Problem 82
desc: |
  Asks whether $F(n)/\log n\to\infty$, where $F(n)$ is the size of the largest
  regular induced subgraph guaranteed in every graph on $n$ vertices.
tags:
- Graph theory
status: claimed
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 82

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E0082/claims/_index|claims/]]: The 1 claim page of Problem 82, one per claimant's result. The problem's
standing derives from it.

***

**Statement.** Let $F(n)$ be maximal such that every graph on $n$ vertices
contains a regular induced subgraph on at least $F(n)$ vertices. Prove that
$F(n)/\log n\to \infty$.

**Status.** Howe, Huffman, Kohlmeyer and Kruer claim that $F(n)$ grows
faster than every constant multiple of $\log n$.

**Source.** [erdosproblems.com/82](https://www.erdosproblems.com/82), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #82,
https://www.erdosproblems.com/82.

**References.**

- [AKS07] Alon, N. and Krivelevich, M. and Sudakov, B., Large nearly regular
  induced subgraphs. arXiv:0710.2106 (2007).
- [DyMc26] P. Dyson and B. McKay, Ramsey numbers for regular induced subgraphs.
  arXiv:2604.08215 (2026).
- [Er93] Erdős, Paul, Some of my favorite solved and unsolved problems in
  graph theory. Quaestiones Math. 16 (1993), 333--350. Chapter II,
  displays (12) and (13), the Fajtlowicz--Staton--Erdős questions, printed
  p. 340: "Let $f(n)$ be the largest
  integer for which every $G(n)$ contains an induced regular subgraph of
  $f(n)$ vertices. Is it true that (12) $f(n)/(\log n)\to\infty$", with
  "perhaps $f(n)>n^\epsilon$ holds for sufficiently small $\epsilon$" and
  "Bollobás observed that $f(n)<cn^{1/2}$"; the survey's $f$ is the page's
  $F$. Library home:
  [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]].
- [FMRS95] Fajtlowicz, Siemion and McColgan, Tamara and Reid, Talmage and
  Staton, William, Ramsey numbers for induced regular subgraphs. Ars Combin.
  (1995), 149-154.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/82.lean).
Howe, Huffman, Kohlmeyer and Kruer give a
[[problems/extremal_graph_theory/E0082/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Lean proof claim for the limit]].

## Current assessment

Ramsey's theorem guarantees a clique or an independent set of order at
least a constant times $\log n$. Both are regular. The question asks
whether allowing other regular induced subgraphs improves this guarantee
by a factor tending to infinity. Howe, Huffman, Kohlmeyer and Kruer claim
that it does, by an exclusion argument using sampling and parity corrections.
The comparison covers the formal statement and the Conjectures.io record.
The proof has not been checked here.

## Known Results

Alon, Krivelevich and Sudakov give the
[[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/theorem_1_4|upper bound $F(n)=O(n^{1/2}\log^{3/4}n)$]].

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/_index|alon_2007_large_nearly_regular_induced_subgraphs]]
- [[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/proposition_1_1|alon_2007_large_nearly_regular_induced_subgraphs / proposition_1_1]]
- [[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/proposition_1_5|alon_2007_large_nearly_regular_induced_subgraphs / proposition_1_5]]
- [[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/theorem_1_2|alon_2007_large_nearly_regular_induced_subgraphs / theorem_1_2]]
- [[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/theorem_1_3|alon_2007_large_nearly_regular_induced_subgraphs / theorem_1_3]]
- [[../library/extremal_graph_theory/alon_2007_large_nearly_regular_induced_subgraphs/theorem_1_4|alon_2007_large_nearly_regular_induced_subgraphs / theorem_1_4]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/_index|dyson_2026_ramsey_numbers_regular_induced_subgraphs]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/theorem_1_1|dyson_2026_ramsey_numbers_regular_induced_subgraphs / theorem_1_1]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/theorem_1_2|dyson_2026_ramsey_numbers_regular_induced_subgraphs / theorem_1_2]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/theorem_2_1|dyson_2026_ramsey_numbers_regular_induced_subgraphs / theorem_2_1]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/theorem_4_2|dyson_2026_ramsey_numbers_regular_induced_subgraphs / theorem_4_2]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/theorem_4_3|dyson_2026_ramsey_numbers_regular_induced_subgraphs / theorem_4_3]]
- [[../library/extremal_graph_theory/dyson_2026_ramsey_numbers_regular_induced_subgraphs/theorem_4_4|dyson_2026_ramsey_numbers_regular_induced_subgraphs / theorem_4_4]]
- [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
- [[../library/extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/_index|howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order]]
- [[../library/extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/bounty_target|howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order / bounty_target]]

<!-- END problem library links -->
