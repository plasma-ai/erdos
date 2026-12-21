---
name: problems/distance_problems/E1087
title: Problem 1087
desc: |
  Asks to estimate the largest number of four-point subsets with two pairs at
  equal distance among $n$ points in the plane, and whether it is at most
  $n^{3+o(1)}$.
tags:
- Geometry
- Distances
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 1087

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E1087/claims/_index|claims/]]: The 2 claim pages of Problem 1087, one per claimant's result; the
problem's standing derives from them.

***

**Statement.** Let $f(n)$ be minimal such that every set of $n$ points in
$\mathbb{R}^2$ contains at most $f(n)$ many sets of four points which are
'degenerate' in the sense that some pair are the same distance apart. Estimate
$f(n)$ - in particular, is it true that $f(n)\leq n^{3+o(1)}$?

**Status.** Claimed.
[[problems/distance_problems/E1087/claims/2026_12_12_howe_et_al|Howe, Huffman, Kohlmeyer and Kruer]]
and the
[[problems/distance_problems/E1087/claims/2026_12_12_gus|account gus]]
claim the upper bound $f(n)\le n^{3+o(1)}$. Both count repetitions
between segments sharing an endpoint as well as between disjoint segments.

**Source.** [erdosproblems.com/1087](https://www.erdosproblems.com/1087),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1087,
https://www.erdosproblems.com/1087.

**References.**

- [ErPu71] Erdős, Paul and Purdy, George, Some extremal problems in geometry. J.
  Combinatorial Theory Ser. A (1971), 246-252.

**Formalization.** The
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/ErdosProblems/1087.lean)
is a target of
[[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_1|the four authors' Lean development]].
Conjectures.io reports a Lean proof by gus of its
[[../library/distance_problems/conjectures_io_2026_erdos_purdy_degenerate_quadruples/bounty_target|corresponding target]].
Neither development was replayed here.

## Current assessment

Both claims would answer the definite question about the exponent. With
the grid lower bound they would give $\log f(n)/\log n\to3$. The finer
estimate remains open, in particular whether $f(n)\ll n^3\log n$.

## Known Results

[[../library/distance_problems/erdos_1971_extremal_problems_geometry/question_p251|Erdős and Purdy]]
state $n^3\log n\ll f(n)\ll n^{7/2}$ without proofs on p. 251.
[[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1|Lemma 2.1 of Howe et al.]]
gives the grid argument and relates $f(n)$ to the maximum $M(n)$ of the
number of triples $(x,\{y,z\})$ of distinct points with $|x-y|=|x-z|$.
Their
[[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2|Theorem 2]]
claims $M(n)\ll_\varepsilon n^{2+\varepsilon}$ for every $\varepsilon>0$,
including collinear triples. Their upper bound for $f(n)$ also controls
disjoint equal segments by Cauchy–Schwarz. The Conjectures.io review
describes a reduction to isosceles triples as well.

## Route analysis

The [[research/geometric_configuration_interfaces/distance_subsets|repeated
distances and geometric sidon subsets]] account records the following scope. The
author-recorded L29 separates disjoint equal-distance pairs from isosceles
triples with arbitrary fourth points. With the external Guth–Katz energy bound,
the proposed $n^{3+o(1)}$ upper bound is equivalent to a uniform $n^{2+o(1)}$
isosceles-triple bound, including midpoint triples.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/conjectures_io_2026_erdos_purdy_degenerate_quadruples/_index|conjectures_io_2026_erdos_purdy_degenerate_quadruples]]
- [[../library/distance_problems/conjectures_io_2026_erdos_purdy_degenerate_quadruples/bounty_target|conjectures_io_2026_erdos_purdy_degenerate_quadruples / bounty_target]]
- [[../library/distance_problems/erdos_1971_extremal_problems_geometry/_index|erdos_1971_extremal_problems_geometry]]
- [[../library/distance_problems/erdos_1971_extremal_problems_geometry/question_p251|erdos_1971_extremal_problems_geometry / question_p251]]
- [[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/_index|howe_et_al_2026_repeated_distances_planar_four_point_sets]]
- [[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1|howe_et_al_2026_repeated_distances_planar_four_point_sets / lemma_2_1]]
- [[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_1|howe_et_al_2026_repeated_distances_planar_four_point_sets / theorem_1]]
- [[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2|howe_et_al_2026_repeated_distances_planar_four_point_sets / theorem_2]]

<!-- END problem library links -->
