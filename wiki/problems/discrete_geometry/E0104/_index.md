---
name: problems/discrete_geometry/E0104
title: Problem 104
desc: |
  The maximum number of distinct unit circles through at least three
  of $n$ points in the plane is $o(n^2)$.
tags:
- Geometry
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:15:20Z
---

# Problem 104

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0104/claims/_index|claims/]]: The 5 claim pages of Problem 104, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Given $n$ points in $\mathbb{R}^2$ the number of distinct unit
circles containing at least three points is $o(n^2)$.

**Status.** Yes. The
[[problems/discrete_geometry/E0104/claims/2026_12_12_erdos_104_research_project|Erdős 104 research project]]
proved the $o(n^2)$ bound. Epoch AI reports an earlier proof by GPT-6.2
Astra. The stronger $O(n^{3/2})$ question remains open.

**Source.** [erdosproblems.com/104](https://www.erdosproblems.com/104), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #104,
https://www.erdosproblems.com/104.

**References.**

- [El84] Elekes, G., $n$ points in the plane can determine $n^{3/2}$ unit
  circles. Combinatorica (1984), 131.
- [Er75h] Erdős, P., Some problems on elementary geometry. Austral. Math. Soc.
  Gaz. (1975), 2-3.
- [Er81d] Erdős, P., Some applications of graph theory and combinatorial methods
  to number theory and geometry. Algebraic methods in graph theory, Vol. I, II
  (Szeged, 1978) (1981), 137-148.
- [Er92e] Erdős, Pál, Some Unsolved problems in Geometry, Number Theory and
  Combinatorics. Eureka (1992), 44-48.
- [HaMe86] Harborth, Heiko and Mengersen, Ingrid, Point sets with many unit
  circles. Discrete Math. (1986), 193-197.

**Formalization.** ThVerg's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|Lean proof]]
establishes the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/104.lean),
which takes the maximum over all $n$-point planar sets. Epoch AI's
[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_104|Lean submission]]
uses the same counting definitions. The later Lean results are listed
below.

## Current assessment

Each unit circle counted here contains at least three pairs of points,
and each pair lies on at most two unit circles. Hence the maximum $U(n)$
is at most $n(n-1)/3$, as Harborth and Mengersen [HaMe86] note. In
[Er81d] Erdős states the weaker bound $n(n-1)$
([[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/unit_circles_p143|source page]]).
Elekes [El84] gives $U(n)\gg n^{3/2}$, as erdosproblems.com reports.
In [Er92e] Erdős asked for the matching upper bound.

In the plane of possible centers, each point gives a unit circle. The
problem counts distinct crossings incident to at least three of these
circles. A crossing counts once even if more than three circles pass
through it. The Erdős 104 research project uses finite windows in this
plane to rule out a positive quadratic count for arbitrarily large $n$.
Epoch AI's argument reduces such a count to incidence patterns realizable
in arbitrarily small disks. Aydin Heugh claims the stronger estimate

$$
U(n)\le n^2\exp\left(-c\frac{\log\log n}{\log\log\log n}\right)
$$

for some $c>0$ and all sufficiently large $n$. The exponential factor
tends to zero more slowly than $n^{-\varepsilon}$ for every fixed
$\varepsilon>0$, so this estimate alone does not reach the order
suggested by Elekes's construction.

## Known results

The earliest full claim found is
[[problems/discrete_geometry/E0104/claims/2026_12_10_gpt_6_2_astra|Epoch AI's posting]]
of 10 December 2026. On 12 December the
[[problems/discrete_geometry/E0104/claims/2026_12_12_erdos_104_research_project|Erdős 104 research project]]
submitted the same bound. Conjectures.io dates its verification of
[[problems/discrete_geometry/E0104/claims/2026_12_12_jenw1n|JenW1N's proof]]
to the same day. The submission by
[[problems/discrete_geometry/E0104/claims/2026_12_13_soyo174_aku|soyo174-aku]]
followed on 13 December. The
[[problems/discrete_geometry/E0104/claims/2026_12_19_heugh|quantitative extension]]
of 19 December builds on the last development.

An
[argument dated 11 December](https://itsdavis.com/solved-conjectures/results/erdos-104-unit-circles/algebraic/)
curated by OpenAI Codex and Cinna Davis treats points on a real
algebraic curve of bounded degree.
[Siddhartha Mahajan and Paras Chopra](https://siddhartha-mahajan.github.io/math/a003829-unit-circles/)
and [Hanchu Huang](https://zenodo.org/records/24786924) study the cases
of nine and ten points respectively.

One result of 2026 is recorded here because it concerns unit distances
among planar points and could be mistaken for progress on this problem.
OpenAI's preprint *A power saving for planar unit distances* (OpenAI Math
Release, 23 September 2026, [pinned
PDF](https://github.com/openai/math/blob/adc7f1241/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf),
carded at
[[../library/distance_problems/openai_2026_power_saving_planar_unit_distances/_index|openai_2026_power_saving_planar_unit_distances]])
proves that for some absolute $\beta<4/3$ every $n$-point planar set has at
most $O(n^\beta)$ unordered pairs at unit distance. That is a bound on unit
distances, a statement about pairs of points; this problem asks about unit
circles through at least three of the points. Neither that preprint nor the
release's companion *The weak pinned planar distance theorem*, carded at
[[../library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/_index|openai_2026_weak_pinned_planar_distance_theorem]],
which concerns the distinct distances from a point, states or cites a bound on
the number of unit circles through at least three of the points. The
unit-distance preprint does use point–unit-circle incidence bounds (its
Proposition 2.3 is Székely's bound weakened by a $\log^2$ factor), but only near
the balanced scale, and at the three-rich end such bounds give nothing below
$n^2$.

## Route analysis

The [[research/geometric_configuration_interfaces/circumradii|circle counts and
distinct circumradii]] account records the following scope. A pair lies on at
most two unit circles, so 3U <= 2 binom(n,2), giving U <= n(n-1)/3 only.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|epoch_ai_2026_lean_open_problems_results]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_104|epoch_ai_2026_lean_open_problems_results / erdos_104]]
- [[../library/discrete_geometry/erdos_1975_problems_elementary_geometry/_index|erdos_1975_problems_elementary_geometry]]
- [[../library/discrete_geometry/erdos_1975_problems_elementary_geometry/equation_1|erdos_1975_problems_elementary_geometry / equation_1]]
- [[../library/discrete_geometry/erdos_1975_problems_elementary_geometry/equation_2|erdos_1975_problems_elementary_geometry / equation_2]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/_index|erdos_1981_applications_graph_theory_combinatorial_methods_number]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/unit_circles_p143|erdos_1981_applications_graph_theory_combinatorial_methods_number / unit_circles_p143]]
- [[../library/discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/_index|heugh_2026_quantitative_bound_three_rich_unit_circles]]
- [[../library/discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/erdos104_extended|heugh_2026_quantitative_bound_three_rich_unit_circles / erdos104_extended]]
- [[../library/discrete_geometry/jenw1n_2026_erdos_problem_104/_index|jenw1n_2026_erdos_problem_104]]
- [[../library/discrete_geometry/jenw1n_2026_erdos_problem_104/target|jenw1n_2026_erdos_problem_104 / target]]
- [[../library/discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/_index|soyo174_aku_2026_unit_circles_through_at_least_three_points]]
- [[../library/discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/solution|soyo174_aku_2026_unit_circles_through_at_least_three_points / solution]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|thverg_2026_erdos_101_102_104_588_655_lean]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|thverg_2026_erdos_101_102_104_588_655_lean / erdos_104]]
- [[../library/distance_problems/openai_2026_power_saving_planar_unit_distances/_index|openai_2026_power_saving_planar_unit_distances]]
- [[../library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/_index|openai_2026_weak_pinned_planar_distance_theorem]]

<!-- END problem library links -->
