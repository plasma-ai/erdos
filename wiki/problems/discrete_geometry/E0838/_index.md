---
name: problems/discrete_geometry/E0838
title: Problem 838
desc: |
  For the minimum number $f(n)$ of subsets in convex position among $n$
  points in the plane with no three collinear, $\log f(n)/(\log n)^2$
  tends to a positive constant.
tags:
- Geometry
- Convexity
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:53:37Z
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

**Status.** Yes.
[[problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
proved that the limit exists and is positive. With natural logarithms,
$\ln f(n)\sim c(\ln n)^2$ for some $1/(8\ln 2)\le c\le 1/\ln 2$.

**Source.** [erdosproblems.com/838](https://www.erdosproblems.com/838), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #838,
https://www.erdosproblems.com/838.

**References.**

- [Er78c] Erdős, P., Some more problems on elementary geometry. Austral. Math.
  Soc. Gaz. (1978), 52-54.

**Formalization.** The statement is in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/838.lean).
Qin Zhao formalized the proof of
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|convergence]],
the
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|bounds on the limit]]
and the
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_i|logarithmic asymptotic]]
in Lean.

## Current assessment

Each point of a counted subset lies outside the convex hull of its other
points. Points of the ambient set outside the subset may lie in that hull.
The count includes the empty set, singletons and pairs.

Choose coordinates with distinct abscissae. Cups and caps are chains
whose successive slopes increase and decrease, respectively, from left
to right. Count nonempty chains, including singletons and pairs in both
counts. Let $g(n)$ be the minimum product of the two counts over admissible
sets of $n$ points in such coordinates. Howe, Huffman, Kohlmeyer and Kruer
show that $\log g(n)-\log f(n)=o((\log n)^2)$.

Put $a_n=\log g(n)/(\log n)^2$. For each sufficiently large target
size $N$, the authors start with a much larger set minimizing the
product at a size $n$ where $a_n$ is close to its lower limit. They
select $N$ points while controlling the two chain counts. This gives
$a_N\le\liminf_{n\to\infty}a_n+\varepsilon$ for each $\varepsilon>0$
and all sufficiently large $N$. Thus $a_n$ converges, and the comparison
gives the same limit for $\log f(n)/(\log n)^2$.

In base two, put $L=\log_2 n$ and $c_*=c\ln 2$. Then
$\log_2 f(n)=c_*L^2+o(L^2)$, with $1/8\le c_*\le1$. Section 8 of the
manuscript proposes a formula for $c_*$ but gives no numerical value.
[[../library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Theorem 1]]
also claims the stronger one-sided estimate
$\log_2 f(n)\le c_*L^2+O(L^{19/10})$.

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
- [[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_i|zhao_2026_jsp_000694_formalization / erdos_838_parts_i]]
- [[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|zhao_2026_jsp_000694_formalization / erdos_838_parts_ii]]

<!-- END problem library links -->
