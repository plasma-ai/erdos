---
name: problems/discrete_geometry/E0838
title: Problem 838
desc: |
  Asks to estimate the least number $f(n)$ of distinct convex subsets determined
  by $n$ points in the plane with no three collinear, and in particular whether
  $\log f(n)/(\log n)^2$ tends to a constant.
tags:
- Geometry
- Convexity
status: claimed
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 838

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0838/claims/_index|claims/]]: The 1 claim page of Problem 838, from which the problem's standing derives.

***

**Statement.** Let $f(n)$ be maximal such that any $n$ points in $\mathbb{R}^2$,
with no three on a line, determine at least $f(n)$ different convex subsets.
Estimate $f(n)$ - in particular, does there exist a constant $c$ such that

$$
\lim \frac{\log f(n)}{(\log n)^2}=c?
$$

**Status.** Howe, Huffman, Kohlmeyer and Kruer
[[problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|claim]]
that the limit exists and is positive. They give a formula for the constant
but no numerical value.

**Source.** [erdosproblems.com/838](https://www.erdosproblems.com/838), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #838,
https://www.erdosproblems.com/838.

**References.**

- [Er78c] Erdős, P., Some more problems on elementary geometry. Austral. Math.
  Soc. Gaz. (1978), 52-54.

**Formalization.** The statement is in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/838.lean).
Qin Zhao's Lean development states
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|convergence]]
and
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|bounds on the limit]].

## Current assessment

The count is of subsets in convex position. Other points may lie in their
convex hulls. With logarithms to base two,
[[../library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Theorem 1]]
of Howe, Huffman, Kohlmeyer and Kruer claims
$\log_2 f(n)=(c_*+o(1))(\log_2 n)^2$ for a positive $c_*$. For natural
logarithms the proposed limit is $c_*/\ln 2$. The argument compares $f(n)$
with a minimum product of cup and cap counts. It then seeks to transfer
the lower limit for the normalized logarithm of that product to all
sufficiently large sizes.

The sources examined include the 1978 paper, the authors' version 1 and
Zhao's formalization. The new statements were checked, without independent
proof review or Lean replay.

## Known Results

Erdős [Er78c],
[[../library/discrete_geometry/erdos_1978_more_problems_elementary_geometry/inequality_2|inequality (2)]],
proved that $\log f(n)$ has order $(\log n)^2$. His
[[../library/discrete_geometry/erdos_1978_more_problems_elementary_geometry/conjecture_p53|question on p. 53]]
asks whether the ratio converges.

## Route analysis

The [[research/geometric_configuration_interfaces/convex_subsets|convex-polygon
thresholds and subset counts]] account records the following scope. Double
counting, for $n\ge M=ES(k)$, gives at least $\binom nk/\binom Mk$ convex $k$-subsets.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/erdos_1978_more_problems_elementary_geometry/_index|erdos_1978_more_problems_elementary_geometry]]
- [[../library/discrete_geometry/erdos_1978_more_problems_elementary_geometry/conjecture_p53|erdos_1978_more_problems_elementary_geometry / conjecture_p53]]
- [[../library/discrete_geometry/erdos_1978_more_problems_elementary_geometry/inequality_2|erdos_1978_more_problems_elementary_geometry / inequality_2]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/_index|erdos_1981_applications_graph_theory_combinatorial_methods_number]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/convex_subsets_p140|erdos_1981_applications_graph_theory_combinatorial_methods_number / convex_subsets_p140]]
- [[../library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/_index|howe_et_al_2026_minimum_number_convex_subsets_planar_point_set]]
- [[../library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|howe_et_al_2026_minimum_number_convex_subsets_planar_point_set / theorem_1]]
- [[../library/discrete_geometry/suk_2017_erdos_szekeres_convex_polygon_problem/_index|suk_2017_erdos_szekeres_convex_polygon_problem]]
- [[../library/discrete_geometry/suk_2017_erdos_szekeres_convex_polygon_problem/theorem_1_1|suk_2017_erdos_szekeres_convex_polygon_problem / theorem_1_1]]
- [[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/_index|zhao_2026_jsp_000694_formalization]]
- [[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|zhao_2026_jsp_000694_formalization / c_star_pos_and_bounds]]
- [[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|zhao_2026_jsp_000694_formalization / erdos_838_parts_ii]]

<!-- END problem library links -->
