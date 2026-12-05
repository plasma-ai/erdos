---
name: problems/set_systems/E0644
title: Problem 644
desc: |
  Bounds the size of a set needed to meet every member of a family of
  $k$-element sets in which any $r$ members are all met by one pair. The
  question is whether this size is asymptotically a constant times $k$.
tags:
- Combinatorics
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T07:25:23Z
---

# Problem 644

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0644/claims/_index|claims/]]: The 2 claim pages of Problem 644, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(k,r)$ be minimal such that if $A_1,A_2,\ldots$ is a family
of sets, all of size $k$, such that for every collection of $r$ of the $A_is$
there is some pair $\{x,y\}$ which intersects all of the $A_j$, then there is
some set of size $f(k,r)$ which intersects all of the sets $A_i$. Is it true
that

$$
f(k,7)=(1+o(1))\frac{3}{4}k?
$$

Is it true that for any $r\geq 3$ there exists some constant $c_r$ such that

$$
f(k,r)=(1+o(1))c_rk?
$$

**Status.** Open.

**Source.** [erdosproblems.com/644](https://www.erdosproblems.com/644), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #644,
https://www.erdosproblems.com/644.

**References.**

- [EFKT92] Erdős, P. and Fon-Der-Flaass, D. and Kostochka, A. V. and Tuza, Zs.,
  Small transversals in uniform hypergraphs. Siberian Adv. Math. (1992), 82-88.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/644.lean).

## Current assessment

The status above is the erdosproblems.com label. One of the two claim pages,
[[problems/set_systems/E0644/claims/1992_01_01_erdos_fon_der_flaass_kostochka_tuza|the exact values of Erdős, Fon-Der-Flaass, Kostochka and Tuza]],
records the refereed values $f(k,3)=2k$, $f(k,4)=\lceil3k/2\rceil$,
$f(k,5)=\lceil5k/4\rceil$ and $f(k,6)=k$, an accepted partial claim that
answers the second question yes for $r=3,4,5,6$ and covers neither the
$r=7$ asymptotic nor the second question for $r\ge7$, so the derived standing
is open; the erdosproblems.com commentary prints the two middle values with
floors, which fail already for $k=3$.

For $r=7$ the bounds are those of Fon-Der-Flaass, Kostochka and Woodall,
*Transversals in uniform hypergraphs with property (7,2)*, Discrete Math. 207
(1999), 277--284, whose $f(k,7,2)$ is this page's $f(k,7)$ (the identification
is made on the
[[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/_index|source card]]).
Their
[[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/theorem_1|Theorem 1]]
(p. 278) gives $f(4q,7)\ge3q+1$ for every $q\ge10$, and their
[[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/theorem_2|Theorem 2]]
(p. 281) gives $f(k,7)\le\lceil7k/8\rceil$ for every $k\ge8$. Adding to each
set a new point of its own keeps the hypothesis and does not lower the least
size of a set meeting every member, so $f(k,7)$ is nondecreasing in $k$; hence
$3\lfloor k/4\rfloor+1\le f(k,7)\le\lceil7k/8\rceil$ for $k\ge40$, and
$f(k,7)\ge(3/4-o(1))k$. Whether $f(k,7)/k$ tends to $3/4$, the first
question, stays open, and so does the second question for every $r\ge7$.
For fixed $r\ge3$, Bucić, Korándi and Sudakov (arXiv:1902.05055) give
$f(k,r)\le2k$
([[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/observation_5_1|Observation 5.1]])
and, through a derivation on the result page of their
[[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/theorem_5_7|Theorem 5.7]],
$\liminf_{k\to\infty}f(k,r)/k\ge1/(\sqrt r-1)$, about $0.608$ for $r=7$;
neither shows that $f(k,r)/k$ converges. Kostochka (*Transversals in uniform
hypergraphs with property $(p,2)$*, Combinatorica 22 (2002), 275--285) quotes
the general bounds of [EFKT92], which was not read here, as his
[[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a|Theorem A]]
(p. 276): $f(k,r)>k/\sqrt r$ for all $k$ and $r$, and
$f(k,r)\le2\lceil k/(\lfloor\sqrt r\rfloor-1)\rceil$ for $k>r>4$. The upper
bound is $2\lceil k/2\rceil$ for $9\le r\le15$ and at most
$2\lceil k/3\rceil$ for $r\ge16$. As printed it can hold only for families
of at least $r$ sets: fewer sets satisfy the hypothesis vacuously, so
$r-1$ disjoint sets give $f(k,r)\ge r-1$, and the bound is read with that
floor. The same holds for the bound $2k$ above, which Bucić, Korándi and
Sudakov prove for collections of at most $r$ sets. His own
[[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1|Theorem 1]]
(p. 276) gives $f(k,r)\le\frac{3\sqrt3}{4}\,k/(\sqrt r-o(\sqrt r))$ whenever
$r<0.01k^{2/3}$, with an error term the paper does not make explicit, so it
gives no value at any fixed $r$. These bounds settle neither
question, so they have no claim pages. The project's notes on these sources
are in
[[research/erdos_644/_index|the Problem 644 research folder]].

Plasma AI's partial claim, on the
[[problems/set_systems/E0644/claims/2026_10_19_plasma_ai|Plasma AI claim page]],
proves that every family of sets of size at most $k$ with
$\tau>\lceil3k/4\rceil+1$ has at most nine members with no two-point
transversal, and hence that $f(k,r)\le\max\{\lceil3k/4\rceil+1,r-1\}$ for
every $r\ge9$, so $\limsup_{k\to\infty}f(k,r)/k\le3/4$. It improves the
explicit published record for $9\le r\le15$ only: there it lowers the upper
coefficient $7/8$, which Theorem 2 of Fon-Der-Flaass, Kostochka and Woodall
gives for every $r\ge7$, while for $r\ge16$ Theorem A(ii) as Kostochka quotes
it is smaller. It is author-recorded and pending, and it settles neither
question.

The assessment covers the library sources linked here, whose proofs were read
for structure only; beyond them, the one literature search recorded is that
of 2026-12-05 for work after 2002, described on Plasma AI's claim page.
Plasma AI's proof is the only one examined here, by a second reader whose
report is filed with its claim page; no proof has had a graded independent
review.

## Research

[[research/erdos_644/_index|Research guide for Problem 644]]
records the current arguments, their scope, and the remaining gap.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/ramsey_theory/erdos_1997_some_recent_problems_results_graph_theory/_index|erdos_1997_some_recent_problems_results_graph_theory]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/_index|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/corollary_2_9|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / corollary_2_9]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/lemma_5_10|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / lemma_5_10]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/lemma_5_8|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / lemma_5_8]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/observation_5_1|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / observation_5_1]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/proposition_5_6|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / proposition_5_6]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/proposition_a_1|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / proposition_a_1]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/theorem_1_7|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / theorem_1_7]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/theorem_5_2|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / theorem_5_2]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/theorem_5_3|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / theorem_5_3]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/theorem_5_7|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / theorem_5_7]]
- [[../library/set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/theorem_6_1|bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs / theorem_6_1]]
- [[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/_index|fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2]]
- [[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/lemma_1|fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2 / lemma_1]]
- [[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/theorem_1|fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2 / theorem_1]]
- [[../library/set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/theorem_2|fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2 / theorem_2]]
- [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/_index|kostochka_2002_transversals_uniform_hypergraphs_property_p_2]]
- [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/question_p276|kostochka_2002_transversals_uniform_hypergraphs_property_p_2 / question_p276]]
- [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1|kostochka_2002_transversals_uniform_hypergraphs_property_p_2 / theorem_1]]
- [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_2|kostochka_2002_transversals_uniform_hypergraphs_property_p_2 / theorem_2]]
- [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a|kostochka_2002_transversals_uniform_hypergraphs_property_p_2 / theorem_a]]
- [[../library/set_systems/tuza_1985_critical_hypergraphs_intersecting_set_pair_systems/_index|tuza_1985_critical_hypergraphs_intersecting_set_pair_systems]]
- [[../library/set_systems/tuza_1985_critical_hypergraphs_intersecting_set_pair_systems/lemma_4|tuza_1985_critical_hypergraphs_intersecting_set_pair_systems / lemma_4]]
- [[../library/set_systems/tuza_1985_critical_hypergraphs_intersecting_set_pair_systems/theorem_17|tuza_1985_critical_hypergraphs_intersecting_set_pair_systems / theorem_17]]
- [[../library/set_systems/tuza_1985_critical_hypergraphs_intersecting_set_pair_systems/theorem_20|tuza_1985_critical_hypergraphs_intersecting_set_pair_systems / theorem_20]]
- [[../library/set_systems/tuza_1985_critical_hypergraphs_intersecting_set_pair_systems/theorem_6|tuza_1985_critical_hypergraphs_intersecting_set_pair_systems / theorem_6]]

<!-- END problem library links -->
