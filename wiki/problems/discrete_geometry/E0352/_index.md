---
name: problems/discrete_geometry/E0352
title: Problem 352
desc: |
  Asks whether some $c>0$ makes every measurable set $A\subseteq\mathbb{R}^2$ of
  measure at least $c$ contain the vertices of a triangle of area $1$.
  The proof by yxchen-leo gives $c=74$.
tags:
- Geometry
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:19:32Z
---

# Problem 352

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0352/claims/_index|claims/]]: The 5 claim pages of Problem 352, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Is there some $c>0$ such that every measurable $A\subseteq
\mathbb{R}^2$ of measure $\geq c$ contains the vertices of a triangle of area 1?

**Status.** Yes.
[[problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo|yxchen-leo]]
proved that $c=74$ works, including equality and infinite measure.
The earlier claim by `humanfia` gives an unspecified constant.
Neither argument determines the sharp threshold.

**Source.** [erdosproblems.com/352](https://www.erdosproblems.com/352), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #352,
https://www.erdosproblems.com/352.

**References.**

- [Er78d] Erdős, P., Set-theoretic, measure-theoretic, combinatorial, and
  number-theoretic problems concerning point sets in Euclidean space. Real Anal.
  Exchange (1978/79), 113-138.
- [Er83d] Erdős, Paul, Some combinatorial, geometric and set theoretic problems
  in measure theory. Measure Theory, Oberwolfach 1983: Proceedings of the
  Conference held at Oberwolfach, June 26-July 2, 1983 (1984), 321-327.
- [Ma02] Mauldin, R. D., Some problems in set theory, analysis and geometry.
  (2002), 493-506.
- [Ma13] Mauldin, R. Daniel,
  [[../library/discrete_geometry/mauldin_2013_some_problems_ideas_erdos_analysis_geometry/_index|Some problems and ideas of Erdős in analysis and geometry]].
  (2013), 365-376.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/3d4c73a6c80c4105c14160dba548a09edd3bba37/FormalConjectures/ErdosProblems/352.lean),
which at that commit states the question as a research-open theorem with no
proof and no variants. A separate Lean 4 development of the GitHub account
`humanfia`, public on 2026-12-03, states the same proposition as its theorem
`EuclideanGeometry.exists_triangle_of_volume_ge`: read on 2026-12-04, it
repeats the Formal Conjectures statement of that day up to the names of bound
variables and of the area function, whose definition is the same. Its proof has
not been built or replayed here; the
[[problems/discrete_geometry/E0352/claims/2026_12_03_humanfia|claim page]]
links it. The
[[problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo|submission by yxchen-leo]]
also targets `Erdos352.erdos_352`. Its companion Lean file states a
strict threshold with unsigned area in product coordinates.

## Current assessment

The question is the erdosproblems.com formulation as accessed 2026-09-04:
whether some $c>0$ makes every measurable $A\subseteq\mathbb{R}^2$ of measure at
least $c$ contain the vertices of a triangle of area $1$. Erdős raised it in
Real Anal. Exchange 4 (1978/79), pp. 122–123 ([Er78d]), again in 1981 (p. 30 of
his Scottish Book problems, erdosproblems.com's [Er81b]) and at Oberwolfach in
1983 ([Er83d], p. 323), speculating that $C=4\pi/\sqrt{27}$ might be the right
constant: the open disk of radius $2\cdot3^{-3/4}$ has that area and contains
no triangle of area $1$, since the largest triangle inscribed in a circle is
equilateral. Thus $4\pi/\sqrt{27}$ itself cannot serve as $c$ with the
non-strict inequality in the question.

The two arguments count possible triangles in different ways. On
3 December 2026
[[problems/discrete_geometry/E0352/claims/2026_12_03_humanfia|humanfia]]
claimed that avoiding area $a>0$ forces $|A|\le Ca$ for an absolute
constant $C$. The argument studies pairs of separated vertical strips.

On 16 December 2026
[[problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo|yxchen-leo]]
gave a proof using parallel lines. A chord of length $d>0$ forms a
unit-area triangle with any point on either line parallel to the chord
at distance $2/d$. For a bounded Borel set of area $M$, the
[[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|weighted count]]
of such triangles differs from $M^2$ by at most $CM$ for an absolute
$C<74$. Thus the count is positive for $M>C$. Every Lebesgue measurable
set of measure at least $74$ contains a compact subset of measure greater
than $C$, even if its measure is infinite.

## Known results

The [18 December 2026 posting](https://github.com/Foundation-0/math0/pull/181)
by Ahraz Arifuddin credits humanfia with the solution. Its
[[../library/discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/theorem_1|paper reconstruction]]
claims $C=2400\cdot2^{600}$, so $c=2^{614}$ would suffice. The
[[../library/discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/literal352|Lean transfer]]
gives an unspecified constant for completed Lebesgue measure. It does
not certify the numerical bound.

For convex sets the
[[problems/discrete_geometry/E0352/claims/2002_01_01_freiling_mauldin|outer-measure bound reported by Mauldin in 2002]]
would give an affirmative answer with any $c>4\pi/\sqrt{27}$. This also
follows from Sas's theorem of 1939 on the largest triangle inscribed in
a convex body, which the erdosproblems.com thread cites. In
[[problems/discrete_geometry/E0352/claims/2013_01_01_freiling_mauldin|his 2013 survey]]
Mauldin argues for the same sharp threshold for unions of the interiors
of at most three compact convex sets.

[[problems/discrete_geometry/E0352/claims/1978_01_01_erdos|Erdős in 1978]]
states that sets of infinite measure contain a triangle of every positive
area and leaves the density-theorem argument to the reader. Mauldin and
erdosproblems.com also report that unbounded sets of positive measure
contain one of area $1$. Mauldin's chapters record two reductions.
The question is equivalent to its restriction to unions of the interiors
of finitely many compact convex sets. By Besicovitch's covering theorem,
a positive answer for finite unions of disjoint disks of one radius
would give a positive answer in general, possibly with a worse constant.

An earlier density estimate depends on the size of a containing square.
Bulj and Kovač, On hyperbolic corners and
unit-area triangles in planar sets of large measure, arXiv:2605.30033
(posted 2026-05-28; Kovač linked it in the erdosproblems.com thread on
2026-05-29), state in their Theorem 2 that a measurable $A\subseteq[0,R]^2$
containing no three points spanning a triangle of area $1$ has
$\lvert A\rvert\ll R^2(\log\log R/\log R)^{1/2}$ for $R\ge10$; their
Appendix B reconstructs a remark of Graham to derive the weaker $o(R^2)$. The
authors write that they know no nontrivial lower bound and that the Erdős
problem is still open, and they declare that OpenAI's ChatGPT 5.4 Pro and
ChatGPT 5.5 Pro and Google's Gemini 3.1 Pro were used for an example, a
drafted improvement, the reading of Graham's remark and a figure, the
mathematics and the writing being their own. The thread also holds a
discrete reformulation on grid points and computed extremal sets for small
sizes, which are explorations and not results about the question.

## Status search

The erdosproblems.com problem page and its thread, the
formal-conjectures statement file (a research-open theorem with no proof and no
variants at the commit linked under Formalization), the cited survey and
chapters and the arXiv listing were searched on 2026-10-07. The
Bulj–Kovač preprint was the only paper in them that states the problem
and bears on the general case. A search on 2026-12-04 found no full
solution earlier than humanfia's. The erdosproblems.com page and
[thread](https://www.erdosproblems.com/forum/thread/352), as read that day,
showed no proof claim, and none of the thread's 17 comments, from 23 December
2025 to 3 June 2026, claims one; the community database
[teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/c1515ff370fa57e80c2122d72eeb4489f3529917/data/problems.yaml#L6588)
listed the problem as open at its update of 2026-12-03; and in the public
LeftToSolve project, steps merged from 28 November to 2 December 2026 left
parts of its reduction open
([reduction](https://github.com/lefttosolve2/open-math-agents/blob/5d7db8f2ac7ff53d065aa9299ec91a2018dfa8f0/reductions/Erdos352.erdos_352.R1.lean)).
That search did not cover journals, preprint servers or announcements
elsewhere. The 2026-12-20 reading covered the two Left to Solve
submissions, the associated board notes and review, and the Foundation-0
reconstruction and transfer.

## Route analysis

The [[research/geometric_configuration_interfaces/areas_and_tilings|area
constraints and congruent tilings]] account records the following scope. The
finite-union reduction quantifies over every number of convex components, not
just up to three.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/_index|arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets]]
- [[../library/discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/literal352|arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets / literal352]]
- [[../library/discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/theorem_1|arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets / theorem_1]]
- [[../library/discrete_geometry/erdos_1978_set_theoretic/_index|erdos_1978_set_theoretic]]
- [[../library/discrete_geometry/erdos_1978_set_theoretic/assertion_p122|erdos_1978_set_theoretic / assertion_p122]]
- [[../library/discrete_geometry/erdos_1978_set_theoretic/question_p122|erdos_1978_set_theoretic / question_p122]]
- [[../library/discrete_geometry/mauldin_2013_some_problems_ideas_erdos_analysis_geometry/_index|mauldin_2013_some_problems_ideas_erdos_analysis_geometry]]
- [[../library/discrete_geometry/mauldin_2013_some_problems_ideas_erdos_analysis_geometry/section_5|mauldin_2013_some_problems_ideas_erdos_analysis_geometry / section_5]]
- [[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/_index|yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74]]
- [[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74 / erdos_352]]
- [[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/mo_218508|yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74 / mo_218508]]

<!-- END problem library links -->
