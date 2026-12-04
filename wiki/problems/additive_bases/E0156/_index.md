---
name: problems/additive_bases/E0156
title: Problem 156
desc: |
  Asks whether $\{1,\ldots,N\}$ contains a maximal Sidon set of size
  $O(N^{1/3})$.
tags:
- Sidon sets
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T01:53:06Z
---

# Problem 156

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0156/claims/_index|claims/]]: The 1 claim page of Problem 156, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Does there exist a maximal Sidon set $A\subset \{1,\ldots,N\}$ of
size $O(N^{1/3})$?

**Status.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
constructed, for every large $N$, a maximal Sidon set in $\{1,\ldots,N\}$ with
$O(N^{1/3})$ elements, and proved it in Lean. Their
[[problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer|claim page]]
records how the proof was checked.

**Source.** [erdosproblems.com/156](https://www.erdosproblems.com/156), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #156,
https://www.erdosproblems.com/156.

**References.**

- [ESS94] Erdős, P. and Sárközy, A. and Sós, T., On Sum Sets of Sidon Sets, I.
  Journal of Number Theory (1994), 329-347.
- [Ru98b] Ruzsa, Imre Z., A small maximal Sidon set. Ramanujan J. (1998), 55-58.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/156.lean).

## Current assessment

Every maximal Sidon set $A\subseteq\{1,\ldots,N\}$ has at least
$(N/3)^{1/3}$ elements, since maximality forces
$\{1,\ldots,N\}\subseteq A\cup(A+A-A)\cup\frac12(A+A)$; the question asks
whether this order is attained. Ruzsa [Ru98b] constructed maximal Sidon sets of
size $O((N\log N)^{1/3})$.

Howe, Huffman, Kohlmeyer and Kruer removed the logarithm in 2026. For a prime
$p\asymp N^{1/3}$ they start from the quadratic Sidon set
$\{t+2p\langle t^2\rangle_p:0\le t<p\}$ and add anchors along a Sidon ruler,
labeled by one periodic word over a finite alphabet of translates. The labels
are chosen so that the set stays Sidon and blocks every point of
$\{1,\ldots,N\}$ outside two intervals of length $O(p^2)$ and the multiples of
$p$, so any maximal completion adds only $O(p)$ elements. The constants are not
computed. The proof is a self-contained Lean file with a manuscript,
*Small maximal integer Sidon sets by finite phase colorings*, that explains the
construction; it has not been refereed.

## Research

[[research/erdos_156/_index|Research guide for Problem 156]]
collects notes on the published sources and their arguments.

The [[research/small_maximal_sidon_attack/_index|finite-group constructions
and integer-transfer analysis]] give cubic-root-size maximal strong Sidon
sets in specified finite groups and author-recorded obstructions to certain
integer lifts. Carry-compatible completion in intervals remains missing;
these tier-0 results do not settle the stated integer problem, which the
accepted claim of Howe, Huffman, Kohlmeyer and Kruer settles by another
construction.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/bennett_bohman_2013_note_random_greedy_independent_set_algorithm/_index|bennett_bohman_2013_note_random_greedy_independent_set_algorithm]]
- [[../library/additive_bases/bennett_bohman_2013_note_random_greedy_independent_set_algorithm/lemma_5_1|bennett_bohman_2013_note_random_greedy_independent_set_algorithm / lemma_5_1]]
- [[../library/additive_bases/bennett_bohman_2013_note_random_greedy_independent_set_algorithm/theorem_1_1|bennett_bohman_2013_note_random_greedy_independent_set_algorithm / theorem_1_1]]
- [[../library/additive_bases/bennett_bohman_2013_note_random_greedy_independent_set_algorithm/theorem_1_2|bennett_bohman_2013_note_random_greedy_independent_set_algorithm / theorem_1_2]]
- [[../library/additive_bases/carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets/_index|carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets]]
- [[../library/additive_bases/carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets/corollary_3_2|carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets / corollary_3_2]]
- [[../library/additive_bases/carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets/corollary_5_1|carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets / corollary_5_1]]
- [[../library/additive_bases/carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets/corollary_5_2|carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets / corollary_5_2]]
- [[../library/additive_bases/carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets/proposition_3_1|carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets / proposition_3_1]]
- [[../library/additive_bases/carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets/proposition_4_1|carlet_2022_apn_functions_whose_graphs_are_maximal_sidon_sets / proposition_4_1]]
- [[../library/additive_bases/csajbok_2024_complete_3_term_arithmetic_progression_free/_index|csajbok_2024_complete_3_term_arithmetic_progression_free]]
- [[../library/additive_bases/czerwinski_2023_sidon_sets_sum_free_sets_linear/_index|czerwinski_2023_sidon_sets_sum_free_sets_linear]]
- [[../library/additive_bases/erdos_1994_sum_sets_sidon_sets_i/_index|erdos_1994_sum_sets_sidon_sets_i]]
- [[../library/additive_bases/erdos_1994_sum_sets_sidon_sets_i/problem_7|erdos_1994_sum_sets_sidon_sets_i / problem_7]]
- [[../library/additive_bases/erdos_1994_sum_sets_sidon_sets_i/theorem_3|erdos_1994_sum_sets_sidon_sets_i / theorem_3]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_6_1|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / lemma_6_1]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_8_2|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / lemma_8_2]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_1_2|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / proposition_1_2]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / proposition_4_2]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / proposition_5_1]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / proposition_7_1]]
- [[../library/additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings / theorem_1_1]]
- [[../library/additive_bases/huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144/_index|huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144]]
- [[../library/additive_bases/huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144/lemma_12_1|huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144 / lemma_12_1]]
- [[../library/additive_bases/huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144/lemma_2_2|huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144 / lemma_2_2]]
- [[../library/additive_bases/huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144/proposition_3_1|huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144 / proposition_3_1]]
- [[../library/additive_bases/huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144/theorem_1_1|huber_2026_saturated_sidon_sets_consecutive_intervals_eight_mark_threshold_144 / theorem_1_1]]
- [[../library/additive_bases/nagy_2022_thin_sidon_sets_nonlinearity_vectorial_boolean/_index|nagy_2022_thin_sidon_sets_nonlinearity_vectorial_boolean]]
- [[../library/additive_bases/obryant_2004_complete_annotated_bibliography_work_related_sidon/_index|obryant_2004_complete_annotated_bibliography_work_related_sidon]]
- [[../library/additive_bases/obryant_2004_complete_annotated_bibliography_work_related_sidon/definition_1|obryant_2004_complete_annotated_bibliography_work_related_sidon / definition_1]]
- [[../library/additive_bases/obryant_2004_complete_annotated_bibliography_work_related_sidon/theorem_5|obryant_2004_complete_annotated_bibliography_work_related_sidon / theorem_5]]
- [[../library/additive_bases/redman_2021_small_maximal_sidon_set_z_2/_index|redman_2021_small_maximal_sidon_set_z_2]]
- [[../library/additive_bases/redman_2021_small_maximal_sidon_set_z_2/theorem_2_3|redman_2021_small_maximal_sidon_set_z_2 / theorem_2_3]]
- [[../library/additive_bases/redman_2021_small_maximal_sidon_set_z_2/theorem_3_1|redman_2021_small_maximal_sidon_set_z_2 / theorem_3_1]]
- [[../library/additive_bases/ruzsa_1998_small_maximal_sidon_set/_index|ruzsa_1998_small_maximal_sidon_set]]
- [[../library/additive_bases/ruzsa_1998_small_maximal_sidon_set/lemma_p56|ruzsa_1998_small_maximal_sidon_set / lemma_p56]]
- [[../library/additive_bases/ruzsa_1998_small_maximal_sidon_set/theorem_p55|ruzsa_1998_small_maximal_sidon_set / theorem_p55]]
- [[../library/additive_bases/sarkozy_1997_additive_representation_functions/_index|sarkozy_1997_additive_representation_functions]]
- [[../library/additive_bases/sarkozy_1997_additive_representation_functions/problem_5_3|sarkozy_1997_additive_representation_functions / problem_5_3]]
- [[../library/additive_bases/silva_2005_maximal_sidon_sets_matroids/_index|silva_2005_maximal_sidon_sets_matroids]]
- [[../library/additive_bases/silva_2005_maximal_sidon_sets_matroids/theorem_3|silva_2005_maximal_sidon_sets_matroids / theorem_3]]
- [[../library/additive_bases/silva_2005_maximal_sidon_sets_matroids/theorem_4|silva_2005_maximal_sidon_sets_matroids / theorem_4]]
- [[../library/additive_bases/singer_1938_theorem_finite_projective_geometry_some_applications_number_theory/_index|singer_1938_theorem_finite_projective_geometry_some_applications_number_theory]]
- [[../library/additive_bases/singer_1938_theorem_finite_projective_geometry_some_applications_number_theory/theorem_p380|singer_1938_theorem_finite_projective_geometry_some_applications_number_theory / theorem_p380]]
- [[../library/additive_bases/thornburgh_2024_uniform_exclude_distributions_sidon_sets/_index|thornburgh_2024_uniform_exclude_distributions_sidon_sets]]
- [[../library/additive_bases/thornburgh_2024_uniform_exclude_distributions_sidon_sets/theorem_1_4|thornburgh_2024_uniform_exclude_distributions_sidon_sets / theorem_1_4]]
- [[../library/additive_bases/thornburgh_2024_uniform_exclude_distributions_sidon_sets/theorem_1_5|thornburgh_2024_uniform_exclude_distributions_sidon_sets / theorem_1_5]]
- [[../library/additive_bases/thornburgh_2024_uniform_exclude_distributions_sidon_sets/theorem_1_6|thornburgh_2024_uniform_exclude_distributions_sidon_sets / theorem_1_6]]

<!-- END problem library links -->
