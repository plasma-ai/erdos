---
name: problems/discrete_geometry/E0102
title: Problem 102
desc: |
  For fixed $c>0$, at least $cn^2$ lines through four or more of $n$
  planar points force the maximum number of collinear points to tend
  to infinity. The rate remains open.
tags:
- Geometry
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:15:20Z
---

# Problem 102

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0102/claims/_index|claims/]]: The 3 claim pages of Problem 102, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Let $c>0$ and $h_c(n)$ be such that for any $n$ points in
$\mathbb{R}^2$ such that there are $\geq cn^2$ lines each containing more than
three points, there must be some line containing $h_c(n)$ many points. Estimate
$h_c(n)$. Is it true that, for fixed $c>0$, we have $h_c(n)\to \infty$?

**Convention.** Take $h_c(n)$ to be the largest guaranteed lower bound
on the number of points on some line. This is the minimum of the maximum
collinearity over all qualifying sets, with value $\infty$ if none exist.

**Status.** Yes. The
[[problems/discrete_geometry/E0102/claims/2026_12_12_planar_incidence_project|Planar incidence project]]
proved that $h_c(n)\to\infty$ for each fixed $c>0$. The rate of
divergence remains open.

**Source.** [erdosproblems.com/102](https://www.erdosproblems.com/102), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #102,
https://www.erdosproblems.com/102.

**References.**

- [Er95] Erdős, Paul, Some of my favourite problems in number theory,
  combinatorics, and geometry. Resenhas (1995), 165-186.

**Formalization.** ThVerg's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|Lean proof]]
establishes the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/102.lean)
in the real affine plane.
[[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/target|JenW1N's reported target]]
states the same divergence.

## Current assessment

For each $c>0$ and each natural number $M$, the Planar incidence project
gives a threshold $N(c,M)$ beyond which every qualifying set has at
least $M$ points on one line. The threshold is uniform over the point
sets. The theorem gives no explicit bound on it.

For $n\ge1$, fewer than $n^2/12$ lines can contain at least four points.
Each such line accounts for at least six pairs and no pair lies on two
lines. Thus only $0<c<1/12$ needs consideration.

The divergence question is equivalent to asking whether, for every
fixed cap $K\ge4$ on the number of points on a line, the number of
lines containing four or more points is $o_K(n^2)$. Indeed, a failure
for some fixed $K$ gives arbitrarily large sets with at least $cn^2$
such lines for some $c>0$. Conversely, if the bound holds for every $K$,
then the density condition eventually forces more than $K$ points on a
line for every fixed $K$.

The bound for fixed $K$ thus also gives
[[problems/discrete_geometry/E0101/_index|the case of no five collinear]]
and the bound on
[[problems/discrete_geometry/E0588/_index|lines containing exactly $K$ points]].

## Known results

- [[../library/discrete_geometry/currier_2025_more_pointsets_many_rich_lines/theorem_1_3|Currier's Theorem 1.3]]
  describes real product sets with quadratically many lines through
  at least four points and maximum collinearity of order $\sqrt n$.
- [[problems/discrete_geometry/E0102/claims/2026_12_12_jenw1n|JenW1N]]
  claims the bound for each fixed cap. The Conjectures.io review describes
  a dual construction and an obstruction over a number field.
- The Planar incidence project's
  [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|manuscript]]
  states the bound in the real projective plane. Its argument uses
  cross-ratios of four points and a bound on restricted sumsets.
- [[problems/discrete_geometry/E0102/claims/2026_12_13_thrubwell|Nempnett Thrubwell]]
  claims that the number of collinear four-tuples is $o_K(n^2)$ under the
  same cap. Each counted line contains a different four-tuple.

## Route analysis

The [[research/geometric_configuration_interfaces/rich_lines|rich lines and
real-planar realization]] account records the following scope. Currier Theorem
1.3 with alpha=1/2 supplies quadratic rich-line constructions on a balanced
Cartesian product, with maximum collinearity O(sqrt(n)), not a constant.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/currier_2025_more_pointsets_many_rich_lines/_index|currier_2025_more_pointsets_many_rich_lines]]
- [[../library/discrete_geometry/currier_2025_more_pointsets_many_rich_lines/theorem_1_3|currier_2025_more_pointsets_many_rich_lines / theorem_1_3]]
- [[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/_index|jenw1n_2026_lean_proof_erdos_problem_102]]
- [[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/target|jenw1n_2026_lean_proof_erdos_problem_102 / target]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/_index|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey / corollary_1_1]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey / main_theorem]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|thverg_2026_erdos_101_102_104_588_655_lean]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|thverg_2026_erdos_101_102_104_588_655_lean / erdos_102]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|thverg_2026_erdos_101_102_104_588_655_lean / theorem_1_1]]

<!-- END problem library links -->
