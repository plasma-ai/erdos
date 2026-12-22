---
name: problems/discrete_geometry/E1070
title: Problem 1070
desc: |
  Dúcz and Varga prove that for every sufficiently large $n$ some set
  of $n$ planar points has no subset of size at least $n/4$ avoiding
  unit distances. The sharp asymptotic bound remains open.
tags:
- Geometry
status: solved
claim: disproved
erdosproblems_label: open
parts: [quarter]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:15:20Z
---

# Problem 1070

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E1070/claims/_index|claims/]]: The 1 claim page of Problem 1070, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(n)$ be maximal such that, given any $n$ points in
$\mathbb{R}^2$, there exist $f(n)$ points such that no two are distance $1$
apart. Estimate $f(n)$. In particular, is it true that $f(n)\geq n/4$?

**Formulation.** The first question asks for an estimate with no target.
The only definite question is whether $f(n)\ge n/4$ for every positive
integer $n$.

**Status.** No.
[[problems/discrete_geometry/E1070/claims/2026_06_26_ducz_varga|Ákos Dúcz and Dániel Varga]]
proved that a finite planar unit-distance graph can have independence
ratio below $1/4$. In fact $f(n)<n/4$ for every sufficiently large $n$.
The sharp asymptotic estimate remains open.

**Source.** [erdosproblems.com/1070](https://www.erdosproblems.com/1070),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1070,
https://www.erdosproblems.com/1070.

**References.**

- [ACMVZ23] G. Ambrus, A. Csiszárik, M. Matolcsi, D. Varga, and P. Zsámboki, The
  density of planar sets avoiding unit distances. Math. Program. 207 (2024),
  303-327; arXiv:2207.14179.
- [Cr67] H. T. Croft, Incidence incidents. Eureka (1967), 22-26.
- [LaRo72] Larman, D. G. and Rogers, C. A., The realization of distances within
  sets in Euclidean space. Mathematika (1972), 1-24.
- [MRVZ23] M. Matolcsi, I. Z. Ruzsa, D. Varga, and P. Zsámboki, The fractional
  chromatic number of the plane is at least $4$. arXiv:2311.10069 (2023).

**Formalization.** The
[[problems/discrete_geometry/E1070/claims/2026_06_26_ducz_varga|claim page]]
links two public Lean developments. Neither has been built or audited
here. The formal-conjectures catalog had no statement file for this
problem on 7 October 2026.

## Current assessment

- **The quarter question.** Joining every pair of points at distance
  one makes $f(n)$ the least independence number of an $n$-vertex
  planar unit-distance graph. Dúcz and Varga added two points to the
  configuration of [MRVZ23]. Their
  [[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|Lemma 1]]
  gives $g=\chi_{gf}(G_{29})>4.0007$. The 29 points themselves admit
  an independent set of size 15. The key step in
  [[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/theorem_1|Theorem 1]]
  is to combine isometric copies into a finite graph of independence
  ratio arbitrarily close to $1/g$.
- **All large orders.** Fix such a graph of order $M$ and ratio
  $r<1/4$. For $n=jM+b$, $0\le b<M$, use $j$ copies far apart and
  $b$ isolated points. Then $f(n)\le rn+(1-r)b$, which is less than
  $n/4$ for all sufficiently large $n$. Taking the limsup for each
  fixed graph before varying it gives
  $\limsup_{n\to\infty} f(n)/n\le1/g<10000/40007$.
- **Known results.** erdosproblems.com records the bounds. Since the
  independence number times the chromatic number is at least the number of
  vertices, $f(n)\ge n/\chi$ with $\chi$ the chromatic number of the plane
  ([[problems/discrete_geometry/E0508/_index|Problem 508]]). The Moser spindle
  gives $f(n)\le(\frac27+o(1))n$ by taking separated copies.
  Larman and Rogers [LaRo72] observed
  $f(n)\ge m_1n$, where $m_1$ is the supremum of upper densities of measurable
  planar sets with no two points at distance one, and Croft's construction
  [Cr67] gives $m_1\ge0.22936$; Ambrus, Csiszárik, Matolcsi, Varga and
  Zsámboki [ACMVZ23] proved $m_1\le0.247$, so this route cannot reach $n/4$.
  Matolcsi, Ruzsa, Varga and Zsámboki [MRVZ23] proved $f(n)\le(\frac14+o(1))n$
  ([[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/theorem_2|Theorem
  2]]) and conjectured that $m_1$ equals Croft's bound and that the finitary
  independence ratio of the plane is $\frac14$ with every finite planar
  unit-distance graph of fractional chromatic number below $4$
  ([[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/conjecture_1|Conjecture
  1]]). The bound of Dúcz and Varga rules out the conjectured
  independence ratio of $1/4$. The variant with no two points at
  distance less than one is
  [[problems/extremal_graph_theory/E1066/_index|Problem 1066]].

## Route analysis

The
[[research/geometric_configuration_interfaces/unit_distance_independence|finite
independence ratios and their extensions]] account records the following scope.
The cited extension theorems imply inf_G alpha(G)/|G|=1/sup_G chi_gf(G) for
finite planar unit-distance graphs.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/ambrus_2023_density_planar_sets_avoiding_unit_distances/_index|ambrus_2023_density_planar_sets_avoiding_unit_distances]]
- [[../library/discrete_geometry/ambrus_2023_density_planar_sets_avoiding_unit_distances/conjecture_p10|ambrus_2023_density_planar_sets_avoiding_unit_distances / conjecture_p10]]
- [[../library/discrete_geometry/ambrus_2023_density_planar_sets_avoiding_unit_distances/corollary_1|ambrus_2023_density_planar_sets_avoiding_unit_distances / corollary_1]]
- [[../library/discrete_geometry/ambrus_2023_density_planar_sets_avoiding_unit_distances/corollary_2|ambrus_2023_density_planar_sets_avoiding_unit_distances / corollary_2]]
- [[../library/discrete_geometry/ambrus_2023_density_planar_sets_avoiding_unit_distances/theorem_1|ambrus_2023_density_planar_sets_avoiding_unit_distances / theorem_1]]
- [[../library/discrete_geometry/bellitto_2021_density_sets_euclidean_plane_avoiding_distance/_index|bellitto_2021_density_sets_euclidean_plane_avoiding_distance]]
- [[../library/discrete_geometry/bellitto_2021_density_sets_euclidean_plane_avoiding_distance/lemma_2|bellitto_2021_density_sets_euclidean_plane_avoiding_distance / lemma_2]]
- [[../library/discrete_geometry/bellitto_2021_density_sets_euclidean_plane_avoiding_distance/theorem_2|bellitto_2021_density_sets_euclidean_plane_avoiding_distance / theorem_2]]
- [[../library/discrete_geometry/berdysheva_2026_duality_delsarte_s_extremal_problem_locally/_index|berdysheva_2026_duality_delsarte_s_extremal_problem_locally]]
- [[../library/discrete_geometry/cohen_2024_clustering_typical_unit_distance_avoiding_sets/_index|cohen_2024_clustering_typical_unit_distance_avoiding_sets]]
- [[../library/discrete_geometry/cohen_2024_clustering_typical_unit_distance_avoiding_sets/theorem_1_3|cohen_2024_clustering_typical_unit_distance_avoiding_sets / theorem_1_3]]
- [[../library/discrete_geometry/cohen_2024_clustering_typical_unit_distance_avoiding_sets/theorem_1_4|cohen_2024_clustering_typical_unit_distance_avoiding_sets / theorem_1_4]]
- [[../library/discrete_geometry/csizmadia_1998_independence_number_minimum_distance_graphs/_index|csizmadia_1998_independence_number_minimum_distance_graphs]]
- [[../library/discrete_geometry/csizmadia_1998_independence_number_minimum_distance_graphs/theorem_p180|csizmadia_1998_independence_number_minimum_distance_graphs / theorem_p180]]
- [[../library/discrete_geometry/decorte_2020_complete_positivity_distance_avoiding_sets/_index|decorte_2020_complete_positivity_distance_avoiding_sets]]
- [[../library/discrete_geometry/decorte_2020_complete_positivity_distance_avoiding_sets/theorem_1_1|decorte_2020_complete_positivity_distance_avoiding_sets / theorem_1_1]]
- [[../library/discrete_geometry/decorte_2020_complete_positivity_distance_avoiding_sets/theorem_6_3|decorte_2020_complete_positivity_distance_avoiding_sets / theorem_6_3]]
- [[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/_index|ducz_2026_unit_distance_graph_plane_independence_ratio]]
- [[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/conjecture_1|ducz_2026_unit_distance_graph_plane_independence_ratio / conjecture_1]]
- [[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|ducz_2026_unit_distance_graph_plane_independence_ratio / lemma_1]]
- [[../library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/theorem_1|ducz_2026_unit_distance_graph_plane_independence_ratio / theorem_1]]
- [[../library/discrete_geometry/filho_2019_counterexample_conjecture_larman_rogers_sets_avoiding/_index|filho_2019_counterexample_conjecture_larman_rogers_sets_avoiding]]
- [[../library/discrete_geometry/filho_2019_counterexample_conjecture_larman_rogers_sets_avoiding/construction_p1|filho_2019_counterexample_conjecture_larman_rogers_sets_avoiding / construction_p1]]
- [[../library/discrete_geometry/hubert_2023_optimization_trigonometric_polynomials_crystallographic_symmetry_spectral/_index|hubert_2023_optimization_trigonometric_polynomials_crystallographic_symmetry_spectral]]
- [[../library/discrete_geometry/hubert_2023_optimization_trigonometric_polynomials_crystallographic_symmetry_spectral/theorem_4_2|hubert_2023_optimization_trigonometric_polynomials_crystallographic_symmetry_spectral / theorem_4_2]]
- [[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/_index|matolcsi_2025_fractional_chromatic_number_plane_is_at]]
- [[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/conjecture_1|matolcsi_2025_fractional_chromatic_number_plane_is_at / conjecture_1]]
- [[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/corollary_1|matolcsi_2025_fractional_chromatic_number_plane_is_at / corollary_1]]
- [[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/theorem_1|matolcsi_2025_fractional_chromatic_number_plane_is_at / theorem_1]]
- [[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/theorem_2|matolcsi_2025_fractional_chromatic_number_plane_is_at / theorem_2]]
- [[../library/discrete_geometry/matolcsi_2025_fractional_chromatic_number_plane_is_at/theorem_3|matolcsi_2025_fractional_chromatic_number_plane_is_at / theorem_3]]
- [[../library/discrete_geometry/ruhland_2025_no_new_lower_bound_density_planar/_index|ruhland_2025_no_new_lower_bound_density_planar]]
- [[../library/discrete_geometry/ruhland_2025_no_new_lower_bound_density_planar/correction_p1|ruhland_2025_no_new_lower_bound_density_planar / correction_p1]]
- [[../library/discrete_geometry/ruhland_2025_no_new_lower_bound_density_planar/definition_1|ruhland_2025_no_new_lower_bound_density_planar / definition_1]]
- [[../library/discrete_geometry/ruhland_2025_no_new_lower_bound_density_planar/equation_4_5|ruhland_2025_no_new_lower_bound_density_planar / equation_4_5]]
- [[../library/discrete_geometry/swanepoel_2002_independence_numbers_planar_contact_graphs/_index|swanepoel_2002_independence_numbers_planar_contact_graphs]]
- [[../library/discrete_geometry/swanepoel_2002_independence_numbers_planar_contact_graphs/theorem_1|swanepoel_2002_independence_numbers_planar_contact_graphs / theorem_1]]
- [[../library/discrete_geometry/tolmachev_2025_lower_bounds_density_planar_periodic_sets/_index|tolmachev_2025_lower_bounds_density_planar_periodic_sets]]
- [[../library/discrete_geometry/tolmachev_2025_lower_bounds_density_planar_periodic_sets/lemma_3|tolmachev_2025_lower_bounds_density_planar_periodic_sets / lemma_3]]
- [[../library/discrete_geometry/tolmachev_2025_lower_bounds_density_planar_periodic_sets/theorem_1|tolmachev_2025_lower_bounds_density_planar_periodic_sets / theorem_1]]
- [[../library/discrete_geometry/vallentin_2025_conic_optimization_extremal_geometry/_index|vallentin_2025_conic_optimization_extremal_geometry]]

<!-- END problem library links -->
