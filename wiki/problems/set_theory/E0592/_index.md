---
name: problems/set_theory/E0592
title: Problem 592
desc: |
  Asks which countable ordinals $\beta$ make every red-blue coloring of the
  pairs from $\omega^\beta$ give a red complete subgraph of order type
  $\omega^\beta$ or a blue triangle.
tags:
- Set theory
- Ramsey theory
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 592

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0592/claims/_index|claims/]]: The 6 claim pages of Problem 592, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Determine which countable ordinals $\beta$ have the property
that, if $\alpha=\omega^{^\beta}$, then in any red/blue colouring of the edges
of $K_\alpha$ there is either a red $K_\alpha$ or a blue $K_3$.

**Formulation.** The erdosproblems.com statement, reproduced above, prints the
exponent of $\alpha$ as `\omega^{^\beta}`, a typo: the erdosproblems.com
commentary reads the question with $\alpha=\omega^\beta$ (Specker's yes at
$\beta=2$ and no at $3\le\beta<\omega$, Chang's yes at $\beta=\omega$, Galvin
and Larson's reduction to $\beta=\omega^\gamma$ for $\beta\ge3$, and
Schipperus's results by the number of indecomposable summands of $\gamma$), and
the [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/96119ca3cc8c0955d9ad81e313e973162909a86e/FormalConjectures/ErdosProblems/592.lean)
asks for the countable $\beta$ with $\omega^\beta\to(\omega^\beta,3)^2$. The
standing judges the Statement above in that reading, with $\alpha=\omega^\beta$.
The papers in the References below write the question as
$\omega^{\omega^\beta}\to(\omega^{\omega^\beta},3)^2$ (Chang with $\alpha$ for
$\beta$), so their $\beta$ is the problem's $\gamma$: Chang's theorem, the case
$\beta=1$ of the papers, is the problem's case $\beta=\omega$, and Schipperus's
positive cases, one or two indecomposable summands, are the problem's
$\beta=\omega^\gamma$ with such a $\gamma$. The reference entries keep the
papers' notation and say so; the Current assessment uses the problem's $\gamma$.

**Status.** Claimed. Two drafts give the same classification, including
the case of three indecomposable summands left by Schipperus. Bloom's
catalog labeled the problem OPEN.

**Source.** [erdosproblems.com/592](https://www.erdosproblems.com/592), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #592,
https://www.erdosproblems.com/592.

**References.**

- [Ch72] Chang, C. C., A partition theorem for the complete graph on
  $\omega\sp{\omega }$. J. Combinatorial Theory Ser. A 12 (1972), 396--452;
  doi:10.1016/0097-3165(72)90105-7 (received 24 February 1970; the running
  head prints volume 12). This problem's question in the form
  "$\omega^{\omega^\alpha}\to(\omega^{\omega^\alpha},3)^2$ if
  $\alpha<\omega_1$?", posed as one of two representative unknown problems,
  p. 397; the Theorem $\omega^\omega\to(\omega^\omega,3)^2$, the case
  $\alpha=1$ in the paper's notation $\omega^{\omega^\alpha}$ (the problem's
  case $\beta=\omega$), p. 396; footnote 1 with Milner's
  $\omega^\omega\to(\omega^\omega,m)^2$, $m<\omega$, reported by letter,
  p. 397; all cited at statement depth. Library home:
  [[../library/set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/_index|chang_1972_partition_theorem_complete_graph_omega_omega]]
  and its
  [[../library/set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/problems_p397|problems_p397]]
  and
  [[../library/set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/theorem_p396|theorem_p396]]
  pages.
- [GaLa74] Galvin, Fred and Larson, Jean, Pinning countable ordinals. Fund.
  Math. 82 (1974/75), 357-361.
- [Sc10] Schipperus, Rene, Countable partition ordinals. Ann. Pure Appl.
  Logic 161 (2010), 1195--1215, doi:10.1016/j.apal.2009.12.007 (received 9
  May 2007, accepted 26 December 2009, available online 13 May 2010, per
  p. 1195). The question in the paper's form, p. 1196 ("for which countable
  $\beta$ does $\omega^{\omega^\beta}\to(\omega^{\omega^\beta},3)^2$?",
  after the Galvin--Larson reduction [GaLa74] to $\omega^2$ and the ordinals
  $\omega^{\omega^\beta}$; the paper's $\beta$ is the problem's $\gamma$,
  with $\alpha=\omega^{\omega^\gamma}$); Theorem 28, p. 1212, yes for the
  paper's $\beta$ the sum of one or two indecomposable ordinals; Theorem 29,
  p. 1213 (Theorems 31--33, pp. 1214--1215),
  $\not\to(\omega^{\omega^\beta},6)^2$ for two indecomposables,
  $\not\to(\omega^{\omega^\beta},4)^2$ for three and
  $\not\to(\omega^{\omega^\beta},3)^2$ for four or more, which leaves the
  3-relation for the sum of three indecomposables undecided; all cited at
  statement depth. Library home:
  [[../library/set_theory/schipperus_2010_countable_partition_ordinals/_index|schipperus_2010_countable_partition_ordinals]]
  and its
  [[../library/set_theory/schipperus_2010_countable_partition_ordinals/theorem_28|theorem_28]]
  and
  [[../library/set_theory/schipperus_2010_countable_partition_ordinals/theorem_29|theorem_29]]
  pages.
- [Sp57] Specker, Ernst, Teilmengen von Mengen mit Relationen. Comment. Math.
  Helv. (1957), 302-314.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/592.lean).
The
[[problems/set_theory/E0592/claims/2026_12_15_sanchez_foschiatti|Sanchez Foschiatti]]
and [[problems/set_theory/E0592/claims/2026_12_16_gil_canete|Gil Cañete]]
postings both include Lean statements with an explicit answer.

## Current assessment

The cases $\beta=0,1$ follow immediately and by infinite Ramsey theory,
respectively. [[problems/set_theory/E0592/claims/1956_12_01_specker|Specker]]
proved the relation at $\beta=2$ and refuted it at every larger finite
exponent. [[problems/set_theory/E0592/claims/1972_05_01_chang|Chang]] proved
it at $\beta=\omega$.
[[problems/set_theory/E0592/claims/1975_01_01_galvin_larson|Galvin and Larson]]
excluded every decomposable $\beta\ge3$. For $\beta=\omega^\gamma$,
[[problems/set_theory/E0592/claims/2010_05_13_schipperus|Schipperus]] proved
the relation for one or two indecomposable summands in $\gamma$ and
refuted it for four or more.

For exactly three summands, both December drafts claim that the relation
holds if and only if every term of the expanded Cantor normal form of
$\gamma$ is $1$ or an epsilon number, an ordinal $e$ with $\omega^e=e$.
For example, the answer would be yes at $\gamma=3$ and no at
$\gamma=\omega+2$. Both arguments coordinate three plays in the positive
cases and use interlacing patterns to construct negative colorings.

The sources checked on 2026-12-20 include the drafts, Lean statements,
Left to Solve and Erdős Problem a Day. The last reports kernel replays
for both proofs. Neither proof was built or independently reviewed here.

## Known Results

The
[[../library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1|first draft]]
uses a bound of 15 on the cost of a coordination. The
[[../library/set_theory/gil_canete_2026_classification_countable_partition_ordinals/theorem_1|second draft]]
uses a word lemma with a bound of 35 pieces. The earlier
[Lean file by jgabel27](https://github.com/jgabel27/lefttosolve-proofs/blob/043de09e40f3bb831ed6a832c11d2ba6c9f82094/proofs/Erdos592.erdos_592.lean)
states an equivalence with an inductively defined spectrum in
`OProfile.classification`. It gives no evaluation of that spectrum for
the three-term cases.

[[research/erdos_1171/connections|The Problem 1171 connections page]] and the
[[research/leads/four_clique_versus_triangle_colors/_index|four-clique lead]]
hold author-recorded research relating this problem to finite-color relations
and to Komjáth's question whether $\alpha\not\to(\beta,4)^2$ and
$\alpha\to(\beta,3,3,3)^2$ can hold together; it is not a claim.

At the first three-term exponent $\gamma=3$, the author-recorded
[[research/erdos_592/height_three_attack|height-three attack]] builds
the three compatible games that the positive route needs, for strategies
that read numerical history, whenever every output is outside or the
first tree's top split falls at its first or last pair of selected
leaves. The
[[research/erdos_592/successor_builder_theorem|coherent finite-height source argument]]
supplies the dichotomy, finite-cover refinement and normalized Builder
implication at author standing. Together these reduce the positive
answer at $\gamma=3$ to the
remaining *middle* strategies, which these notes do not handle. The
reduction is not a resolution, and it does not reach the other sums of
three indecomposable ordinals; the
[[research/leads/three_summand_partition/_index|three-summand lead]]
records the route. Under a reading of the negative patterns' cell
levels by selection shapes, a triangle-free pattern coloring would have
to be of the same middle kind, and Theorem 32's pattern has an explicit
triangle
([[research/erdos_592/pattern_level_obstruction|pattern-level page]]).
[[theory/ramsey_theory/L67_containment_pattern_levels/_index|L67]] rules
out a different reading, by containment, which admits every finite
clique on unrestricted trees but makes the pattern impossible on good
pairs. A fixed-prefix embedding also shows that disjoint-leaf pattern
colorings on the unrestricted tree space always have a full-type
color-0 subset: a negative construction needs a separated host and
unavoidability in every full-type subset of that host. None of this
refutes the published negative relation or settles the three-summand case.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/_index|chang_1972_partition_theorem_complete_graph_omega_omega]]
- [[../library/set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/problems_p397|chang_1972_partition_theorem_complete_graph_omega_omega / problems_p397]]
- [[../library/set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/theorem_p396|chang_1972_partition_theorem_complete_graph_omega_omega / theorem_p396]]
- [[../library/set_theory/darby_1999_negative_partition_relations_ordinals/_index|darby_1999_negative_partition_relations_ordinals]]
- [[../library/set_theory/darby_1999_negative_partition_relations_ordinals/definitions|darby_1999_negative_partition_relations_ordinals / definitions]]
- [[../library/set_theory/darby_1999_negative_partition_relations_ordinals/theorem_6_1|darby_1999_negative_partition_relations_ordinals / theorem_6_1]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/_index|erdos_1974_unsolved_solved_problems_set_theory]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/question_p270|erdos_1974_unsolved_solved_problems_set_theory / question_p270]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/theorem_p270_chang|erdos_1974_unsolved_solved_problems_set_theory / theorem_p270_chang]]
- [[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/_index|erdos_1987_problems_finite_infinite_graphs]]
- [[../library/set_theory/erdos_1987_problems_finite_infinite_graphs/problem_1|erdos_1987_problems_finite_infinite_graphs / problem_1]]
- [[../library/set_theory/galvin_nd_pinning_countable_ordinals/_index|galvin_nd_pinning_countable_ordinals]]
- [[../library/set_theory/gil_canete_2026_classification_countable_partition_ordinals/_index|gil_canete_2026_classification_countable_partition_ordinals]]
- [[../library/set_theory/gil_canete_2026_classification_countable_partition_ordinals/theorem_1|gil_canete_2026_classification_countable_partition_ordinals / theorem_1]]
- [[../library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/_index|sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles]]
- [[../library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1|sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles / theorem_1_1]]
- [[../library/set_theory/schipperus_2010_countable_partition_ordinals/_index|schipperus_2010_countable_partition_ordinals]]
- [[../library/set_theory/schipperus_2010_countable_partition_ordinals/theorem_28|schipperus_2010_countable_partition_ordinals / theorem_28]]
- [[../library/set_theory/schipperus_2010_countable_partition_ordinals/theorem_29|schipperus_2010_countable_partition_ordinals / theorem_29]]

<!-- END problem library links -->
