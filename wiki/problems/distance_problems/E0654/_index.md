---
name: problems/distance_problems/E0654
title: Problem 654
desc: |
  Asks to estimate how many distinct distances to the others some point must
  have, among any $n$ points in the plane with no four on a circle.
tags:
- Geometry
- Distances
parts:
- near_one
- one_third
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 654

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0654/claims/_index|claims/]]: The 2 claim pages of Problem 654, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Let $f(n)$ be such that, given any $x_1,\ldots,x_n\in
\mathbb{R}^2$ with no four points on a circle, there exists some $x_i$ with at
least $f(n)$ many distinct distances to other $x_j$. Estimate $f(n)$ - in
particular, is it true that

$$
f(n)>(1-o(1))n?
$$

Or at least

$$
f(n) > (1/3+c)n
$$

for some $c>0$, for all large $n$?

**Status.** Claimed.
[[problems/distance_problems/E0654/claims/2026_01_29_feng|Feng et al.]]
claim a negative answer to the first question, crediting Aletheia with
a construction giving $f(4m)<3m$ for $m\ge10$.
[[problems/distance_problems/E0654/claims/2026_11_27_codex|Codex]] claims
a positive answer to the second question even for the average number of
distinct distances from a point.

**Source.** [erdosproblems.com/654](https://www.erdosproblems.com/654), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #654,
https://www.erdosproblems.com/654.

**References.**

- [Er87b] Erdős, P., Some combinatorial and metric problems in geometry.
  Intuitive geometry (Siófok, 1985) (1987), 167-177.
- [Er97e] Erdős, Paul, Some of my favourite unsolved problems. Math. Japon.
  (1997), 527-537.
- [ErPa90] Erdős, P. and Pach, J., Variations on the theme of repeated
  distances. Combinatorica (1990), 261-269.
- [Fe26] T. Feng et al, Semi-Autonomous Mathematics Discovery with Gemini: A
  Case Study on the Erdős Problems. arXiv:2601.22401 (2026).

**Formalization.** The
[[problems/distance_problems/E0654/claims/2026_01_29_feng|first claim]]
links two Lean developments of the counterexample bound. The
[[problems/distance_problems/E0654/claims/2026_11_27_codex|second claim]]
links a Lean development of the one-third bound and its comparison with
the Formal Conjectures statement. None was replayed here.

## Current assessment

The two claims leave the best asymptotic coefficient in the estimate of
$f(n)$ undetermined. Both permit collinear points. The counterexamples on
two axes do not answer the near-one question with no three points on a line.

## Known Results

For $n=4m$, $m\ge10$, the
[[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3|construction of Feng et al.]]
places signed powers of two and three on perpendicular axes. From any
point the $2m$ sites on the opposite axis give only $m$ distances.
[[../library/distance_problems/veljjanoski_2026_erdos_654_distinct_distances_point/erdos_654|Veljjanoski]]
claims the same upper bound using even and odd integers.

For all large $n$ the
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third|one-third theorem]]
claims that the sum of the $n$ distance counts exceeds $(1/3+c)n^2$ for
an absolute $c>0$. It requires the restriction on every circle, including
those whose centers are outside the set.

## Route analysis

The [[research/distance_multiplicity_interfaces/counts|Distance counts,
multiplicities and pinned occupancy]] account records the following scope.
Writing $r_j$ for the number of radii through exactly $j$ other points gives
$3d-(n-1)=2r_1+r_2$ when no four points are cocircular. The desired improvement
requires a linear deficit on the right; the identity alone does not supply it.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third|davis_2026_solved_conjectures / erdos_654_one_third]]
- [[../library/discrete_geometry/erdos_1987_combinatorial_metric_problems_geometry/_index|erdos_1987_combinatorial_metric_problems_geometry]]
- [[../library/discrete_geometry/erdos_1987_combinatorial_metric_problems_geometry/conjecture_p168|erdos_1987_combinatorial_metric_problems_geometry / conjecture_p168]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/_index|chojecki_2026_erdos_problem_655_natural_repairs_exact]]
- [[../library/distance_problems/chojecki_2026_erdos_problem_655_natural_repairs_exact/lemma_2_1|chojecki_2026_erdos_problem_655_natural_repairs_exact / lemma_2_1]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/_index|feng_2026_semi_autonomous_mathematics_discovery_gemini_case]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_3|feng_2026_semi_autonomous_mathematics_discovery_gemini_case / theorem_3]]
- [[../library/distance_problems/ukniusanqian_alt_2026_erdos654_lean/_index|ukniusanqian_alt_2026_erdos654_lean]]
- [[../library/distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_654|ukniusanqian_alt_2026_erdos654_lean / erdos_654]]
- [[../library/distance_problems/veljjanoski_2026_erdos_654_distinct_distances_point/_index|veljjanoski_2026_erdos_654_distinct_distances_point]]
- [[../library/distance_problems/veljjanoski_2026_erdos_654_distinct_distances_point/erdos_654|veljjanoski_2026_erdos_654_distinct_distances_point / erdos_654]]

<!-- END problem library links -->
