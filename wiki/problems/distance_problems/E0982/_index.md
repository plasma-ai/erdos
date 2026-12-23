---
name: problems/distance_problems/E0982
title: Problem 982
desc: |
  Asks whether $n$ points in convex position in the plane always include a
  vertex with at least $\lfloor n/2\rfloor$ distinct distances to the other
  vertices.
tags:
- Geometry
- Convexity
- Distances
status: open
claim: none
erdosproblems_label: falsifiable
created: 2026-09-04T09:17:27Z
updated: 2026-12-23T03:22:09Z
---

# Problem 982

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0982/claims/_index|claims/]]: The 6 claim pages of Problem 982, one per claimant's result; the problem's standing derives from them.

***

**Statement.** If $n$ distinct points in $\mathbb{R}^2$ form a convex polygon
then some vertex has at least $\lfloor \frac{n}{2}\rfloor$ different distances
to other vertices.

**Status.** The general problem is open. The bounds of
[[problems/distance_problems/E0982/claims/1952_02_01_moser|Moser 1952]],
[[problems/distance_problems/E0982/claims/1994_01_01_erdos_fishburn|Erdős and Fishburn 1994]]
and
[[problems/distance_problems/E0982/claims/2006_09_29_dumitrescu|Dumitrescu 2006]]
settle $3\le n\le7$ and $n=9$.
[[problems/distance_problems/E0982/claims/1997_01_01_fishburn|Fishburn's 1997 chapter]]
states a bound on the sum of the vertex counts that implies the case $n=8$.
[[problems/distance_problems/E0982/claims/2026_11_02_lee|Paul J. Lee]]
claims a computer verification through $n=13$.

**Source.** [erdosproblems.com/982](https://www.erdosproblems.com/982), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #982,
https://www.erdosproblems.com/982.

**References.**

- [BaRo13] Bárány, Imre and Roldán-Pensado, Edgardo, A question from a famous
  paper of Erdős. Discrete Comput. Geom. (2013), 253-261.
- [Du06b] Dumitrescu, Adrian, On distinct distances from a vertex of a convex
  polygon. Discrete Comput. Geom. 36 (2006), 503-509.
- [Er46b] Erdős, P., On sets of distances of $n$ points. Amer. Math. Monthly
  (1946), 248-250.
- [ErFi94] Erdős, Paul and Fishburn, Peter, A postscript on distances in convex
  $n$-gons. Discrete Comput. Geom. (1994), 111-117.
- [Fi97] Fishburn, Peter, Distances in Convex Polygons. The Mathematics of
  Paul Erdös II, Springer (1997), 284-293.
- [Mo52] Moser, Leo, On the different distances determined by $n$ points. Amer.
  Math. Monthly (1952), 85-91.
- [NPPZ13] Nivasch, Gabriel and Pach, János and Pinchasi, Rom and Zerbib, Shira,
  The number of distinct distances from a vertex of a convex polygon. J. Comput.
  Geom. (2013), 1-12.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/982.lean).

## Current assessment

The regular $n$-gon shows that $\lfloor n/2\rfloor$ would be sharp. For
$n=8$ the three general bounds above guarantee only three distances.
Fishburn's
[[../library/distance_problems/fishburn_1997_distances_convex_polygons/theorem_2_1|Theorem 2.1]]
[Fi97, p. 287] states that the minimum sum of the eight counts is $28$.
Their average is at least $7/2$, so some vertex sees at least four distinct
distances. The statement was checked in both editions. The second edition
omits details of the octagon case analysis.

Lee reports that his search for counterexamples leaves no distance pattern
for $n=8,10$ and only one for $n=12$. He rules out that pattern by an exact
polynomial identity. The cases $n=11,13$ follow by deleting a vertex and
applying the preceding even case. This assessment of individual orders
stops at $n=13$.

**Forum claim without a page.** The erdosproblems.com proof-claims tab carries a
partial claim by Scott Duke Kominers, posted under the forum account skominers
on 2026-07-25 ([tab
entry](https://www.erdosproblems.com/forum/thread/982/proof-claims#proof-claim-140)),
with a
[write-up](https://scottkom.com/assets/articles/Kominers_Distinct_Distances_from_a_Vertex.pdf)
and no formalization; the entry names GPT 5.6 Sol and Claude Fable 5 as the
systems used. Writing $f(n)$ for the largest number such that every convex
$n$-gon has a vertex with at least $f(n)$ distinct distances to the other
vertices, it claims

$$
f(n)\ge\Bigl(\frac{13}{36}+\frac{3}{5270}\Bigr)n-O(1),
$$

which improves the additive term $1/22701$ in the coefficient of Nivasch,
Pach, Pinchasi and Zerbib [NPPZ13] by a factor of about $12.9$ and leaves the
leading term $13/36$ of Dumitrescu [Du06b] unchanged, by refining their
iteration over good edges and witnesses. The claim has no page because it is a
better lower bound on a falsifiable statement that settles no case of it: it
proves the $\lfloor n/2\rfloor$ bound for no $n$ and for no class of
polygons, and its author calls it a long way from the conjecture. No review of
the write-up is recorded, and the erdosproblems.com page, last edited before the
claim, does not mention it.

**Known results.** erdosproblems.com records the lower bounds
$f(n)\ge\lceil n/3\rceil$ of Moser [Mo52],
$f(n)\ge\lfloor n/3+1\rfloor$ of Erdős and Fishburn [ErFi94],
$f(n)\ge\lceil(13n-6)/36\rceil$ of Dumitrescu [Du06b] and
$f(n)\ge(13/36+1/22701)n-O(1)$ of Nivasch, Pach, Pinchasi and Zerbib
[NPPZ13], and the counterexamples of Bárány and Roldán-Pensado [BaRo13] to
Erdős's stronger conjecture about convex curves. The first three bounds
have the claim pages named under Status; the last two results follow the
erdosproblems.com remarks, and the bound of [NPPZ13], with its unspecified
$O(1)$, settles no case and has no claim page.

## Route analysis

The [[research/distance_multiplicity_interfaces/exact_optimizers|exact
optimizers and local geometric obstructions]] account records the following
scope. At n=8 the explicit Dumitrescu bound is ceil(98/36)=3, below the target
4.

The [[research/leads/concentric_polygon_census/_index|exact symmetric-family
census]] of Plasma AI, a pending partial claim on
[[problems/distance_problems/E0982/claims/2026_10_19_plasma_ai|its claim page]],
excludes counterexamples among two half-step concentric regular
$m$-gons for $3\le m\le32$ and the specified diagonal stretches of regular
$n$-gons for $8\le n\le24$. It enumerates all positive critical parameters
exactly, checks strict convexity and every vertex orbit, and covers the
generic complement by proof. This is author-recorded finite evidence, without
independent review; unbounded orders and other families are not exhausted.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/altman_1963_problem_p_erdos/_index|altman_1963_problem_p_erdos]]
- [[../library/distance_problems/barany_2013_question_famous_paper_erdos/_index|barany_2013_question_famous_paper_erdos]]
- [[../library/distance_problems/barany_2013_question_famous_paper_erdos/theorem_1_1|barany_2013_question_famous_paper_erdos / theorem_1_1]]
- [[../library/distance_problems/barany_2013_question_famous_paper_erdos/theorem_1_2|barany_2013_question_famous_paper_erdos / theorem_1_2]]
- [[../library/distance_problems/barany_2013_question_famous_paper_erdos/theorem_1_3|barany_2013_question_famous_paper_erdos / theorem_1_3]]
- [[../library/distance_problems/barany_2013_question_famous_paper_erdos/theorem_1_4|barany_2013_question_famous_paper_erdos / theorem_1_4]]
- [[../library/distance_problems/dumitrescu_2006_distinct_distances_vertex_convex_polygon/_index|dumitrescu_2006_distinct_distances_vertex_convex_polygon]]
- [[../library/distance_problems/dumitrescu_2006_distinct_distances_vertex_convex_polygon/theorem_2|dumitrescu_2006_distinct_distances_vertex_convex_polygon / theorem_2]]
- [[../library/distance_problems/erdos_1946_sets_distances_points/_index|erdos_1946_sets_distances_points]]
- [[../library/distance_problems/erdos_1946_sets_distances_points/conjecture_p248|erdos_1946_sets_distances_points / conjecture_p248]]
- [[../library/distance_problems/erdos_1975_problems_elementary_combinatorial_geometry/_index|erdos_1975_problems_elementary_combinatorial_geometry]]
- [[../library/distance_problems/erdos_1975_problems_elementary_combinatorial_geometry/section_1_convex_polygons_p100|erdos_1975_problems_elementary_combinatorial_geometry / section_1_convex_polygons_p100]]
- [[../library/distance_problems/erdos_1994_postscript_distances_convex_gons/_index|erdos_1994_postscript_distances_convex_gons]]
- [[../library/distance_problems/erdos_1994_postscript_distances_convex_gons/inequality_p116|erdos_1994_postscript_distances_convex_gons / inequality_p116]]
- [[../library/distance_problems/erdos_1994_postscript_distances_convex_gons/theorem_p112|erdos_1994_postscript_distances_convex_gons / theorem_p112]]
- [[../library/distance_problems/erdos_fishburn_1995_multiplicities_interpoint_distances_finite_planar_sets/_index|erdos_fishburn_1995_multiplicities_interpoint_distances_finite_planar_sets]]
- [[../library/distance_problems/fishburn_1997_distances_convex_polygons/_index|fishburn_1997_distances_convex_polygons]]
- [[../library/distance_problems/fishburn_1997_distances_convex_polygons/theorem_2_1|fishburn_1997_distances_convex_polygons / theorem_2_1]]
- [[../library/distance_problems/nivasch_2013_number_distinct_distances_vertex_convex_polygon/_index|nivasch_2013_number_distinct_distances_vertex_convex_polygon]]
- [[../library/distance_problems/nivasch_2013_number_distinct_distances_vertex_convex_polygon/lemma_2|nivasch_2013_number_distinct_distances_vertex_convex_polygon / lemma_2]]
- [[../library/distance_problems/nivasch_2013_number_distinct_distances_vertex_convex_polygon/theorem_1|nivasch_2013_number_distinct_distances_vertex_convex_polygon / theorem_1]]
- [[../library/distance_problems/nivasch_2013_number_distinct_distances_vertex_convex_polygon/theorem_9|nivasch_2013_number_distinct_distances_vertex_convex_polygon / theorem_9]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/_index|sheffer_2014_distinct_distances_open_problems_current_bounds]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/problem_7|sheffer_2014_distinct_distances_open_problems_current_bounds / problem_7]]

<!-- END problem library links -->
