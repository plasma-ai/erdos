---
name: problems/discrete_geometry/E0173
title: Problem 173
desc: |
  Asks whether every two-coloring of the plane contains a monochromatic
  congruent copy of every triangle, with at most one exception.
tags:
- Geometry
- Ramsey theory
status: solved
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T05:30:05Z
---

# Problem 173

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0173/claims/_index|claims/]]: The 7 claim pages of Problem 173, one per claimant's result; the problem's standing derives from them.

***

**Statement.** In any $2$-colouring of $\mathbb{R}^2$, for all but at most one
triangle $T$, there is a monochromatic congruent copy of $T$.

**Status.** Solved: an accepted full claim settles the problem, whether or not
three distinct collinear points count as a triangle. Bloom's catalog labeled
the problem OPEN (page last edited 16 October 2025). The problem has seven
claim pages, two full and five partial; each says how its date is known, and
they are listed here in the order of those dates. The 1975 colloquium paper of
Erdős, Graham, Montgomery, Rothschild, Spencer and Straus, published in a
proceedings volume in 1975, gives several triangle families. It is on
[[problems/discrete_geometry/E0173/claims/1975_01_01_erdos_graham_montgomery_rothschild_spencer_straus|EGMRSS 1975]]
with status claimed. Shader's refereed theorem, published in May 1976, shows
that every right triangle, and every triangle of two further one-parameter
families, has a monochromatic congruent copy in every two-coloring of the
plane. It is on
[[problems/discrete_geometry/E0173/claims/1976_05_01_shader|Shader 1976]],
accepted on the refereed publication alone. Currier, Moore and Yip's refereed
theorem, first posted to arXiv on 22 February 2024, shows that three equally
spaced collinear points, and every $(\alpha,2\alpha,x\alpha)$ triangle with
$1\le x\le3$, appear monochromatically. It is on
[[problems/discrete_geometry/E0173/claims/2024_02_22_currier_moore_yip|Currier, Moore and Yip 2024]],
accepted on the refereed publication alone. Plasma AI proves, in a
formalization repository on record as public on 19 October 2026, that every
two-coloring of the plane has a monochromatic congruent copy of every
triangle, collinear triples of distinct points included, except at most one,
which is then equilateral; that claim, on
[[problems/discrete_geometry/E0173/claims/2026_10_19_plasma_ai|the Plasma AI page]],
is accepted on this corpus's rebuild, Comparator check and kernel replay of its
Lean formalization, a graded review of the formal statements and the sign-off
of Jacob Parish at Plasma AI. Its prose argument has an independent
whole-conclusion review and a separate passing grade. Till Rauch-Müller and
Arsenii Sagdeev's unrefereed preprint, submitted to arXiv on 9 November 2026,
claims that every triangle with two sides in ratio $\sqrt{7/3}$, and each of
$32$ listed triangles with vertices on the triangular lattice, has a
monochromatic congruent copy in every two-coloring of the plane, by finite
configurations on that lattice. It is on
[[problems/discrete_geometry/E0173/claims/2026_11_09_rauch_muller_sagdeev|Rauch-Müller and Sagdeev 2026]]
with status claimed. Anton Bernshteyn and Hemanshu Kaul's claim is known
from a footnote of that preprint, which dates its page to the same day: the
footnote reports their proof that every measurable two-coloring of the plane
has a monochromatic copy of each non-equilateral triangle, of which
Bernshteyn told its authors in August 2026, and their manuscript in
preparation, said to contain a proof of the conjecture; no text of the work
was found. It is on
[[problems/discrete_geometry/E0173/claims/2026_11_09_bernshteyn_kaul|Bernshteyn and Kaul 2026]],
a pending full claim, with status claimed. Henry Bass's repository
euclidean-chromatic-transfer states, in an unrefereed manuscript, that every
collinear triple with algebraic ratio and every triangle with algebraic side
ratios whose shortest side is at most $0.88465$ times its longest has a
monochromatic congruent copy in every two-coloring of the plane, in files
dated 14 and 15 October 2026 by GitHub's records; the day it became public is
not on record, and its claim page is dated 15 November 2026, the earliest day
on which a public record found shows it cited in public. It is on
[[problems/discrete_geometry/E0173/claims/2026_11_15_bass|Bass 2026]] with
status claimed.

**Source.** [erdosproblems.com/173](https://www.erdosproblems.com/173), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #173,
https://www.erdosproblems.com/173.

**References.**

- [Sh76] Shader, L., All right triangles are Ramsey in $\mathbb{E}^2$! J.
  Comb. Th. A 20 (1976), 385-389.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/173.lean)
at its commit of 2026-10-14, linked, which states the problem as `erdos_173`
for Mathlib's nondegenerate triangles, with Shader's theorem and the existence
of an exceptional equilateral triangle as solved variants, all with `sorry`
bodies. Plasma AI's Lean development
([plasma-ai/erdos-173](https://github.com/plasma-ai/erdos-173/tree/4a368a652753fab53272f7a747755876f04bc2cc))
proves the three, copying the statements verbatim apart from their attribute
lists, and two statements of its own: that every non-equilateral triangle
has a monochromatic congruent copy, and that any three distinct points that are
not the vertices of an equilateral triangle, collinear ones included, have one;
[[problems/discrete_geometry/E0173/claims/2026_10_19_plasma_ai|its claim page]]
records it. This corpus rebuilt it at that commit, checked it with Comparator
and replayed its five theorems in the kernel, as
[[../library/discrete_geometry/plasma_ai_2026_monochromatic_triangles_two_colorings_plane/evidence/verify/replay_receipt|the replay receipt]] records.

## Current assessment

**The question (erdosproblems.com formulation, page last edited 16 October
2025).** The statement above; OPEN. The commentary, in this page's words: some
colorings force one equilateral triangle to be excluded, the coloring of the
plane by alternating strips being the example, and Shader [Sh76] proved the
statement for any single right triangle. The 1975 colloquium paper of Erdős,
Graham, Montgomery, Rothschild, Spencer and Straus poses the question as its
Conjecture 3, that every non-equilateral triangle has a monochromatic congruent
copy in every two-coloring of the plane, and shows by its Theorem 1 that a
coloring misses a triangle with sides $a$, $b$, $c$ exactly when it misses the
equilateral triangles of all three side lengths; so the question is whether a
two-coloring of the plane can miss equilateral triangles of two different sides.
The discussion on erdosproblems.com held one comment (15 February 2026) citing
that paper, Graham's 2017 survey of Euclidean Ramsey theory, Currier, Moore and
Yip's 2024 paper and the 2025 computational paper of Mundinger and coauthors,
and the proof-claim tab was empty on 6 October 2026.

**Settled triangles.** The five partial claim pages named under Status record
the triangles for which the question is decided: Shader's right triangles, the
triangles with sides $a$, $b$, $\sqrt{b^2+2a^2}$, $2b>a$, and the triangles with
sides $a$, $b$, $\sqrt{4b^2-a^2}$, $\sqrt{3/2}\,b<a<\sqrt{5/2}\,b$ (refereed,
accepted); the families of the 1975 paper (triangles with a side ratio
$2\sin(\theta/2)$ for $\theta$ equal to $30$, $72$, $90$ or $120$ degrees,
triangles with an angle of $30$ or $150$ degrees, the degenerate triples
$(a,2a,3a)$ and right triangles with $b^2/a^2$ rational; a proceedings volume,
claimed); the degenerate triangle $\ell_3$ of three equally spaced collinear
points with the $(\alpha,2\alpha,x\alpha)$ triangles, $1\le x\le3$, of Currier,
Moore and Yip (refereed, accepted); the triangles with two sides in ratio
$\sqrt{7/3}$ and $32$ listed triangles with vertices on the triangular
lattice, of Rauch-Müller and Sagdeev's preprint (unrefereed, claimed); and the
collinear triples $\{0,a,a+b\}$ with $a/b$ algebraic and the triangles with
algebraic side ratios whose shortest side is at most $0.88465$ times the
longest, of Bass's manuscript (unrefereed, claimed). Each decides that the
triangles it names are not the exceptional triangle of any coloring; none
decides by itself whether one coloring can miss two triangles outside the
families named. The 1975 paper prints the angle $72$ degrees in its list,
but $36$ is meant, as Rauch-Müller and Sagdeev's preprint also says: the
isosceles triangle with angles of $36$, $72$ and $72$ degrees is the case
$\alpha=36^\circ$ of family (v) of the paper's Theorem 9, on which its
Corollary 10 and the list rest, while the isosceles triangle with vertical
angle $72$ degrees lies in none of that theorem's families.

**Results without a claim page.** Jelínek, Kynčl, Stolař and Valla,
Combinatorica 29 (2009), 699--718, prove the statement under restricted
colorings. For partitions of the plane into a closed and an open set they
prove it for every triangle
([[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/theorem_2_1|Theorem 2.1]]).
For polygonal colorings, whose avoiding colorings they classify as the
zebra-like ones, they prove it for every non-equilateral triangle, with
equilateral triangles of at most one side missed
([[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/theorem_3_20|Theorem 3.20]]).
Those results restrict the colorings, so they decide no triangle for all
two-colorings and settle no instance of the question; they rule out the natural
candidate counterexamples. Shkredov's 2015 preprint gives, for measurable
two-colorings only, Bessel-function criteria under which a triangle or a
collinear triple has a monochromatic copy
([[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/theorem_1|Theorem 1]]);
it too restricts the colorings and settles no instance of the question.
Alper Ferudun's Zenodo deposit
[doi:10.5281/zenodo.23426780](https://doi.org/10.5281/zenodo.23426780),
whose record Zenodo created at 22:13 UTC on 16 October 2026 and whose
publication date, entered by the depositor, is 17 October 2026, states,
unrefereed and AI-assisted as its description says, that a measurable
coloring by parallel layers, $\chi(x,y)=f(y)$, essentially avoids at most one
equilateral side length, so that every non-equilateral three-point
configuration, collinear ones included, occurs monochromatically in such a
coloring and in any coloring that agrees with one off a null set; it says
that it does not settle the conjecture for arbitrary two-colorings. It too
restricts the colorings and settles no instance of the question, and nothing
of it was checked here.
Frankl and Rödl's 1986 theorem that all triangles are Ramsey concerns high
dimensions and every number of colors and settles no instance of the
two-dimensional two-color question. The 1975 paper's Theorem 28
shows that the least planar witness set for the triangle $(1,1,x)$ grows without
bound as $x\to1$, a limit on finite methods rather than a result on the
question. Graham's survey and the computational search of Mundinger and
coauthors (2025) prove no new triangle Ramsey. The library cards linked below
record the remaining sources.

**Remaining gaps.** None for the Statement, whether or not three distinct
collinear points count as a triangle: by the accepted Plasma AI claim, no
two-coloring of the plane misses equilateral triangles of two different sides,
and every three distinct points that are not the vertices of an equilateral
triangle, collinear ones included, have a monochromatic congruent copy, so
every two-coloring misses at most one triangle. Proof
coverage of the five external partial claims is at statement level: no proof
of those claim pages' theorems is checked by this corpus, and of the pending
full claim of Bernshteyn and Kaul no text was found. The stronger form in
which one color class contains every triangle with at most one equilateral
exception is not addressed.

## Route analysis

The [[research/geometric_configuration_interfaces/colorings|finite geometric
colorings and nonuniform witness sizes]] account records the following scope.
The author-recorded L32 shows that non-two-colorable finite witnesses using
equilateral side lengths $1,x$ cannot have bounded size as $x$ tends to $1$.
Fixed-pair compactness does not give a uniform finite search.

The [[research/leads/equilateral_two_scale/_index|two-scale equilateral
lead]] records a full proof by Plasma AI at tier 1: its
[[research/leads/equilateral_two_scale/evidence/verify/whole_conclusion/_index|whole-conclusion record]]
holds an independent review and a separate passing grade, examined on
2026-10-17 UTC. Its measurable part excludes simultaneous weak
avoidance of equilateral sides $1,x$ for every $x\ne1$: a Bessel bound
treats separated scales and the
[[research/leads/equilateral_two_scale/circle_exclusion|circle argument]]
treats the remaining window. An unpublished proof of the statement this
gives for measurable colorings, and of the conjecture, is reported
([[problems/discrete_geometry/E0173/claims/2026_11_09_bernshteyn_kaul|Bernshteyn and Kaul's claim page]]).
The
[[research/leads/equilateral_two_scale/unit_templates|function-field
finite-cover argument]] supplies a unit-vector template for the algebraic
closure of $\mathbb Q(x)$. The
[[research/leads/equilateral_two_scale/rigidity_extension|rigidity extension]]
uses it to replace the number-field step in the OpenAI plane-coloring
manuscript and records the hypotheses of the retained source lemmas.
Binary transfer then gives the same exclusion for arbitrary colorings, and
the finite triangle-forcing configuration gives every non-equilateral
triangle. The argument asserts the whole target, including collinear
triples of distinct points, and the review and grade examined that exact
formulation. It is the accepted
[[problems/discrete_geometry/E0173/claims/2026_10_19_plasma_ai|full claim by Plasma AI]],
whose Lean formalization, external to this repository's Lean closure, is
digested on
[[../library/discrete_geometry/plasma_ai_2026_monochromatic_triangles_two_colorings_plane/_index|its source card]].
No native claim card states the result. Henry Bass's manuscript, in files
of 14 October 2026, carries two-color, three-point constraints from a
coloring to its averaged law, with a proof, in its Theorem 2.1, and states
the binary transfer for triangles with algebraic side ratios as a theorem of
equivalence with measurable colorings whose proof is headed "Sketch"
([[problems/discrete_geometry/E0173/claims/2026_11_15_bass|his claim page]]).

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|erdos_1979_old_new_problems_results_combinatorial_number]]
- [[../library/analysis/lahti_2018_federer_characterization_finite_perimeter/_index|lahti_2018_federer_characterization_finite_perimeter]]
- [[../library/analysis/lahti_2018_federer_characterization_finite_perimeter/theorem_1_1|lahti_2018_federer_characterization_finite_perimeter / theorem_1_1]]
- [[../library/discrete_geometry/aichholzer_2019_triangles_colored_euclidean_plane/_index|aichholzer_2019_triangles_colored_euclidean_plane]]
- [[../library/discrete_geometry/aichholzer_2019_triangles_colored_euclidean_plane/theorem_3_2|aichholzer_2019_triangles_colored_euclidean_plane / theorem_3_2]]
- [[../library/discrete_geometry/bialostocki_2006_minimum_sets_forcing_monochromatic_triangles/_index|bialostocki_2006_minimum_sets_forcing_monochromatic_triangles]]
- [[../library/discrete_geometry/currier_2024_any_two_coloring_plane_contains_monochromatic/_index|currier_2024_any_two_coloring_plane_contains_monochromatic]]
- [[../library/discrete_geometry/currier_2024_any_two_coloring_plane_contains_monochromatic/corollary_1_3|currier_2024_any_two_coloring_plane_contains_monochromatic / corollary_1_3]]
- [[../library/discrete_geometry/currier_2024_any_two_coloring_plane_contains_monochromatic/lemma_2_1|currier_2024_any_two_coloring_plane_contains_monochromatic / lemma_2_1]]
- [[../library/discrete_geometry/currier_2024_any_two_coloring_plane_contains_monochromatic/lemma_2_2|currier_2024_any_two_coloring_plane_contains_monochromatic / lemma_2_2]]
- [[../library/discrete_geometry/currier_2024_any_two_coloring_plane_contains_monochromatic/theorem_1_1|currier_2024_any_two_coloring_plane_contains_monochromatic / theorem_1_1]]
- [[../library/discrete_geometry/erdos_1973_euclidean_ramsey_theorems/_index|erdos_1973_euclidean_ramsey_theorems]]
- [[../library/discrete_geometry/erdos_1973_euclidean_ramsey_theorems/conjecture_p347|erdos_1973_euclidean_ramsey_theorems / conjecture_p347]]
- [[../library/discrete_geometry/erdos_1973_euclidean_ramsey_theorems/corollary_10|erdos_1973_euclidean_ramsey_theorems / corollary_10]]
- [[../library/discrete_geometry/erdos_1973_euclidean_ramsey_theorems/historical_questions|erdos_1973_euclidean_ramsey_theorems / historical_questions]]
- [[../library/discrete_geometry/erdos_1973_euclidean_ramsey_theorems/theorem_9|erdos_1973_euclidean_ramsey_theorems / theorem_9]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/_index|erdos_1975_euclidean_ramsey_theorems_iii]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/conjecture_1|erdos_1975_euclidean_ramsey_theorems_iii / conjecture_1]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/conjecture_3|erdos_1975_euclidean_ramsey_theorems_iii / conjecture_3]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/corollary_10|erdos_1975_euclidean_ramsey_theorems_iii / corollary_10]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/corollary_20|erdos_1975_euclidean_ramsey_theorems_iii / corollary_20]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_1|erdos_1975_euclidean_ramsey_theorems_iii / theorem_1]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_14|erdos_1975_euclidean_ramsey_theorems_iii / theorem_14]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_16|erdos_1975_euclidean_ramsey_theorems_iii / theorem_16]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_17|erdos_1975_euclidean_ramsey_theorems_iii / theorem_17]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_27|erdos_1975_euclidean_ramsey_theorems_iii / theorem_27]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_28|erdos_1975_euclidean_ramsey_theorems_iii / theorem_28]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_5|erdos_1975_euclidean_ramsey_theorems_iii / theorem_5]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_6|erdos_1975_euclidean_ramsey_theorems_iii / theorem_6]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_7|erdos_1975_euclidean_ramsey_theorems_iii / theorem_7]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_8|erdos_1975_euclidean_ramsey_theorems_iii / theorem_8]]
- [[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_9|erdos_1975_euclidean_ramsey_theorems_iii / theorem_9]]
- [[../library/discrete_geometry/frankl_1986_all_triangles_are_ramsey/_index|frankl_1986_all_triangles_are_ramsey]]
- [[../library/discrete_geometry/frankl_1986_all_triangles_are_ramsey/theorem_1|frankl_1986_all_triangles_are_ramsey / theorem_1]]
- [[../library/discrete_geometry/graham_2017_euclidean_ramsey_theory/_index|graham_2017_euclidean_ramsey_theory]]
- [[../library/discrete_geometry/graham_2017_euclidean_ramsey_theory/conjecture_11_1_1|graham_2017_euclidean_ramsey_theory / conjecture_11_1_1]]
- [[../library/discrete_geometry/graham_2017_euclidean_ramsey_theory/conjecture_11_1_2|graham_2017_euclidean_ramsey_theory / conjecture_11_1_2]]
- [[../library/discrete_geometry/graham_2017_euclidean_ramsey_theory/conjecture_11_1_3|graham_2017_euclidean_ramsey_theory / conjecture_11_1_3]]
- [[../library/discrete_geometry/graham_2017_euclidean_ramsey_theory/theorem_11_1_4|graham_2017_euclidean_ramsey_theory / theorem_11_1_4]]
- [[../library/discrete_geometry/grytczuk_2016_fractional_j_fold_colouring_plane/_index|grytczuk_2016_fractional_j_fold_colouring_plane]]
- [[../library/discrete_geometry/grytczuk_2016_fractional_j_fold_colouring_plane/theorem_1|grytczuk_2016_fractional_j_fold_colouring_plane / theorem_1]]
- [[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/_index|jelinek_2009_monochromatic_triangles_two_colored_plane]]
- [[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/corollary_1_4|jelinek_2009_monochromatic_triangles_two_colored_plane / corollary_1_4]]
- [[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/theorem_2_1|jelinek_2009_monochromatic_triangles_two_colored_plane / theorem_2_1]]
- [[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/theorem_3_19|jelinek_2009_monochromatic_triangles_two_colored_plane / theorem_3_19]]
- [[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/theorem_3_20|jelinek_2009_monochromatic_triangles_two_colored_plane / theorem_3_20]]
- [[../library/discrete_geometry/jelinek_2009_monochromatic_triangles_two_colored_plane/theorem_3_3|jelinek_2009_monochromatic_triangles_two_colored_plane / theorem_3_3]]
- [[../library/discrete_geometry/mundinger_2025_neural_discovery_mathematics_do_machines_dream/_index|mundinger_2025_neural_discovery_mathematics_do_machines_dream]]
- [[../library/discrete_geometry/mundinger_2025_neural_discovery_mathematics_do_machines_dream/variant_4|mundinger_2025_neural_discovery_mathematics_do_machines_dream / variant_4]]
- [[../library/discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/_index|openai_2026_euclidean_plane_not_five_colorable]]
- [[../library/discrete_geometry/patel_2025_biggest_open_problem_euclidean_ramsey_theory/_index|patel_2025_biggest_open_problem_euclidean_ramsey_theory]]
- [[../library/discrete_geometry/patel_2025_biggest_open_problem_euclidean_ramsey_theory/theorem_2_12|patel_2025_biggest_open_problem_euclidean_ramsey_theory / theorem_2_12]]
- [[../library/discrete_geometry/patel_2025_biggest_open_problem_euclidean_ramsey_theory/theorem_2_13|patel_2025_biggest_open_problem_euclidean_ramsey_theory / theorem_2_13]]
- [[../library/discrete_geometry/plasma_ai_2026_monochromatic_triangles_two_colorings_plane/_index|plasma_ai_2026_monochromatic_triangles_two_colorings_plane]]
- [[../library/discrete_geometry/plasma_ai_2026_monochromatic_triangles_two_colorings_plane/evidence/verify/statement_fidelity/_index|plasma_ai_2026_monochromatic_triangles_two_colorings_plane / evidence/verify/statement_fidelity/_index]]
- [[../library/discrete_geometry/plasma_ai_2026_monochromatic_triangles_two_colorings_plane/main_theorem|plasma_ai_2026_monochromatic_triangles_two_colorings_plane / main_theorem]]
- [[../library/discrete_geometry/shader_1976_all_right_triangles_are_ramsey_e2/_index|shader_1976_all_right_triangles_are_ramsey_e2]]
- [[../library/discrete_geometry/shader_1976_all_right_triangles_are_ramsey_e2/corollary_4|shader_1976_all_right_triangles_are_ramsey_e2 / corollary_4]]
- [[../library/discrete_geometry/shader_1976_all_right_triangles_are_ramsey_e2/corollary_5|shader_1976_all_right_triangles_are_ramsey_e2 / corollary_5]]
- [[../library/discrete_geometry/shader_1976_all_right_triangles_are_ramsey_e2/lemma_1|shader_1976_all_right_triangles_are_ramsey_e2 / lemma_1]]
- [[../library/discrete_geometry/shader_1976_all_right_triangles_are_ramsey_e2/theorem_2|shader_1976_all_right_triangles_are_ramsey_e2 / theorem_2]]
- [[../library/discrete_geometry/shader_1976_all_right_triangles_are_ramsey_e2/theorem_3|shader_1976_all_right_triangles_are_ramsey_e2 / theorem_3]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/_index|shkredov_2015_problems_euclidean_ramsey_theory]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/corollary_4|shkredov_2015_problems_euclidean_ramsey_theory / corollary_4]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/corollary_7|shkredov_2015_problems_euclidean_ramsey_theory / corollary_7]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/theorem_1|shkredov_2015_problems_euclidean_ramsey_theory / theorem_1]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/theorem_3|shkredov_2015_problems_euclidean_ramsey_theory / theorem_3]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/theorem_6|shkredov_2015_problems_euclidean_ramsey_theory / theorem_6]]
- [[../library/discrete_geometry/shkredov_2015_problems_euclidean_ramsey_theory/theorem_9|shkredov_2015_problems_euclidean_ramsey_theory / theorem_9]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/_index|erdos_1983_combinatorial_problems_geometry]]
- [[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/conjecture_p46|erdos_1983_combinatorial_problems_geometry / conjecture_p46]]
- [[../library/distance_problems/graham_2004_euclidean_ramsey_theory/_index|graham_2004_euclidean_ramsey_theory]]
- [[../library/distance_problems/graham_2004_euclidean_ramsey_theory/conjecture_11_1_1|graham_2004_euclidean_ramsey_theory / conjecture_11_1_1]]
- [[../library/distance_problems/graham_2004_euclidean_ramsey_theory/theorem_11_1_4|graham_2004_euclidean_ramsey_theory / theorem_11_1_4]]
- [[../library/distance_problems/graham_2010_open_problems_euclidean_ramsey_theory/_index|graham_2010_open_problems_euclidean_ramsey_theory]]
- [[../library/distance_problems/graham_2010_open_problems_euclidean_ramsey_theory/conjecture_1|graham_2010_open_problems_euclidean_ramsey_theory / conjecture_1]]
- [[../library/distance_problems/graham_2010_open_problems_euclidean_ramsey_theory/conjecture_2|graham_2010_open_problems_euclidean_ramsey_theory / conjecture_2]]

<!-- END problem library links -->
