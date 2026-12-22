---
name: problems/distance_problems/E1087
title: Problem 1087
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove that the maximum number of
  four-point subsets with a repeated distance among $n$ points in the
  plane is $n^{3+o(1)}$.
tags:
- Geometry
- Distances
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:15:20Z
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

**Status.**
[[problems/distance_problems/E1087/claims/2026_12_12_howe_et_al|Howe, Huffman, Kohlmeyer and Kruer]]
prove $f(n)=n^{3+o(1)}$. For every $\varepsilon>0$ they obtain
$f(n)<n^{3+\varepsilon}$ for all sufficiently large $n$. Each qualifying
four-set counts once. The two equal-length segments may share an
endpoint or have four distinct endpoints.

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
The [[problems/distance_problems/E1087/claims/2026_12_12_gus|account gus]]
also claims a Lean proof. Conjectures.io reports verification of its
[[../library/distance_problems/conjectures_io_2026_erdos_purdy_degenerate_quadruples/bounty_target|corresponding target]].
Neither development was replayed here.

## Current assessment

The answer to the exponent question is yes. Howe, Huffman, Kohlmeyer
and Kruer group isosceles triples by the circle about the apex through
the other two points. They also group the same triples by the
perpendicular bisector of the base. Once they fix that line, they
can sample the apex and one base endpoint independently. In
[[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_1|Theorem 1]]
they combine their upper bound with the grid lower bound
$f(n)\gg n^3\log n$ to obtain $\log f(n)/\log n\to3$. Their argument
leaves open whether $f(n)\ll n^3\log n$.

## Known Results

[[../library/distance_problems/erdos_1971_extremal_problems_geometry/question_p251|Erdős and Purdy]]
state $n^3\log n\ll f(n)\ll n^{7/2}$ without proofs on p. 251.
[[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1|Lemma 2.1 of Howe et al.]]
gives the grid argument and relates $f(n)$ to the maximum $M(n)$ of the
number of triples $(x,\{y,z\})$ of distinct points with $|x-y|=|x-z|$.
Their
[[../library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2|Theorem 2]]
gives $M(n)\ll_\varepsilon n^{2+\varepsilon}$ for every $\varepsilon>0$,
including collinear triples. Each triple extends to $n-3$ four-sets
when $n\ge4$, and each four-set contains at most twelve marked triples.
For disjoint equal segments Cauchy–Schwarz gives an upper bound of
$n(2M(n)+n(n-1))$ for the number of four-sets they determine. Using
the triple estimate with $\varepsilon/2$ leaves a factor of
$n^{\varepsilon/2}$ to absorb the constant strictly.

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
