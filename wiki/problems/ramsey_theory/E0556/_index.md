---
name: problems/ramsey_theory/E0556
title: Problem 556
desc: |
  Every three-coloring of the edges of $K_{4n-3}$ forces a monochromatic
  $n$-cycle for $n\ge4$. The bound is sharp for odd $n\ge5$ and fails
  for triangles.
tags:
- Graph theory
- Ramsey theory
status: solved
claim: proved
erdosproblems_label: decidable
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 556

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0556/claims/_index|claims/]]: The 6 claim pages of Problem 556, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $R_3(G)$ denote the minimal $m$ such that if the edges of
$K_m$ are $3$-coloured then there must be a monochromatic copy of $G$. Show that

$$
R_3(C_n) \leq 4n-3.
$$

**Statement (modified).** Let $R_3(G)$ denote the minimal $m$ such that if
the edges of $K_m$ are $3$-coloured then there must be a monochromatic copy of
$G$. Show that for every $n>3$

$$
R_3(C_n) \leq 4n-3.
$$

**Notes.** The unrestricted wording at erdosproblems.com includes $n=3$,
where $R_3(C_3)=R(3,3,3)=17>9$. The exact value is due to
[[problems/ramsey_theory/E0556/claims/1955_01_01_greenwood_gleason|R. E. Greenwood and A. M. Gleason]]
in [Combinatorial relations and chromatic graphs](https://doi.org/10.4153/CJM-1955-001-4)
(1955). A coloring of $K_{10}$ suffices to see the failure. In each
of two disjoint copies of $K_5$, color a pentagon red and its complement
blue. Color all edges between the copies green. Each red or blue component
is a five-cycle and the green graph is bipartite, so any nine vertices
give a counterexample. KentaKitamura pointed out the triangle exception
in the discussion on 13 July 2026.

Erdős also gave no restriction in [Er81], Part V, display (3), p. 9 of
the re-typeset copy, or [Er81c], display (15), printed p. 13. Both note
the predicted sharpness for odd $n$. The equality conjecture for odd
$n>3$ appears in [KSS05], p. 2, display (2), and [BeSk09], p. 2,
display (1). OEIS A389335 states the conjectured upper bound for
$n\ge4$, including even lengths as in Erdős's wording. The modified
Statement inserts only "for every $n>3$".

**Formulation.** $R_3(C_n)=R(C_n,C_n,C_n)$. A coloring may use fewer
than three colors. The cycle has $n$ distinct vertices, and the colors of
its chords are unrestricted.

**Status.** Yes for every $n>3$. The
[[problems/ramsey_theory/E0556/claims/2026_12_14_vinnor|Lean proof published by vinnor]]
establishes $R_3(C_n)\le4n-3$ for both parities. For odd $n\ge5$ the
four-clique construction gives the matching lower bound. For sufficiently
large even $n$, Benevides and Skokan proved the sharper value $2n$.

**Source.** T. F. Bloom, [Erdős Problem #556](https://www.erdosproblems.com/556),
accessed 2026-09-17. The page, last edited 8 February 2026, gives [Er81]
and [Er81c] as sources. Its commentary cites [Lu99], [KSS05] and [BeSk09]
and links OEIS A389335. Up to 6 October 2026 the label was DECIDABLE,
meaning resolved up to a finite check.

**References.**

- [BoEr73] Bondy, J. A. and Erdős, P., Ramsey numbers for cycles in graphs.
  J. Combinatorial Theory Ser. B 14 (1973), no. 1, 46--54,
  doi:10.1016/S0095-8956(73)80005-X; Section 4, p. 53. Library home:
  [[../library/ramsey_theory/bondy_1973_ramsey_numbers_cycles_graphs/_index|bondy_1973_ramsey_numbers_cycles_graphs]].
- [KSS05] Kohayakawa, Y., Simonovits, M. and Skokan, J., The 3-colored
  Ramsey number of odd cycles. Proceedings of GRACO2005, Electron. Notes
  Discrete Math. 19 (2005), 397--402, doi:10.1016/j.endm.2005.05.053 (an
  extended abstract); the full proof is CDAM Research Report
  LSE-CDAM-2008-16 (38 pages), whose pages and statement numbers are used
  here: Theorem 1, p. 2; Claim 2, p. 4; Theorem 3, p. 5. Library home:
  [[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/_index|kohayakawa_2005_3_colored_ramsey_number_odd_cycles]].
- [BeSk09] Benevides, F. S. and Skokan, J., The 3-colored Ramsey number of
  even cycles. J. Combin. Theory Ser. B 99 (2009), no. 4, 690--708,
  doi:10.1016/j.jctb.2008.12.002; locators are those of CDAM Research
  Report LSE-CDAM-2008-17 (22 pages): Theorem 1, p. 2; Lemma 2, p. 3.
  Library home:
  [[../library/ramsey_theory/benevides_2009_3_colored_ramsey_number_even_cycles/_index|benevides_2009_3_colored_ramsey_number_even_cycles]].
- [JeSk21] Jenssen, M. and Skokan, J., Exact Ramsey numbers of odd cycles
  via nonlinear optimisation. Adv. Math. (2021), Paper No. 107444, 46 pp.;
  arXiv:1608.05705. Theorem 1.2: $R_k(C_n)=2^{k-1}(n-1)+1$ for fixed
  $k\ge2$ and all sufficiently large odd $n$; its $k=3$ case is the odd
  half of this problem for large $n$. Library home:
  [[../library/ramsey_theory/jenssen_2021_exact_ramsey_numbers_odd_cycles_via/_index|jenssen_2021_exact_ramsey_numbers_odd_cycles_via]];
  result page
  [[../library/ramsey_theory/jenssen_2021_exact_ramsey_numbers_odd_cycles_via/theorem_1_2|Theorem 1.2]].
- [Lu99] Łuczak, T., $R(C_n,C_n,C_n)\leq(4+o(1))n$. J. Combin. Theory Ser.
  B 75 (1999), no. 2, 174--187, doi:10.1006/jctb.1998.1874. Its abstract
  and its zbMATH review (Zbl 0934.05091) state the bound $(4+o(1))n$ for
  every $n$, asymptotically sharp for odd $n$; [KSS05] (3) and [BeSk09]
  p. 2 quote the odd case.
- [LSS12] Łuczak, T., Simonovits, M. and Skokan, J., On the multi-colored
  Ramsey numbers of cycles. J. Graph Theory 69 (2012), 169--175;
  arXiv:1005.3926. Cited from its abstract: bounds for $k\ge4$ colors,
  adjacent to this problem.
- [Er81] Erdős, P., On the combinatorial problems which I would most like to
  see solved. Combinatorica 1 (1981), 25--42. erdosproblems.com source key; Part
  V, display (3), p. 9 of the re-typeset copy. Library home:
  [[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|erdos_1981_combinatorial_problems_which_i_would_most]].
- [Er81c] Erdős, P., Some new problems and results in graph theory and
  other branches of combinatorial mathematics. Combinatorics and graph
  theory (Calcutta, 1980), Lecture Notes in Math. 885, Springer (1981),
  9--17; display (15), printed p. 13. Library home:
  [[../library/ramsey_theory/erdos_1981_new_problems_results_graph_theory_other/_index|erdos_1981_new_problems_results_graph_theory_other]].
- [OEIS] Beregovsky, E., Sequence A389335, The On-Line Encyclopedia of
  Integer Sequences (2025), <https://oeis.org/A389335>, accessed
  2026-09-17: $R(C_n,C_n,C_n)$ for $n=3,\ldots,8$, with the conjecture
  stated as "$a(n)\le4n-3$ for $n\ge4$" and Radziszowski's survey among
  its links.

**Formalization.** The Lean theorem
[[../library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|Erdos556.erdos_556]]
proves the upper bound for every $n\ge4$. The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/556.lean)
uses the same range and links
[Skyler Niedzielski's formalization](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000055&version=1)
of the odd lower bound. Alexander J. D. Russell's separate Lean
development states both the upper bound and equality for odd $n\ge5$.

## Current assessment

**The bound for all lengths above three.** The only exception to the
unrestricted inequality is the triangle. The
[[../library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|proof of Theorem 1]]
forces a monochromatic $C_n$ at order $4n-3$ for every $n\ge4$. The
written argument uses weighted paths and cycle extension for even
lengths. For odd lengths it studies induced bipartite subgraphs and
vertices outside them. The Lean proof handles the short cycles
separately, including the unrestricted nine-cycle problem on $33$
vertices. A refutation certificate rules out any coloring of $K_{17}$
without a monochromatic five-cycle.

**Sharpness for odd lengths.** For odd $n$, partition $4n-4$ vertices
into four sets $X_1,\ldots,X_4$ of size $n-1$ and color each clique
green. Color the edges from $X_1$ to $X_2$ and from $X_3$ to $X_4$
blue. Color all edges between $X_1\cup X_2$ and $X_3\cup X_4$ red.
This is a choice of colors in the first construction of [KSS05],
[[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/claim_2|Claim 2]].
The red and blue graphs are bipartite. Each green component is too small
for $C_n$. Hence $R_3(C_n)\ge4n-3$, which gives equality together with
the upper bound for every odd $n\ge5$.

**Origin.** The erdosproblems.com source [Er81c] states the problem in Erdős's
own words (printed p. 13): "Following some preliminary results of Bondy and
myself, V. Rosta and independently Faudree and Schelp determined $r(C_n,C_m)$
for every $n$ and $m$. Bondy and I conjectured $r(C_n,C_n,C_n)\le4n-3$, (15)
which is still open. For odd $n$, (15), if true, is best possible." No
restriction on $n$ is printed, which is the wording erdosproblems.com
reproduces. Section 4 of [BoEr73] (printed p. 53) states, for $k$ colors and odd
$n$, that "It is easy to see" $R(C_n,\ldots,C_n)\ge2^{k-1}(n-1)+1$ and "we can
show" $R(C_n,\ldots,C_n)\le(k+2)!\,n$, with no proof and without calling
equality a conjecture
([[../library/ramsey_theory/bondy_1973_ramsey_numbers_cycles_graphs/comments_p53|result page]]);
for $k=3$ the lower bound is $4n-3$. The equality conjecture for odd $n>3$ is
attributed to that paper by [KSS05] (p. 2, display (2)), by [BeSk09] (p. 2,
display (1)) and, as "attributed to Bondy and Erdős", by [JeSk21] (p. 2,
Conjecture 1.1, for every $k\ge2$). erdosproblems.com's other source key, [Er81]
(Part V, display (3), p. 9 of the re-typeset copy), prints the same conjecture,
again with no restriction on $n$: "Bondy and I [7] conjectured (3)
$r(C_n,C_n,C_n)\le4n-3$. It is easy to see that if (3) is true then for odd $n$
it is best possible." (its [7] is [BoEr73])

**Earlier results for large odd lengths.** Kohayakawa, Simonovits and
Skokan [KSS05],
[[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/theorem_1|Theorem 1]]
(report p. 2), state that for all sufficiently large odd $n_1,n_2,n_3$,
$R(C_{n_1},C_{n_2},C_{n_3})=4\max\{n_1,n_2,n_3\}-3$. Their argument
uses the regularity method in a stability theorem (Theorem 3, p. 5).
Jenssen and Skokan [JeSk21],
[[../library/ramsey_theory/jenssen_2021_exact_ramsey_numbers_odd_cycles_via/theorem_1_2|Theorem 1.2]],
proved the diagonal formula $R_k(C_n)=2^{k-1}(n-1)+1$ for each fixed
$k\ge2$ and all sufficiently large odd $n$. At $k=3$ this gives $4n-3$.
Their compactness argument supplies no effective threshold.

**Łuczak's bounds.** The title, abstract and zbMATH review of [Lu99]
(Zbl 0934.05091) give $R_3(C_n)\le(4+o(1))n$ for both parities, with
asymptotic equality for odd $n$. The error term leaves the additive
constant undetermined. The erdosproblems.com commentary credits the
paper with $3n+o(n)$ for even $n$. Neither the abstract nor the review
states that bound.

**Even lengths.** Benevides and Skokan [BeSk09],
[[../library/ramsey_theory/benevides_2009_3_colored_ramsey_number_even_cycles/theorem_1|Theorem 1]]
(report p. 2), proved $R_3(C_n)=2n$ for sufficiently large even $n$.
They give no explicit threshold. Their coloring of $K_{2n-1}$ in
Lemma 2 (p. 3) gives $R_3(C_n)\ge2n$ for every even $n\ge4$.

**Small lengths.** OEIS A389335 lists
$R_3(C_n)=17,11,17,12,25,16$ for $n=3,\ldots,8$. The corresponding
values of $4n-3$ are $9,13,17,21,25,29$. The inequality fails at $3$
and holds at $4$ through $8$, with equality at $5$ and $7$. These
values are quoted from the sequence without tracing each to its source.

**Another argument.**
[[problems/ramsey_theory/E0556/claims/2026_12_16_russell|Russell]]
claims the same upper bound for all $n\ge4$ and equality for odd $n\ge5$.
He claims that for even $n\ge4$ a single color class with at least one third of
the edges suffices. For odd lengths he uses two-color stability and a
separate argument for $n=2k+1$ with $k\ge14$.

**Restricted cases.** For $n=2k+1$, $k\ge3$,
[Yi Yu](https://doi.org/10.5281/zenodo.24764921) gives sufficient
conditions involving a common deletion that makes two color graphs
bipartite. [Kawane](https://doi.org/10.5281/zenodo.25142767) treats
restrictions at length nine, and
[Kapre](https://doi.org/10.5281/zenodo.25268396) reports a Toeplitz
threshold, where the color depends only on the difference of the vertex
indices. These are restricted results, read from the abstracts.

**Adjacent results (not status).** For $k\ge4$ colors and odd $n$, [LSS12]
(abstract) gives $R_k(C_n)\le k2^kn+o(n)$, and for even $n$,
$R_k(C_n)\le kn+o(n)$; [JeSk21] settles the odd case exactly for every
fixed $k$ and large $n$ ([[problems/ramsey_theory/E0554/_index|Problem 554]]
concerns the opposite regime, $n$ fixed and $k\to\infty$, where the
formula fails by a result of Day and Johnson quoted on p. 2 of [JeSk21]).
The multicolor even-cycle question is [[problems/ramsey_theory/E0555/_index|Problem 555]].

**Search scope.** The 20 December 2026 reading included the GitHub
manuscripts, top-level Lean results, Hexagon record, DataCite abstracts,
Palomar listing and formal-conjectures file. The earlier search covered
the following sources.

- erdosproblems.com: problem page, discussion thread and proof-claim tab; the
  community database record and the formal-conjectures directory.
- The primary sources as stated: [KSS05] report pp. 2--5 and [BeSk09]
  report pp. 2--3; [BoEr73] p. 53 and [Er81c] pp. 12--13; [JeSk21]
  pp. 1--3.
- OEIS A389335 (JSON record).
- arXiv API metadata searches: `abs:Ramsey AND abs:"odd cycles"` together
  with the four spellings of "three-colored" (none),
  `abs:"Ramsey number" AND abs:cycles AND abs:Bondy` (seven records: the
  multicolor odd-cycle upper bounds of Lin and Chen 2015 and Axenovich et
  al. 2025, Gallai--Ramsey numbers, [JeSk21]), `abs:"multicolour Ramsey"
  AND abs:cycles` (one record, paths and even cycles); the abstract of
  1005.3926.
- Crossref: the records of [BeSk09] and [KSS05] (bibliographic queries)
  and [Lu99] (DOI).
- Semantic Scholar: the citation list of [BeSk09] (64 records, scanned by
  title: bipartite and Gallai--Ramsey variants, connected matchings,
  mixed-parity cycles; nothing on the three-color odd case below the
  thresholds).

Not searched: MathSciNet, Google Scholar, X; zbMATH only for the review of
[Lu99] (Zbl 0934.05091). Unread: the text of [Lu99]; the sources of the OEIS
values (Radziszowski's survey); [Er81c] beyond pp. 12--13; the journal texts of
[BeSk09] and [JeSk21]; the GRACO2005 abstract.

**Proof coverage.** The
[[problems/ramsey_theory/E0556/claims/2026_12_14_vinnor|proof published by vinnor]]
covers the full modified Statement. The main statements of [KSS05],
[BeSk09], [JeSk21] and Russell's work were checked separately.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/ramsey_theory/benevides_2009_3_colored_ramsey_number_even_cycles/_index|benevides_2009_3_colored_ramsey_number_even_cycles]]
- [[../library/ramsey_theory/benevides_2009_3_colored_ramsey_number_even_cycles/theorem_1|benevides_2009_3_colored_ramsey_number_even_cycles / theorem_1]]
- [[../library/ramsey_theory/bondy_1973_ramsey_numbers_cycles_graphs/_index|bondy_1973_ramsey_numbers_cycles_graphs]]
- [[../library/ramsey_theory/bondy_1973_ramsey_numbers_cycles_graphs/comments_p53|bondy_1973_ramsey_numbers_cycles_graphs / comments_p53]]
- [[../library/ramsey_theory/erdos_1981_new_problems_results_graph_theory_other/_index|erdos_1981_new_problems_results_graph_theory_other]]
- [[../library/ramsey_theory/jenssen_2021_exact_ramsey_numbers_odd_cycles_via/_index|jenssen_2021_exact_ramsey_numbers_odd_cycles_via]]
- [[../library/ramsey_theory/jenssen_2021_exact_ramsey_numbers_odd_cycles_via/theorem_1_2|jenssen_2021_exact_ramsey_numbers_odd_cycles_via / theorem_1_2]]
- [[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/_index|kohayakawa_2005_3_colored_ramsey_number_odd_cycles]]
- [[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/claim_2|kohayakawa_2005_3_colored_ramsey_number_odd_cycles / claim_2]]
- [[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/theorem_1|kohayakawa_2005_3_colored_ramsey_number_odd_cycles / theorem_1]]
- [[../library/ramsey_theory/kohayakawa_2005_3_colored_ramsey_number_odd_cycles/theorem_3|kohayakawa_2005_3_colored_ramsey_number_odd_cycles / theorem_3]]
- [[../library/ramsey_theory/russell_2026_regularity_free_resolution_bondy_erdos_three_color_cycle_ramsey_conjecture/_index|russell_2026_regularity_free_resolution_bondy_erdos_three_color_cycle_ramsey_conjecture]]
- [[../library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/_index|vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles]]
- [[../library/ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles / theorem_1]]
- [[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|erdos_1981_combinatorial_problems_which_i_would_most]]

<!-- END problem library links -->
