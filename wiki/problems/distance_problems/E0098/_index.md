---
name: problems/distance_problems/E0098
title: Problem 98
desc: |
  Asks whether the least number $h(n)$ of distinct distances among $n$ points in
  the plane, with no three on a line and no four on a circle, satisfies
  $h(n)/n\to\infty$.
tags:
- Geometry
- Distances
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 98

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0098/claims/_index|claims/]]: The 1 claim page of Problem 98. The problem's standing derives from it.

***

**Statement.** Let $h(n)$ be such that any $n$ points in $\mathbb{R}^2$, with no
three on a line and no four on a circle, determine at least $h(n)$ distinct
distances. Does $h(n)/n\to \infty$?

**Status.** [[problems/distance_problems/E0098/claims/2026_12_15_thverg|ThVerg]]
claims that $h(n)/n\to\infty$.

**Source.** [erdosproblems.com/98](https://www.erdosproblems.com/98), snapshot
accessed 2026-09-05. Cite as: T. F. Bloom, Erdős Problem #98,
https://www.erdosproblems.com/98.

**References.**

- [EFPR93] Erdős, Paul and Füredi, Zoltán and Pach, János and Ruzsa, Imre Z.,
  The grid revisited. Discrete Math. (1993), 189--196.
- [Du08] A. Dumitrescu,
  [[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/_index|On distinct distances among points in general position and other related problems]].
  Period. Math. Hungar. 57 (2008), 165--176,
  [DOI 10.1007/s10998-008-8165-4](https://doi.org/10.1007/s10998-008-8165-4).
- [Ta24] T. Tao,
  [[../library/distance_problems/tao_2024_planar_point_sets_forbidden_4_point/_index|Planar point sets with forbidden 4-point patterns and few distinct distances]].
  [arXiv:2409.01343v1](https://arxiv.org/abs/2409.01343v1); Discrete Comput.
  Geom. 76 (2026), 643--651,
  [DOI 10.1007/s00454-025-00761-2](https://doi.org/10.1007/s00454-025-00761-2).
- [GGK25] A. Ghosal, R. Goenka, and P. Keevash,
  [[../library/distance_problems/ghosal_2025_subsets_lattice_cubes_avoiding_affine_spherical_degeneracies/_index|On subsets of lattice cubes avoiding affine and spherical degeneracies]].
  [arXiv:2509.06935v1](https://arxiv.org/abs/2509.06935v1); Discrete Comput.
  Geom. 76 (2026), 1886--1911,
  [DOI 10.1007/s00454-026-00853-7](https://doi.org/10.1007/s00454-026-00853-7).
- [GuKa15] L. Guth and N. H. Katz,
  [[../library/distance_problems/guth_2015_erdos_distinct_distance_problem_plane/_index|On the Erdős distinct distances problem in the plane]].
  Ann. of Math. (2) 181 (2015), 155--190,
  [DOI 10.4007/annals.2015.181.1.2](https://doi.org/10.4007/annals.2015.181.1.2).
- [Sh14] A. Sheffer,
  [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/_index|Distinct distances: open problems and current bounds]].
  [arXiv:1406.1949v3](https://arxiv.org/abs/1406.1949v3).

**Formalization.** The statement is recorded in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/98.lean).
ThVerg claims a Lean proof of
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98|the main statement]].
[nyapicom's Palomar entry of 19 December 2026](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000230&version=1)
concerns only the upper bound of [EFPR93].

## Current assessment

**The question (erdosproblems.com formulation accessed 2026-09-05).** The
statement above: whether the fewest distinct distances $h(n)$ determined by $n$
points in the plane with no three on a line and no four on a circle satisfies
$h(n)/n\to\infty$. erdosproblems.com reports that Erdős could not prove
$h(n)\geq n$ and records the upper constructions of Pach and of Erdős, Füredi,
Pach and Ruzsa [EFPR93]. ThVerg claims to rule out $Cn$ or fewer distances
for each fixed $C$ and all sufficiently large $n$. The formal argument
passes from that uniform lower bound to the minimum using the existence
of sets in general position of every size.

**Known results.** The best upper bound known here is that of Erdős, Füredi,
Pach and Ruzsa [EFPR93], $h(n)<n\exp(c\sqrt{\log n})$ for some $c>0$, as the
erdosproblems.com remarks report it; it improved Pach's $h(n)<n^{\log_23}$, also
reported there. [Du08] (p. 2) records the same bound, as $n2^{c\sqrt{\log n}}$,
for sets with the problem's two exclusions, and credits $O(n^{\log3/\log2})$ to
Erdős, Hickerson and Pach; the EFPR paper itself is not compiled here. The
constructions of [Du08] and [Ta24] in Progress below are much weaker,
$h(n)=O(n^2/\sqrt{\log n})$, because they exclude more: no parallelogram
[Du08], and none of Dumitrescu's eight four-point patterns [Ta24]. The
lower bound is linear: by Szemerédi's bound, proved as
[[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/lemma_3_1|Lemma 3.1]]
of Sheffer's survey [Sh14] (p. 5), any $n$ points in the plane with no three
on a line determine at least $\lceil(n-1)/3\rceil$ distinct distances, and
the survey's
[[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/problem_8|Problem 8]]
(p. 6) records the lower bound $\Omega(n)$ for points with the problem's two
exclusions. So $(n-1)/3\le h(n)<n\exp(c\sqrt{\log n})$. The Guth--Katz
bound $\gg n/\log n$ [GuKa15]
([[../library/distance_problems/guth_2015_erdos_distinct_distance_problem_plane/theorem_1_1|Theorem 1.1]])
holds for every planar set but is weaker here. Neither bound decides whether
$h(n)/n\to\infty$, and an upper construction does not by itself certify that
the problem is open.

[Adam McKenna](https://doi.org/10.5281/zenodo.23706854) claims
$h(n)>(1/3+1/40)n$ for $n\ge10^4$ under both exclusions.
[Péter Ágoston and Krishnendu Bhowmick](https://arxiv.org/abs/2611.25148)
claim at least $\lfloor n/3\rfloor+1$ distances for $n\ge4$ with just the
collinearity exclusion. This adds one to Szemerédi's bound when
$n\equiv0,1\pmod 3$ and agrees with it otherwise. Neither improvement
would give divergence.

**Search scope.** In addition to the catalog and the library sources above,
the search of 20 December 2026 covered the cited preprints, the Lean
postings, Palomar and the erdosproblems.ai discussion. The preprint bounds
are from the abstracts. ThVerg's statement and final reduction were read.
No proof was independently checked or replayed here.

## Progress

erdosproblems.com reports that Erdős could not prove $h(n)\geq n$, and reports
upper constructions of Pach and of Erdős--Füredi--Pach--Ruzsa [EFPR93]; the EFPR
paper is cited from the erdosproblems.com reference list, and its theorem is not
compiled here.

Dumitrescu [Du08] defines general position to mean no three collinear and no
four cocircular. Its
[[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/theorem_1|Theorem 1]]
constructs $n$ points satisfying these conditions, and also avoiding
parallelograms, with $O(n^2/\sqrt{\log n})$ distinct distances.

Tao [Ta24] gives a second upper construction aimed at the exact two E98
exclusions. Its
[[../library/distance_problems/tao_2024_planar_point_sets_forbidden_4_point/theorem_1_2|Theorem 1.2]]
(arXiv v1, p. 2) supplies fixed $c>0,L_0$ and sets
$A_L\subseteq\{0,\ldots,L-1\}^2$ with $|A_L|\geq cL$ for every sufficiently
large $L$.
[[../library/distance_problems/tao_2024_planar_point_sets_forbidden_4_point/remark_1_8|Remark 1.8]]
(p. 6) says those sets have no three collinear and no four concyclic, with
the one-line reason that a non-degenerate parabola over $\mathbf F_p$ has
these properties. That reason covers the collinearity half. The paper gives
no further argument for the concyclicity half, which rests on the remark's
assertion alone.

For an exact requested size $N$, reduce $c$ to at most one, take
$L=\lceil N/c\rceil$, and retain any $N$ points of $A_L$. Both exclusions
survive taking subsets. The ambient grid has
$O(L^2/\sqrt{\log L})=O(N^2/\sqrt{\log N})$ distances. This is an exact-$N$
upper construction and gives no new lower bound.

Ghosal, Goenka and Keevash [GGK25], Theorem 1.3 and
[[../library/distance_problems/ghosal_2025_subsets_lattice_cubes_avoiding_affine_spherical_degeneracies/corollary_1_4|Corollary 1.4]]
(arXiv v1, p. 3), give, for every sufficiently large $L$, at least $7L/12$
points of the $L\times L$ grid with no four collinear or cocircular. Collinear
triples remain allowed, so this is a nearby variant rather than an E98
construction.

The Tao and Ghosal--Goenka--Keevash statements above are those of the arXiv
v1 records; both papers have since appeared in Discrete & Computational
Geometry, as the references record.

## Route analysis

The [[research/distance_multiplicity_interfaces/counts|distance counts,
multiplicities and pinned occupancy]] account records the following scope. No
four cocircular implies every radius at each pin contains at most three other
points, so every length has at most 3n/2 unordered pairs and D >= ceil((n-1)/3).

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|thverg_2026_erdos_101_102_104_588_655_lean]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98|thverg_2026_erdos_101_102_104_588_655_lean / erdos_98]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/_index|chojecki_2026_erdos_problem_655_natural_repairs_exact]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/lemma_2_1|chojecki_2026_erdos_problem_655_natural_repairs_exact / lemma_2_1]]
- [[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/_index|dumitrescu_2008_distinct_distances_points_general_position]]
- [[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/theorem_1|dumitrescu_2008_distinct_distances_points_general_position / theorem_1]]
- [[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/theorem_2|dumitrescu_2008_distinct_distances_points_general_position / theorem_2]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/_index|erdos_1983_combinatorial_problems_geometry]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/problem_p54|erdos_1983_combinatorial_problems_geometry / problem_p54]]
- [[../library/distance_problems/erdos_1989_problem_leo_moser_about_repeated_distances/_index|erdos_1989_problem_leo_moser_about_repeated_distances]]
- [[../library/distance_problems/erdos_1989_problem_leo_moser_about_repeated_distances/theorem_1|erdos_1989_problem_leo_moser_about_repeated_distances / theorem_1]]
- [[../library/distance_problems/ghosal_2025_subsets_lattice_cubes_avoiding_affine_spherical_degeneracies/_index|ghosal_2025_subsets_lattice_cubes_avoiding_affine_spherical_degeneracies]]
- [[../library/distance_problems/ghosal_2025_subsets_lattice_cubes_avoiding_affine_spherical_degeneracies/corollary_1_4|ghosal_2025_subsets_lattice_cubes_avoiding_affine_spherical_degeneracies / corollary_1_4]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/_index|sheffer_2014_distinct_distances_open_problems_current_bounds]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/problem_8|sheffer_2014_distinct_distances_open_problems_current_bounds / problem_8]]
- [[../library/distance_problems/tao_2024_planar_point_sets_forbidden_4_point/_index|tao_2024_planar_point_sets_forbidden_4_point]]
- [[../library/distance_problems/tao_2024_planar_point_sets_forbidden_4_point/remark_1_8|tao_2024_planar_point_sets_forbidden_4_point / remark_1_8]]
- [[../library/distance_problems/tao_2024_planar_point_sets_forbidden_4_point/theorem_1_2|tao_2024_planar_point_sets_forbidden_4_point / theorem_1_2]]

<!-- END problem library links -->
