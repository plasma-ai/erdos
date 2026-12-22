---
name: problems/distance_problems/E0213
title: Problem 213
desc: |
  Peilin Liu proves a uniform bound on the size of planar sets with
  integral pairwise distances, no three points on a line and no four
  on a circle. The bound holds for rational distances as well.
tags:
- Geometry
- Distances
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:53:37Z
---

# Problem 213

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0213/claims/_index|claims/]]: The 6 claim pages of Problem 213, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $n\geq 4$. Are there $n$ points in $\mathbb{R}^2$, no three
on a line and no four on a circle, such that all pairwise distances are
integers?

**Formulation.** The statement fixes $n\ge4$ and asks for $n$ points. The page
reads it as asking whether such a set exists for every $n\ge4$, the reading of
Erdős's 1983 lecture (Math. Chronicle 12 (1983), 35–54, p. 43, carded as
[[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/_index|erdos_1983_combinatorial_problems_geometry]]),
which asks for $n$ points in general position and records that the case $n=5$
was settled and the general case, even $n=6$, was open, and the reading of the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/213.lean),
which quantifies over all $n\ge4$. Under this reading a construction answers
single instances yes, and a uniform bound on the size of such sets would
answer no. The property passes to subsets: a subset of a set with no three
points on a line, no four on a circle and all distances integers keeps all
three properties, so a construction for $n$ points answers every smaller
$n\ge4$ as well.

**Status.** No.
[[problems/distance_problems/E0213/claims/2026_12_12_liu|Peilin Liu]]
proves that $n$ is bounded even when the distances are allowed to be
rational. The proof gives no numerical bound. Kreisel and Kurz's
heptagon gives examples for $4\le n\le7$. The case $n=8$ remains open.

**Source.** [erdosproblems.com/213](https://www.erdosproblems.com/213), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #213,
https://www.erdosproblems.com/213.

**References.**

- [ABT20] Ascher, K. and Braune, L. and Turchet, A., The Erdős-Ulam problem,
  Lang's conjecture, and uniformity. arXiv:1901.02616 (2020).
- [AnEr45] Anning, Norman H. and Erdős, Paul, Integral distances. Bull. Amer.
  Math. Soc. (1945), 598-600.
- [GIP24] Greenfeld, R. and Iliopoulou, M. and Peluse, S., On integer distance
  sets. arXiv:2401.10821 (2024).
- [KK08] Kreisel, Tobias and Kurz, Sascha, There are integral heptagons, no
  three points on a line, no four on a circle. Discrete Comput. Geom. 39
  (2008), 786-790.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/213.lean).
Liu proves in Lean that
[[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/eventually_impossible|all sufficiently large sizes are impossible]]
and deduces the
[[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|negative answer]]
to the universal question.

## Current assessment

Liu's
[[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|rational-distance bound]]
gives a single $N$ such that every finite set satisfying the two
incidence conditions and having rational distances has fewer than $N$
points, regardless of its diameter. Integer distances are rational.
Conversely, dilating a finite rational-distance set by a common
denominator makes every distance integral and preserves lines and
circles. Thus the two versions have the same possible sizes.

Liu identifies the plane with $\mathbb C$. Given six distinct points,
he sends the first three to $0,1,\infty$ by a Möbius transformation.
For rational distances, a height argument using OpenAI's relative
Jacobian bound gives a fixed nonzero polynomial that vanishes on
the remaining three coordinates and their conjugates. Yet every
sufficiently large set in general position contains six points whose
normalized coordinates avoid the zero set of this polynomial.

## Known Results

[[problems/distance_problems/E0213/claims/1971_01_01_harborth|Harborth]]
constructed five points and
[[problems/distance_problems/E0213/claims/2007_09_29_kreisel_kurz|Kreisel and Kurz]]
seven. Anning and Erdős [AnEr45] proved that an infinite set of points
in the plane with all distances integers lies on a line. Greenfeld,
Iliopoulou and Peluse [GIP24] proved in their
[[../library/distance_problems/greenfeld_2024_integer_distance_sets/corollary_1_3|Corollary 1.3]]
that a set with the three properties inside $[-N,N]^2$ has
$O((\log N)^{O(1)})$ points. The erdosproblems.com remarks also point
to [[problems/distance_problems/E0130/_index|Problem 130]].

[[problems/distance_problems/E0213/claims/2019_01_09_ascher_braune_turchet|Ascher, Braune and Turchet]]
proved a uniform bound assuming Lang's conjecture.
In a separate note Liu claims a
[[../library/number_theory/liu_2026_number_theory_notes/erdos_213_theorem_1|general bound in terms of square classes]]
of squared distances.
[[problems/distance_problems/E0213/claims/2026_12_13_desai|Aryan Desai]]
claims that OpenAI's strong Bombieri–Lang result supplies the Lang
hypothesis directly. Neither gives a numerical bound. In Andrew V.
Sutherland's edition, the
[[problems/distance_problems/E0213/claims/2026_12_16_alpoge_claude|Alpöge–Anonymous–Claude Lean development]]
states the explicit bound $n\le\operatorname{ack}(12,5)$ for rational
distances using Mathlib's Ackermann function.

## Route analysis

The [[research/distance_multiplicity_interfaces/integral_realizations|finite
integral blocks and infinite distance graphs]] account records the following
scope. Greenfeld-Iliopoulou-Peluse Corollary 1.3 gives n <= C(log N)^A for an
integral general-position set in [-N,N]^2.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/anning_1945_integral_distances/_index|anning_1945_integral_distances]]
- [[../library/distance_problems/anning_1945_integral_distances/theorem_p598|anning_1945_integral_distances / theorem_p598]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/_index|ascher_2019_erdos_ulam_problem_lang_s_conjecture]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/corollary_1_2|ascher_2019_erdos_ulam_problem_lang_s_conjecture / corollary_1_2]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/definition_p1|ascher_2019_erdos_ulam_problem_lang_s_conjecture / definition_p1]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/proposition_5_1|ascher_2019_erdos_ulam_problem_lang_s_conjecture / proposition_5_1]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/theorem_1_1|ascher_2019_erdos_ulam_problem_lang_s_conjecture / theorem_1_1]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/_index|desai_2026_rational_distance_sets_euclidean_space]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_2_2|desai_2026_rational_distance_sets_euclidean_space / corollary_2_2]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_8_3|desai_2026_rational_distance_sets_euclidean_space / corollary_8_3]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/theorem_2_1|desai_2026_rational_distance_sets_euclidean_space / theorem_2_1]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/_index|erdos_1983_combinatorial_problems_geometry]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/problem_p43|erdos_1983_combinatorial_problems_geometry / problem_p43]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/theorem_p42|erdos_1983_combinatorial_problems_geometry / theorem_p42]]
- [[../library/distance_problems/greenfeld_2024_integer_distance_sets/_index|greenfeld_2024_integer_distance_sets]]
- [[../library/distance_problems/greenfeld_2024_integer_distance_sets/corollary_1_3|greenfeld_2024_integer_distance_sets / corollary_1_3]]
- [[../library/distance_problems/greenfeld_2024_integer_distance_sets/theorem_1_1|greenfeld_2024_integer_distance_sets / theorem_1_1]]
- [[../library/distance_problems/kreisel_2008_there_are_integral_heptagons_no_three/_index|kreisel_2008_there_are_integral_heptagons_no_three]]
- [[../library/distance_problems/kreisel_2008_there_are_integral_heptagons_no_three/example_p3|kreisel_2008_there_are_integral_heptagons_no_three / example_p3]]
- [[../library/distance_problems/kreisel_2008_there_are_integral_heptagons_no_three/question_p4|kreisel_2008_there_are_integral_heptagons_no_three / question_p4]]
- [[../library/distance_problems/kreisel_2008_there_are_integral_heptagons_no_three/theorem_1|kreisel_2008_there_are_integral_heptagons_no_three / theorem_1]]
- [[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/_index|liu_2026_uniform_bound_planar_rational_distance_sets]]
- [[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|liu_2026_uniform_bound_planar_rational_distance_sets / erdos_213]]
- [[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/eventually_impossible|liu_2026_uniform_bound_planar_rational_distance_sets / eventually_impossible]]
- [[../library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|liu_2026_uniform_bound_planar_rational_distance_sets / rational_bound]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_213|liu_2026_number_theory_notes / erdos_213]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_213_theorem_1|liu_2026_number_theory_notes / erdos_213_theorem_1]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_213|sutherland_2026_verification_alpoge_anonymous_claude / erdos_213]]

<!-- END problem library links -->
