---
name: problems/discrepancy/E0161
title: Problem 161
desc: |
  Asks whether the least $m$ such that some 2-coloring of the complete
  $t$-uniform hypergraph on $n$ vertices gives every set of $m$ or more vertices
  at least an $\alpha$ fraction of edges in each color varies continuously as
  $\alpha$ goes from 0 to 1/2, or jumps.
tags:
- Combinatorics
- Hypergraphs
- Ramsey theory
- Discrepancy
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 161

[[problems/discrepancy/_index|..]]

[[problems/discrepancy/E0161/claims/_index|claims/]]: The 2 claim pages of Problem 161, one per claimant's result.
The problem's standing derives from them.

***

**Statement.** Let $\alpha\in[0,1/2)$ and $n,t\geq 1$. Let $F^{(t)}(n,\alpha)$
be the smallest $m$ such that we can $2$-colour the edges of the complete
$t$-uniform hypergraph on $n$ vertices such that if $X\subseteq [n]$ with
$\lvert X\rvert \geq m$ then there are at least $\alpha \binom{\lvert
X\rvert}{t}$ many $t$-subsets of $X$ of each colour.

For fixed $n,t$ as we change $\alpha$ from $0$ to $1/2$ does $F^{(t)}(n,\alpha)$
increase continuously or are there jumps? Only one jump?

**Formulation.** The erdosproblems.com wording as accessed on 2026-09-04, which
erdosproblems.com corrected on 16 January 2026 from "largest $m$" to "smallest
$m$" after a thread comment, is read as Erdős's source reads it (1990, printed
pp. 21--22), because two of its phrases conflict with erdosproblems.com's own
commentary. Its "at least $\alpha\binom{|X|}{t}$" makes the case $\alpha=0$
vacuous, while the commentary calls that case the usual Ramsey function; Erdős
requires more than that many $t$-subsets of each color, so $F^{(t)}(n,0)$ is
the least $m$ for which some coloring has no monochromatic set of $m$
vertices, the inverse of the two-color $t$-uniform Ramsey function.
The question whether $F^{(t)}(n,\alpha)$ increases continuously or jumps asks,
for fixed $t$, how the order of growth of $F^{(t)}(n,\alpha)$ as $n\to\infty$
changes as $\alpha$ runs through $[0,1/2)$; for a single $n$ the function is
integer-valued and nondecreasing in $\alpha$, so it cannot change continuously,
and the fixed-$n$ reading is degenerate.

**Status.** For triples, Conlon, Fox and Sudakov proved that the order is
$\sqrt{\log n}$ throughout $0<\alpha<1/2$. Whether it drops at $\alpha=0$
is open. Mubayi claims the order $(\log n)^{1/(t-1)}$ throughout the same
interval for every $t\ge2$, with just one jump, at zero, for $t\ge4$.

**Source.** [erdosproblems.com/161](https://www.erdosproblems.com/161), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #161,
https://www.erdosproblems.com/161.

**References.**

- [CFS10] Conlon, D., Fox, J. and Sudakov, B., Hypergraph Ramsey numbers.
  J. Amer. Math. Soc. 23 (2010), no. 1, 247--266, DOI
  10.1090/S0894-0347-09-00645-6; arXiv:0808.3760v1 (27 August 2008). Section
  6.2, pp. 16--17 of the preprint. Library home:
  [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/_index|conlon_2008_hypergraph_ramsey_numbers]].
- [CFS11] Conlon, David and Fox, Jacob and Sudakov, Benny, Large almost
  monochromatic subsets in hypergraphs. Israel J. Math. 181 (2011), no. 1,
  423--432, DOI 10.1007/s11856-011-0016-6; arXiv:0901.3912 (25 January
  2009). Library home:
  [[../library/discrepancy/conlon_2011_large_almost_monochromatic_subsets_hypergraphs/_index|conlon_2011_large_almost_monochromatic_subsets_hypergraphs]].
- [Er90b] Erdős, Paul, Problems and results on graphs and hypergraphs:
  similarities and differences. Mathematics of Ramsey theory (1990), 12-28;
  pp. 21--22, displays (31)--(32) and the jump question. Library home:
  [[../library/ramsey_theory/erdos_1990_problems_results_graphs_hypergraphs_similarities_differences/_index|erdos_1990_problems_results_graphs_hypergraphs_similarities_differences]].

**Formalization.** The formal-conjectures
[file for Problem 161](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/161.lean)
cites Mubayi for part (ii), the interior question for $t\ge3$. Both main
statements have `sorry`. Ronan Youyi Ren's
[Lean development](https://github.com/imperialsailren-netizen/erdos-161-lean)
([Zenodo](https://doi.org/10.5281/zenodo.24771800), 3 December 2026)
claims the interior comparison for triples, for $t=4$ on $(343/838,1/2)$
and for every $t\ge4$ on an explicit interval below $1/2$. In
`Solution.lean`, `of_hypergraph_nikiforov` assumes the general clique
blow-up bound. The threshold $G$ in `Erdos161/Spec.lean` requires positive
counts at least $\alpha\binom{|X|}{t}$ in each color. For
$0<\alpha<\beta<1/2$, $G(n,t,\alpha)\le F^{(t)}(n,\alpha)\le G(n,t,\beta)$,
so comparisons throughout an open interval pass to the strict convention.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-04).** The statement
above, read as the Formulation says. The page carried a prize and the label
OPEN when accessed and gave its last edit as 16 January 2026. The
erdosproblems.com commentary says that $\alpha=0$ gives the
usual Ramsey function, that the Erdős--Hajnal--Rado conjecture would give
$F^{(t)}(n,0)\asymp\log_{t-1}n$, credits Erdős and Spencer with a bound of
order $(\log n)^{1/(t-1)}$ for $\alpha>0$, and credits [CFS11] with the case
$t=3$, where it says there is only one jump, at $\alpha=0$. The commentary
prints the two inequalities reversed, $\ll$ for [CFS11] and $\gg$ for Erdős
and Spencer: the paper's theorem is a lower bound and the random coloring is
the upper bound, as Erdős's display (31) also has it. The erdosproblems.com
thread holds three comments: the correction of 16 January 2026 recorded under
Formulation, acknowledged by the curator the same day, and a comment of 18
October 2025 relating the problem to a hypergraph form of the Nikiforov
conjecture. The proof-claim tab is empty.

**What is known.** Erdős's display (31) [Er90b, p. 21] gives, for $\alpha$
close to $1/2$, $F_2^{(r)}(n,\alpha)\asymp_\alpha(\log n)^{1/(r-1)}$, the
upper bound credited to Erdős and Spencer, and display (32) records the
bounds of order $\log_{r-1}n$ at $\alpha=0$ that the Erdős--Hajnal--Rado
conjecture would give; his guess is that the jump occurs all in one step at
$0$. For $t=3$, Theorem 1 of [CFS11] gives
$F^{(3)}(n,\alpha)\gg_\alpha\sqrt{\log n}$ for every fixed $\alpha>0$, and
the random coloring gives the matching $\ll_\alpha\sqrt{\log n}$, so the
order of growth is the same on all of $(0,1/2)$ and no jump occurs inside
$(0,1/2)$; that is the accepted partial claim on
[[problems/discrepancy/E0161/claims/2009_01_25_conlon_fox_sudakov|the
Conlon--Fox--Sudakov page]]. Whether $F^{(3)}(n,0)$ is of smaller order
is open. It inverts the two-color $3$-uniform Ramsey number, so the jump
would mean $\log r_3(k;2)/k^2\to\infty$ (Mubayi, p. 3). The commentary's
"only one jump" for triples goes beyond [CFS11].

For $t\ge4$, Theorem 6.2 of [CFS10] gives
$F^{(t)}(n,\alpha)>c(\log n)^{\epsilon}$ for fixed $0<\alpha<1/2$ and
some $\epsilon=\epsilon(t,\alpha)>0$. The stepping-up bound (display (16)
of [Er90b]) gives $F^{(t)}(n,0)\ll\log_{t-2}n$. These bounds already give
the jump at zero, as Mubayi observes on p. 2.
[[problems/discrepancy/E0161/claims/2026_11_24_mubayi|Mubayi's claim]]
would rule out all further jumps. His proof uses a large monochromatic
complete multipartite hypergraph with enough classes that almost all
$t$-sets in their union meet $t$ different classes.

For the literal fixed-$n$ reading, the
[report of Patrick White and Claude (Anthropic)](https://erdosproblemaday.com/report/161)
of 26 July 2026 claims two jumps for $n=6$, $t=4$. With the non-strict
inequality and $m>n$ allowed, it gives $5$, $6$ and $7$ on $(0,2/5]$,
$(2/5,7/15]$ and $(7/15,1/2)$ respectively. This concerns a different
question from the asymptotic one.

**Scope.** The search covered erdosproblems.com and its thread, [Er90b],
[CFS10], [CFS11] and, on 2026-12-20, the report, Mubayi's preprint and
the Lean statements above. The preprint's main proof was not verified and
the Lean proofs were not replayed here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrepancy/conlon_2011_large_almost_monochromatic_subsets_hypergraphs/_index|conlon_2011_large_almost_monochromatic_subsets_hypergraphs]]
- [[../library/discrepancy/conlon_2011_large_almost_monochromatic_subsets_hypergraphs/theorem_1|conlon_2011_large_almost_monochromatic_subsets_hypergraphs / theorem_1]]
- [[../library/discrepancy/conlon_2011_large_almost_monochromatic_subsets_hypergraphs/theorem_2|conlon_2011_large_almost_monochromatic_subsets_hypergraphs / theorem_2]]
- [[../library/discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/_index|mubayi_2026_large_blow_ups_uniform_hypergraphs]]
- [[../library/discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/corollary_3|mubayi_2026_large_blow_ups_uniform_hypergraphs / corollary_3]]
- [[../library/discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/theorem_1|mubayi_2026_large_blow_ups_uniform_hypergraphs / theorem_1]]
- [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/_index|conlon_2008_hypergraph_ramsey_numbers]]
- [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/theorem_6_2|conlon_2008_hypergraph_ramsey_numbers / theorem_6_2]]
- [[../library/ramsey_theory/erdos_1990_problems_results_graphs_hypergraphs_similarities_differences/_index|erdos_1990_problems_results_graphs_hypergraphs_similarities_differences]]

<!-- END problem library links -->
