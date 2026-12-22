---
name: problems/set_theory/E0592
title: Problem 592
desc: |
  A Lean proof classifies the countable ordinals $\beta$ for which every
  red-blue coloring of pairs from $\omega^\beta$ gives a red copy of
  order type $\omega^\beta$ or a blue triangle.
tags:
- Set theory
- Ramsey theory
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T10:47:34Z
---

# Problem 592

[[problems/set_theory/_index|..]]

[[problems/set_theory/E0592/claims/_index|claims/]]: The 6 claim pages of Problem 592, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Determine which countable ordinals $\beta$ have the property
that, if $\alpha=\omega^{^\beta}$, then in any red/blue colouring of the edges
of $K_\alpha$ there is either a red $K_\alpha$ or a blue $K_3$.

**Statement (modified).** Determine which countable ordinals $\beta$ have
the property that, if $\alpha=\omega^\beta$, then in any red/blue colouring
of the edges of $K_\alpha$ there is either a red $K_\alpha$ or a blue $K_3$.

**Notes.** The erdosproblems.com statement prints `\omega^{^\beta}`.
The modified statement corrects the exponent. The erdosproblems.com
commentary reads the question with $\alpha=\omega^\beta$ (Specker's yes at
$\beta=2$ and no at $3\le\beta<\omega$, Chang's yes at $\beta=\omega$, Galvin
and Larson's reduction to $\beta=\omega^\gamma$ for $\beta\ge3$, and
Schipperus's results by the number of indecomposable summands of $\gamma$), and
the [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/96119ca3cc8c0955d9ad81e313e973162909a86e/FormalConjectures/ErdosProblems/592.lean)
asks for the countable $\beta$ with $\omega^\beta\to(\omega^\beta,3)^2$.
The red copy must have order type $\alpha$ in the inherited order.
Cardinality alone would give a positive answer even at $\beta=3$ by
infinite Ramsey theory, contrary to Specker's negative instance.

**Formulation.** The papers below write the question as
$\omega^{\omega^\beta}\to(\omega^{\omega^\beta},3)^2$ (Chang with $\alpha$ for
$\beta$), so their $\beta$ is the problem's $\gamma$: Chang's theorem, the case
$\beta=1$ of the papers, is the problem's case $\beta=\omega$, and Schipperus's
positive cases, one or two indecomposable summands, are the problem's
$\beta=\omega^\gamma$ with such a $\gamma$. The reference entries keep the
papers' notation and say so; the Current assessment uses the problem's $\gamma$.

**Status.** The
[[problems/set_theory/E0592/claims/2026_12_15_sanchez_foschiatti|Lean proof posted by Joaquín Sanchez Foschiatti]]
gives the full classification. The answer is yes for $\beta\le2$.
For larger countable $\beta$ it is yes exactly when $\beta=\omega^\gamma$
and the expanded Cantor normal form of $\gamma$ has one or two terms,
or exactly three terms each equal to $1$ or an epsilon number.
Coefficients count as repetitions.

**Source.** [erdosproblems.com/592](https://www.erdosproblems.com/592), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #592,
https://www.erdosproblems.com/592.

**References.**

- [Ch72] Chang, C. C., A partition theorem for the complete graph on
  $\omega^\omega$. J. Combinatorial Theory Ser. A 12 (1972), 396--452;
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
The standalone Lean 4.37.0 port of the
[[../library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1|15 December classification]]
proves both directions for every countable exponent.
[[problems/set_theory/E0592/claims/2026_12_16_gil_canete|Enrique Gil Cañete]]
also posted a Lean development.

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

For exactly three summands the relation holds if and only if each
summand is $1$ or an epsilon number, an ordinal $e$ with $\omega^e=e$.
For example, $\gamma=3$ gives three units and the answer is yes.
At $\gamma=\omega+2$ the term $\omega$ fails the test and the answer
is no. The proof credited to OpenAI Codex in
[[problems/set_theory/E0592/claims/2026_12_15_sanchez_foschiatti|Sanchez Foschiatti's posting]]
coordinates three plays to obtain the positive cases. In the negative
cases interlacing patterns give a triangle-free blue graph with an edge
in every subset of the full order type.

Gil Cañete's 16 December draft states the same criterion. The independent
[[problems/set_theory/E0592/claims/evidence/verify/whole_claim/_index|review and grade]]
cover the full written proof in
[[problems/set_theory/E0592/claims/2026_12_16_gil_canete|Gil Cañete's posting]].
The positive three-term cases use a clock certificate to bound the
number of pieces in a schedule by 35. Both readers checked that
certificate. Its redistribution terms are unstated, so the calculation
cannot be repeated from an ordinary clone. The negative argument has a
separate finite check with no external data. The Lean proof of the
15 December classification does not depend on this certificate.
Gil Cañete's Lean proof has not been replayed here.

## Known Results

The
[[../library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1|15 December draft]]
uses a bound of 15 on the cost of a coordination. The
[[../library/set_theory/gil_canete_2026_classification_countable_partition_ordinals/theorem_1|16 December draft]]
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
