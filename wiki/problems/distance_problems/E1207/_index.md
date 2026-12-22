---
name: problems/distance_problems/E1207
title: Problem 1207
desc: |
  Lee, Pohoata and Zhu prove $P_2(n)<n^{1-c}$ for some $c>0$ and all
  large $n$, counting collinear midpoint triples as isosceles. The
  general estimate for $P_d(n)$ remains open.
tags:
- Geometry
- Distances
status: solved
claim: proved
parts: [planar_saving]
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 1207

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E1207/claims/_index|claims/]]: The 1 claim page of Problem 1207, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $P_d(n)$ be such that in any set of $n$ points in
$\mathbb{R}^d$ there exist at least $P_d(n)$ many points which do not contain an
isosceles triangle. Estimate $P_d(n)$ - in particular, is it true that

$$
P_2(n)<n^{1-c}
$$

for some constant $c>0$?

**Formulation.** For each set of $n$ distinct points, take the maximum
size of a subset containing no three distinct points $x,y,z$ with
$|x-y|=|x-z|$. The minimum of these maxima is $P_d(n)$. This counts
three equally spaced collinear points as an isosceles triangle, in
agreement with the interpretation by three-term progressions for
$d=1$. The planar power saving is the only definite part,
`planar_saving`. The request for a general estimate has no specified
target.

**Status.** Yes.
[[problems/distance_problems/E1207/claims/2026_07_06_lee_pohoata_zhu|Lee, Pohoata and Zhu]]
prove $P_2(n)<n^{1-c}$ for some absolute $c>0$ and all sufficiently
large $n$ [LPZ26, Corollary 3(2)]. The general estimate for $P_d(n)$
and the sharp exponent even in the plane remain open.

**Source.** [erdosproblems.com/1207](https://www.erdosproblems.com/1207),
accessed 2026-09-04 and 2026-10-07. Cite as: T. F. Bloom, Erdős Problem #1207,
https://www.erdosproblems.com/1207.

**References.**

- [BMP05] Brass, Peter and Moser, William and Pach, János, Research problems in
  discrete geometry. (2005), xii+499.
- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.
- [LPZ26] S. Lee, C. Pohoata, and D. G. Zhu, The Minkowski grid has robustly
  many repeated distances.
  [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|arXiv:2607.05374v1]],
  6 July 2026, pp. 2–7.
- [PaTa02] Pach, János and Tardos, Gábor, Isosceles triangles determined by a
  planar point set. Graphs Combin. 18 (2002), 769-779.

**Formalization.** See the [formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1207.lean).
The planar answer here rests on the written proof.

## Current assessment

**The planar upper bound.** In
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|Theorem 2]]
the authors choose $n$ points from a Minkowski grid. The same set
$P$ works for every subset $A\subseteq P$ of size $m\ge2$. Some
positive distance, which may depend on $A$, occurs on at least
$bm^2/n^{1-\delta}$ ordered pairs of distinct points of $A$, where
$b,\delta>0$ are absolute.

If $A$ contains no isosceles triangle, the graph joining pairs at
any one positive distance is a matching. Two neighbors of the same
point would give a forbidden triple, even if they were opposite
endpoints of a diameter. The number of ordered pairs at that distance
is at most $m$, so $m\le b^{-1}n^{1-\delta}$. This bounds the largest
isosceles-free subset of $P$, hence also $P_2(n)$.
Taking $0<c<\delta$ absorbs the constant for large $n$. The
[[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3|isosceles conclusion of Corollary 3]]
gives the corresponding threshold for every subset of the construction.

The erdosproblems.com remark of 7 September 2026 credits [LPZ26]
with the planar answer. The catalog labeled the problem OPEN up
to 6 October 2026 because the general estimate remained open.

**Known bounds.** By the erdosproblems.com remarks, Erdős [Er80] attributes the
problem to Riddell and notes that $P_d(n)>n^{\epsilon_d}$ with $\epsilon_d\to 0$
as $d\to\infty$: a subset with all distances distinct contains no isosceles
triangle, so for $d\ge2$ one has $P_d(n)\ge f_d(n)\ge n^{1/(3d-3)-o(1)}$,
with $f_d(n)$ as in
[[problems/distance_problems/E1208/_index|Problem 1208]]. In the plane, the
bound of
[[../library/distance_problems/pach_2002_isosceles_triangles_determined_planar_point_set/theorem_1|[PaTa02], Theorem 1]]
on the number of isosceles triangles, combined with random deletion, gives
$P_2(n)\gg_\varepsilon n^{2e/(5e-1)-\varepsilon}$ for every $\varepsilon>0$,
where $2e/(5e-1)\approx0.4318$. The case $d=1$ asks for sets without
three-term arithmetic progressions, the case $k=3$ of
[[problems/additive_combinatorics/E0201/_index|Problem 201]].

**Earlier grid bound.** Croot, Mao, Pohoata, Sheffer and Yip's
[[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/theorem_1_4|Theorem 1.4]]
on the ordinary square grid gives an upper bound of
$n\exp(-c'\log n/\log\log n)$ up to a constant for some $c'>0$.
The authors also announce the power saving on p. 35, (18), with the
proof deferred. The construction in [LPZ26] uses totally real number
fields of growing degree.

**Regular polygons.** Section 5.3 of [BMP05] asserts that the regular
polygon gives $P_2(n)\ll n^{1/2}$ but gives no details, and erdosproblems.com
disputes the assertion: the isosceles triangles on the vertices of a regular
polygon correspond to three-term progressions among the vertex indices, so the
polygon bounds $P_2(n)$ only by about $r_3(n)$, the largest size of a
progression-free subset of $\{1,\ldots,n\}$. The assertion has no proof to
record. The
[[research/geometric_configuration_interfaces/distance_subsets|discussion of repeated distances]]
gives a family of regular polygons whose largest isosceles-free
subsets grow faster than the square root of the number of vertices.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/_index|croot_2026_combinatorial_large_sieve_sidon_sets_distances]]
- [[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/theorem_1_4|croot_2026_combinatorial_large_sieve_sidon_sets_distances / theorem_1_4]]
- [[../library/additive_bases/croot_2026_combinatorial_large_sieve_sidon_sets_distances/theorem_1_5|croot_2026_combinatorial_large_sieve_sidon_sets_distances / theorem_1_5]]
- [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances]]
- [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3|lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances / corollary_3]]
- [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5|lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances / lemma_5]]
- [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6|lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances / lemma_6]]
- [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4|lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances / proposition_4]]
- [[../library/distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2|lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances / theorem_2]]
- [[../library/distance_problems/pach_2002_isosceles_triangles_determined_planar_point_set/_index|pach_2002_isosceles_triangles_determined_planar_point_set]]
- [[../library/distance_problems/pach_2002_isosceles_triangles_determined_planar_point_set/theorem_1|pach_2002_isosceles_triangles_determined_planar_point_set / theorem_1]]
- [[../library/distance_problems/pach_2002_isosceles_triangles_determined_planar_point_set/theorem_2|pach_2002_isosceles_triangles_determined_planar_point_set / theorem_2]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/_index|sheffer_2014_distinct_distances_open_problems_current_bounds]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/problem_26|sheffer_2014_distinct_distances_open_problems_current_bounds / problem_26]]

<!-- END problem library links -->
