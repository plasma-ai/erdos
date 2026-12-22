---
name: problems/distance_problems/E0212
title: Problem 212
desc: |
  No dense subset of the Euclidean plane has all pairwise distances
  rational.
tags:
- Geometry
- Distances
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:30:34Z
---

# Problem 212

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0212/claims/_index|claims/]]: The 7 claim pages of Problem 212, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there a dense subset of $\mathbb{R}^2$ such that all pairwise
distances are rational?

**Status.** No.
[[problems/distance_problems/E0212/claims/2026_12_13_guillabert|Max Guillabert's Lean formalization]]
rules out a dense set with all pairwise distances rational. It adapts
Pasten's argument using OpenAI's joint radical bound and Belyi polynomial
theorem. Peilin Liu and Aryan Desai claim the stronger conclusion that
every planar rational-distance set is nowhere dense.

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
[[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212|Guillabert's theorem]]
proves its negation with the plane modeled by $\mathbb C$.
[[problems/distance_problems/E0212/claims/2026_12_13_an|An Xiru]]
claims a Lean proof of the same statement.
[[problems/distance_problems/E0212/claims/2026_12_16_alpoge_claude_sutherland|Andrew V. Sutherland]]
claims the Alpöge–Anonymous–Claude bound below implies the negation of
the equivalent Wikipedia Erdős–Ulam statement in Formal Conjectures.

## Current assessment

The set $\{(q,0):q\in\mathbb Q\}$ is infinite and has rational
distances, but its closure is only the horizontal axis.
Guillabert's argument uses density in the whole plane. After a similarity
moves two points of a hypothetical dense set to $0$ and $1$, its points
lie in one quadratic field and the pairs $(z,\bar z)$ are Zariski dense.
The squared distances to five fixed points give a height bound outside
a proper algebraic subset. Northcott's theorem leaves only finitely many
pairs outside that subset, contradicting Zariski density.

The theorem rules out density without classifying infinite examples.
A bound for [[problems/distance_problems/E0213/_index|Problem 213]]
would also exclude density by the argument below.

## Known Results

[[problems/distance_problems/E0212/claims/2014_12_20_tao|Tao]] and
[[problems/distance_problems/E0212/claims/2014_12_31_shaffaf|Shaffaf]]
give conditional negative answers under Bombieri–Lang for surfaces.

[[problems/distance_problems/E0212/claims/2026_12_12_liu|Liu]]
claims nowhere density for distances in any finitely generated real
field. His six-point construction uses OpenAI's strong Bombieri–Lang
result. An's formalization follows Liu's six-point argument.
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
