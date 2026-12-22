---
name: problems/graph_coloring/E0706
title: Problem 706
desc: |
  Asks for an estimate of $L(r)$, the largest chromatic number of a graph on
  finitely many points in $\mathbb{R}^2$ whose edges join pairs at one of $r$
  prescribed distances, and whether $L(r)\le r^{O(1)}$.
tags:
- Graph theory
- Chromatic number
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:51:06Z
---

# Problem 706

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0706/claims/_index|claims/]]: The 4 claim pages of Problem 706, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $L(r)$ be such that if $G$ is a graph formed by taking a
finite set of points $P$ in $\mathbb{R}^2$ and some set $A\subset (0,\infty)$ of
size $r$, where the vertex set is $P$ and there is an edge between two points if
and only if their distance is a member of $A$, then $\chi(G)\leq L(r)$.

Estimate $L(r)$. In particular, is it true that $L(r)\leq r^{O(1)}$?

**Status.** No. For every natural $C$ there are arbitrarily large $r$
with $L(r)>r^C$.
[[problems/graph_coloring/E0706/claims/2026_12_06_leung|Mira Leung]]
formalized the argument of Howe, Huffman, Kohlmeyer and Kruer. They credit
[[problems/graph_coloring/E0706/claims/2026_11_04_galan|Sergi Galán]]
with the negative answer. The theorem rules out a polynomial bound
without specifying the growth rate of $L(r)$.

**Source.** [erdosproblems.com/706](https://www.erdosproblems.com/706), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #706,
https://www.erdosproblems.com/706.

**Formalization.** formal-conjectures states the second question as the
theorem `Erdos706.erdos_706` of
[`FormalConjectures/ErdosProblems/706.lean`](https://github.com/google-deepmind/formal-conjectures/blob/9833012f66a47cdd3a6f3eca9cb4b84e0f18a003/FormalConjectures/ErdosProblems/706.lean),
added by its commit of 09:54 UTC on 22 October 2026, which merged pull
request 7016 there. The theorem says that some natural number $C$ has the
following property for all large $r$: every finite set $P$ of points of the
plane and every set $A$ of $r$ positive reals give a graph on $P$, joining
two distinct points whose distance lies in $A$, of chromatic number at most
$r^C$. Its docstring reads $L(r)\le r^{O(1)}$ that way and notes that small
$r$ must be excluded, since $L(1)\ge5$. It is tagged as an open research
question, its proof is `sorry`, and "Estimate $L(r)$" is not formalized.
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_706|Leung's Lean theorem]]
negates the polynomial bound. Two other developments, by Howe, Huffman,
Kohlmeyer and Kruer and by the account KirAnRumyantsev1, state that
negation, as recorded on
[[problems/graph_coloring/E0706/claims/2026_11_04_galan|Galán's claim page]].
[[problems/graph_coloring/E0706/claims/2026_11_15_bass|Bass]]
states it as `OAI.Soifer.erdos706_original_negative`. The erdosproblems.com
page, as cached on 5 September 2026, showed no formalized statement.

## Current assessment

Take $L(r)$ to be the least common upper bound. Leung's theorem gives,
for every natural $C$ and every cutoff $R$, some $r\ge R$ and a finite
distance graph requiring more than $r^C$ colors. This also defeats any
bound $Kr^\alpha$ with fixed $K>0$ by choosing $C>\alpha$ and then $R$
large enough that $R^{C-\alpha}>K$. The theorem allows the distances
and point set to depend on $C$ and $R$. It does not give an exponential
lower bound or witnesses for every large $r$.

The broader request to estimate $L(r)$ names no target. A direct
square-grid product coloring gives $r+1\le L(r)\le16^r$. The
construction and the collinear clique lower bound are in the
[[research/methods/chromatic_threshold_interfaces|distance-coloring analysis]].

Several manuscripts claim exponential lower bounds for every $r\ge1$.
They use Theorem 2.3 of OpenAI's *The Euclidean plane is not
five-colorable*, a rigidity theorem for rotation-invariant measures
on the characters of the algebraic plane.
[[problems/graph_coloring/E0706/claims/2026_10_10_crocker|Carson Crocker]]
states his bound conditionally on that theorem. Galán and
[[problems/graph_coloring/E0706/claims/2026_11_15_bass|Henry Bass]]
state their results unconditionally, citing OpenAI's Lean proof.

For suitable sets of $r$ integer distances with large consecutive
ratios, Crocker claims at least $4.04^r$ colors, Galán more than
$4.0485^r$ and Bass more than $4.0486^r$. Galán's version 8 also claims
at least $6\cdot4.0486^{r-1}$ colors. For the explicit distances
$1,4096,\ldots,4096^{r-1}$ Bass claims at least
$1+\frac{22}{15}(2.5^r-1)$ colors. Howe, Huffman, Kohlmeyer and Kruer
claim more than $3.89911^r$ colors for $1,q,\ldots,q^{r-1}$ for every
integer $q\ge10^{34}$, a refinement whose priority they leave open.
Their Lean development states the lower bound $2^r$ and Bass's states
$\frac49(3/2)^r$. Galán's manuscript states the base $2$ too, for
$r$ algebraic distances whose consecutive ratios exceed an effective
threshold, from Theorem 5.1 of de Oliveira Filho and Vallentin, in the
proof of its Corollary 6 (p. 9, Corollary 5, p. 5, in version 3).
The upper bound $L(r)\le7^r$, from products of $r$ hexagonal
$7$-colorings, each scaled to one distance, is older. The erdosproblems.com
thread records it, and Crocker's note reports it from Naslund. Galán's
manuscript states it too, and Howe, Huffman, Kohlmeyer and Kruer state it
with a Lean proof.

Two other results bear on the question without answering it for the plane.
Boris Bukh's *Measurable sets with excluded distances*, which the claimants
cite as Geom. Funct. Anal. 18 (2008), 668–697 (arXiv:math/0703856), states
in its abstract that the density of a set avoiding $k$ distances "is
exponentially small in $k$ provided the ratios $d_1/d_2$, $d_2/d_3$, ...,
$d_{k-1}/d_k$ are all small enough"; so a coloring whose color classes are
measurable needs exponentially many colors for such distances. The
Statement allows any coloring, and Bukh's theorem alone says nothing about
colorings whose classes are not measurable. Only the paper's arXiv abstract
was read here; the form of its Theorem 1 that the claims use is taken from
their manuscripts. James Davies's preprint *Measurable obstructions for
unmeasurable colourings*, arXiv:2610.12301v1 (8 October 2026), states, with
Bukh's theorem, that in every dimension $d\ge4$ sets of $k$ distances with
rational squares and widely separated ratios need at least
$(m_1(\mathbb R^d)+\epsilon)^{-k}$ colors for arbitrary colorings of
$\mathbb R^d$ (its Theorem 1.2), and
hopes to extend its techniques to dimensions $2$ and $3$. A lower bound in
$\mathbb R^4$ gives none in the plane, so it does not answer this problem.
Its abstract and its Theorem 1.2 were read, and its proofs were not; it is
recorded as a claim on
[[problems/discrete_geometry/E0704/claims/2026_10_08_davies|Problem 704]].

A search of 2026-11-26 for claims on the polynomial question covered the
corpus's library and the problem's sources; arXiv, through its API, for
submissions from 1 October to 26 November 2026 on forbidden distances,
chromatic numbers with distances, measurable chromatic numbers, colorings
of the plane avoiding distances, several distances and the problem's
number; Zenodo's records, on forbidden distances, the problem's number and
chromatic numbers with distances; GitHub's repository search, on the
problem's number, forbidden distances, the chromatic number of the plane
with distances and chromatic transfer; the claims list of
erdosproblems.ai, which held no claim for the problem; the Palomar
registry's public lists of its entries in Erdős problems of discrete
geometry (MSC 52C10), all 33 of them, and in coloring of graphs and
hypergraphs (MSC 05C15), the newest 50 of 62, read on 2026-11-26, none of
them on this problem, and its text search for the problem's number and for
forbidden distances, which returned no entry; Hexagon's works, through its
API on 2026-11-26, for the problem's number in titles, abstracts and all
fields and for forbidden distance, Bukh, the chromatic number of the plane
and colouring, which hold one work on the problem, hexagon:2611.00779v1,
published on 21 November 2026, the revised manuscript of Howe, Huffman,
Kohlmeyer and Kruer recorded on Galán's claim page; and the
erdosproblems.com page and thread as cached on 5 September 2026. The
thread's one comment, of 3 May 2026, records the lower bound
$\gg r\sqrt{\log r}$ that "The usual lattice construction gives", as
Naslund discussed on MathOverflow, the upper bound $7^r$ and $L(2)\ge6$,
and no exponential
lower bound. The search found the works recorded here and Davies's
preprint; Galán's manuscript was reached through the awards pull request
that cites it. A public feed, pull request 215 of the repository
techno-optimist/erdos-frontier-atlas, opened and merged on 10 November
2026, lists Problem 706 among "Many unrefereed Hexagon Math / GitHub Lean
claims on individual Erdős problems", left for a later pass, and gives no
link for it; the Hexagon search above found no work on the problem
published by that day, and which claim the feed means is not on record.
The search did not cover journals, MathSciNet or zbMATH, MathOverflow,
Hexagon beyond those queries, X, erdosproblems.com after the cache, the
Justin Sun Prize catalog beyond that pull request, Conjectures.io, the Palomar
registry beyond those lists and searches, or GitHub's code search, and it
does not show that no other claim exists.

The statements in Leung's Palomar submission and in the Left to Solve
submission were read on 20 December 2026. Both concern the polynomial
question. Neither target states Galán's quantitative lower bound.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/_index|erdos_1981_applications_graph_theory_combinatorial_methods_number]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/unit_distance_graphs_p142|erdos_1981_applications_graph_theory_combinatorial_methods_number / unit_distance_graphs_p142]]
- [[../library/discrete_geometry/openai_2026_euclidean_plane_not_five_colorable/_index|openai_2026_euclidean_plane_not_five_colorable]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_706|leung_2026_formal_conjectures_proofs / erdos_706]]
- [[../library/graph_coloring/akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs/_index|akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs]]
- [[../library/graph_coloring/akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs/theorem_5|akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs / theorem_5]]
- [[../library/graph_coloring/akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs/theorem_6|akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs / theorem_6]]
- [[../library/graph_coloring/akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs/theorem_7|akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs / theorem_7]]
- [[../library/graph_coloring/akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs/theorem_8|akhiiarov_2025_lower_bounds_independence_numbers_distance_graphs / theorem_8]]
- [[../library/graph_coloring/berdnikov_2014_chromatic_number_euclidean_space_two_forbidden/_index|berdnikov_2014_chromatic_number_euclidean_space_two_forbidden]]
- [[../library/graph_coloring/berdnikov_2014_chromatic_number_euclidean_space_two_forbidden/definition_p791|berdnikov_2014_chromatic_number_euclidean_space_two_forbidden / definition_p791]]
- [[../library/graph_coloring/berdnikov_2014_chromatic_number_euclidean_space_two_forbidden/lemma_p791|berdnikov_2014_chromatic_number_euclidean_space_two_forbidden / lemma_p791]]
- [[../library/graph_coloring/berdnikov_2014_chromatic_number_euclidean_space_two_forbidden/table_p793|berdnikov_2014_chromatic_number_euclidean_space_two_forbidden / table_p793]]
- [[../library/graph_coloring/berdnikov_2014_chromatic_number_euclidean_space_two_forbidden/theorem_p791|berdnikov_2014_chromatic_number_euclidean_space_two_forbidden / theorem_p791]]
- [[../library/graph_coloring/berdnikov_2016_estimate_chromatic_number_euclidean_space_several/_index|berdnikov_2016_estimate_chromatic_number_euclidean_space_several]]
- [[../library/graph_coloring/berdnikov_2016_estimate_chromatic_number_euclidean_space_several/theorem_2|berdnikov_2016_estimate_chromatic_number_euclidean_space_several / theorem_2]]
- [[../library/graph_coloring/berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden/_index|berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden]]
- [[../library/graph_coloring/berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden/corollary_p80|berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden / corollary_p80]]
- [[../library/graph_coloring/berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden/theorem_1|berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden / theorem_1]]
- [[../library/graph_coloring/berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden/theorem_2|berdnikov_2018_chromatic_numbers_distance_graphs_several_forbidden / theorem_2]]
- [[../library/graph_coloring/chybowskasokol_2023_coloring_distance_graphs_plane/_index|chybowskasokol_2023_coloring_distance_graphs_plane]]
- [[../library/graph_coloring/exoo_2019_6_chromatic_two_distance_graph_plane/_index|exoo_2019_6_chromatic_two_distance_graph_plane]]
- [[../library/graph_coloring/exoo_2019_6_chromatic_two_distance_graph_plane/claim_2_1|exoo_2019_6_chromatic_two_distance_graph_plane / claim_2_1]]
- [[../library/graph_coloring/exoo_2019_6_chromatic_two_distance_graph_plane/claim_2_2|exoo_2019_6_chromatic_two_distance_graph_plane / claim_2_2]]
- [[../library/graph_coloring/exoo_2019_6_chromatic_two_distance_graph_plane/theorem_1_4|exoo_2019_6_chromatic_two_distance_graph_plane / theorem_1_4]]
- [[../library/graph_coloring/goncalves_2025_sphere_packings_euclidean_space_forbidden_distances/_index|goncalves_2025_sphere_packings_euclidean_space_forbidden_distances]]
- [[../library/graph_coloring/gorskaya_2009_estimating_chromatic_numbers_euclidean_space_convex/_index|gorskaya_2009_estimating_chromatic_numbers_euclidean_space_convex]]
- [[../library/graph_coloring/gorskaya_2009_estimating_chromatic_numbers_euclidean_space_convex/table_p797|gorskaya_2009_estimating_chromatic_numbers_euclidean_space_convex / table_p797]]
- [[../library/graph_coloring/kiranrumyantsev1_2026_erdos_706/_index|kiranrumyantsev1_2026_erdos_706]]
- [[../library/graph_coloring/kiranrumyantsev1_2026_erdos_706/oma_disproof|kiranrumyantsev1_2026_erdos_706 / oma_disproof]]
- [[../library/graph_coloring/naslund_2023_chromatic_number_r_n_multiple_forbidden/_index|naslund_2023_chromatic_number_r_n_multiple_forbidden]]
- [[../library/graph_coloring/naslund_2023_chromatic_number_r_n_multiple_forbidden/problem_4|naslund_2023_chromatic_number_r_n_multiple_forbidden / problem_4]]
- [[../library/graph_coloring/naslund_2023_chromatic_number_r_n_multiple_forbidden/theorem_1|naslund_2023_chromatic_number_r_n_multiple_forbidden / theorem_1]]
- [[../library/graph_coloring/naslund_2023_chromatic_number_r_n_multiple_forbidden/theorem_2|naslund_2023_chromatic_number_r_n_multiple_forbidden / theorem_2]]
- [[../library/graph_coloring/naslund_2023_chromatic_number_r_n_multiple_forbidden/theorem_3|naslund_2023_chromatic_number_r_n_multiple_forbidden / theorem_3]]
- [[../library/graph_coloring/naslund_2023_chromatic_number_r_n_multiple_forbidden/theorem_4|naslund_2023_chromatic_number_r_n_multiple_forbidden / theorem_4]]
- [[../library/graph_coloring/parts_2020_small_6_chromatic_two_distance_graph/_index|parts_2020_small_6_chromatic_two_distance_graph]]
- [[../library/graph_coloring/parts_2020_small_6_chromatic_two_distance_graph/theorem_p4|parts_2020_small_6_chromatic_two_distance_graph / theorem_p4]]
- [[../library/graph_coloring/parts_2023_more_certainty_coloring_plane_forbidden_distance/_index|parts_2023_more_certainty_coloring_plane_forbidden_distance]]

<!-- END problem library links -->
