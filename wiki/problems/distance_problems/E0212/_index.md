---
name: problems/distance_problems/E0212
title: Problem 212
desc: |
  Asks whether the plane contains a dense set of points all of whose pairwise
  distances are rational.
tags:
- Geometry
- Distances
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:40:53Z
---

# Problem 212

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0212/claims/_index|claims/]]: The 7 claim pages of Problem 212, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there a dense subset of $\mathbb{R}^2$ such that all pairwise
distances are rational?

**Status.** Peilin Liu and Aryan Desai claim that every planar
rational-distance set is nowhere dense. Max Guillabert and An Xiru
claim Lean proofs of the negative answer. Andrew V. Sutherland claims
it follows from a bound in the Alpöge–Anonymous–Claude Lean development.
These results rely on unrefereed work in arithmetic geometry.

**Source.** [erdosproblems.com/212](https://www.erdosproblems.com/212), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #212,
https://www.erdosproblems.com/212.

**References.**

- [ABT20] Ascher, K. and Braune, L. and Turchet, A., The Erdős-Ulam problem,
  Lang's conjecture, and uniformity. arXiv:1901.02616 (2020).
- [Er87b] Erdős, P., Some combinatorial and metric problems in geometry.
  Intuitive geometry (Siófok, 1985) (1987), 167-177.
- [SdZ10] Solymosi, Jozsef and de Zeeuw, Frank, On a question of Erdős and Ulam.
  Discrete Comput. Geom. 43 (2010), 393-401.
- [Sh18] Shaffaf, Jafar, A solution of the Erdős-Ulam problem on rational
  distance sets assuming the Bombieri-Lang conjecture. Discrete Comput. Geom. 60
  (2018), 283-293.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/212.lean).
[[problems/distance_problems/E0212/claims/2026_12_13_guillabert|Guillabert]]
and [[problems/distance_problems/E0212/claims/2026_12_13_an|An]]
state its negation in Lean with the plane modeled by $\mathbb C$.
[[problems/distance_problems/E0212/claims/2026_12_16_alpoge_claude_sutherland|Sutherland]]
uses the equivalent Wikipedia Erdős–Ulam statement in Formal Conjectures.

## Current assessment

The main distinction is between an infinite rational-distance set and
a dense one. A line contains infinite examples. The December 2026
arguments would force every infinite example onto a line or circle up
to finitely many points, or rule out density directly. A bound for
[[problems/distance_problems/E0213/_index|Problem 213]] would also
exclude density by the argument below.

The 20 December 2026 search covered the cited notes, preprints, Lean
sources, Palomar and the erdosproblems.ai discussion. The reading
covered statements and selected proof steps. No new proof was verified
or replayed here.

## Known Results

[[problems/distance_problems/E0212/claims/2014_12_20_tao|Tao]] and
[[problems/distance_problems/E0212/claims/2014_12_31_shaffaf|Shaffaf]]
give conditional negative answers under Bombieri–Lang for surfaces.

[[problems/distance_problems/E0212/claims/2026_12_12_liu|Liu]]
claims nowhere density for distances in any finitely generated real
field. His six-point construction uses OpenAI's strong Bombieri–Lang
result. Guillabert uses a joint radical bound from OpenAI in Pasten's
reduction. An formalizes the six-point argument.
[[problems/distance_problems/E0212/claims/2026_12_13_desai|Desai]]
claims containment in a proper algebraic hypersurface in every dimension
at least two.

For infinite planar rational-distance sets, Liu, Desai and the
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212_line_or_circle|Alpöge–Anonymous–Claude theorem]]
all state that at most four points lie off some line or at most three
lie off some circle.

## Route analysis

The [[research/distance_multiplicity_interfaces/integral_realizations|finite
integral blocks and infinite distance graphs]] account records the following
scope. A dense rational-distance set would imply E0213: choose any prescribed
finite number of points successively outside the finitely many lines and circles
determined by earlier choices, then clear the finitely many distance
denominators.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/erdos_1987_combinatorial_metric_problems_geometry/_index|erdos_1987_combinatorial_metric_problems_geometry]]
- [[../library/discrete_geometry/erdos_1987_combinatorial_metric_problems_geometry/conjecture_p172|erdos_1987_combinatorial_metric_problems_geometry / conjecture_p172]]
- [[../library/distance_problems/an_2026_lean_proof_negative_answer_erdos_212/_index|an_2026_lean_proof_negative_answer_erdos_212]]
- [[../library/distance_problems/an_2026_lean_proof_negative_answer_erdos_212/erdos_212_neg|an_2026_lean_proof_negative_answer_erdos_212 / erdos_212_neg]]
- [[../library/distance_problems/anning_1945_integral_distances/_index|anning_1945_integral_distances]]
- [[../library/distance_problems/anning_1945_integral_distances/construction_p598|anning_1945_integral_distances / construction_p598]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/_index|ascher_2019_erdos_ulam_problem_lang_s_conjecture]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/proposition_3_6|ascher_2019_erdos_ulam_problem_lang_s_conjecture / proposition_3_6]]
- [[../library/distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/proposition_5_1|ascher_2019_erdos_ulam_problem_lang_s_conjecture / proposition_5_1]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/_index|desai_2026_rational_distance_sets_euclidean_space]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_1_3|desai_2026_rational_distance_sets_euclidean_space / corollary_1_3]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_2_2|desai_2026_rational_distance_sets_euclidean_space / corollary_2_2]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/theorem_1_2|desai_2026_rational_distance_sets_euclidean_space / theorem_1_2]]
- [[../library/distance_problems/desai_2026_rational_distance_sets_euclidean_space/theorem_2_1|desai_2026_rational_distance_sets_euclidean_space / theorem_2_1]]
- [[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/_index|guillabert_2026_erdos_problem_212_no_dense_rational_distance_set]]
- [[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212|guillabert_2026_erdos_problem_212_no_dense_rational_distance_set / not_erdos_212]]
- [[../library/distance_problems/shaffaf_2018_solution_erdos_ulam_problem_rational_distance/_index|shaffaf_2018_solution_erdos_ulam_problem_rational_distance]]
- [[../library/distance_problems/shaffaf_2018_solution_erdos_ulam_problem_rational_distance/corollary_1|shaffaf_2018_solution_erdos_ulam_problem_rational_distance / corollary_1]]
- [[../library/distance_problems/shaffaf_2018_solution_erdos_ulam_problem_rational_distance/theorem_1|shaffaf_2018_solution_erdos_ulam_problem_rational_distance / theorem_1]]
- [[../library/distance_problems/shaffaf_2018_solution_erdos_ulam_problem_rational_distance/theorem_2|shaffaf_2018_solution_erdos_ulam_problem_rational_distance / theorem_2]]
- [[../library/distance_problems/solymosi_2010_question_erdos_ulam/_index|solymosi_2010_question_erdos_ulam]]
- [[../library/distance_problems/solymosi_2010_question_erdos_ulam/theorem_2_1|solymosi_2010_question_erdos_ulam / theorem_2_1]]
- [[../library/distance_problems/solymosi_2010_question_erdos_ulam/theorem_2_2|solymosi_2010_question_erdos_ulam / theorem_2_2]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_212|liu_2026_number_theory_notes / erdos_212]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212|sutherland_2026_verification_alpoge_anonymous_claude / erdos_212]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212_line_or_circle|sutherland_2026_verification_alpoge_anonymous_claude / erdos_212_line_or_circle]]

<!-- END problem library links -->
