---
name: problems/graph_coloring/E0740
title: Problem 740
desc: |
  Asks whether a graph of infinite chromatic number $\mathfrak{m}$ must contain
  a subgraph of the same chromatic number with no odd cycle of length at most
  $r$.
tags:
- Graph theory
- Chromatic number
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:39:15Z
---

# Problem 740

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0740/claims/_index|claims/]]: The 6 claim pages of Problem 740, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $\mathfrak{m}$ be an infinite cardinal and $G$ be a graph
with chromatic number $\mathfrak{m}$. Let $r\geq 1$. Must $G$ contain a subgraph
of chromatic number $\mathfrak{m}$ which does not contain any odd cycle of
length $\leq r$?

**Status.** Johan Land and Lluis Eriksson each claim a counterexample
in ZFC at $r=3$. Land claims a graph of chromatic number $\aleph_1$.
Eriksson claims an uncountably chromatic graph by a different construction.
In both, every triangle-free subgraph would be countably colorable.
Komjáth and Shelah proved a consistent counterexample at $\aleph_1$.

The erdosproblems.com notes call this a question of Erdős and Hajnal and
record Rödl's theorem for $\mathfrak{m}=\aleph_0$ and $r=3$. They say that
Erdős and Hajnal asked more generally for an $f_r(\mathfrak{m})$ such that
chromatic number at least $f_r(\mathfrak{m})$ forces a subgraph of chromatic
number $\mathfrak{m}$ with no odd cycle of length at most $r$.

**Source.** [erdosproblems.com/740](https://www.erdosproblems.com/740), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #740,
https://www.erdosproblems.com/740.

**References.**

- [Er81] Erdős, P., On the combinatorial problems which I would most like to see
  solved. Combinatorica (1981), 25-42.
- [Er95d] Erdős, Paul, On some problems in combinatorial set theory. Publ. Inst.
  Math. (Beograd) (N.S.) 57(71) (1995), 61-65.

**Formalization.**
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/c0976527b909f03f3f700f068f156014bddfb173/FormalConjectures/ErdosProblems/740.lean)
credits Land with the negative answer and links
[[../library/graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/erdos_740|Ying Chen's formalization]].
Land's own repository includes a Lean proof. Eriksson's
[[../library/graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/obstruction|separate development]]
states the negative answer for a graph on relations.

## Current assessment

The question, in the erdosproblems.com formulation accessed 2026-09-04, asks
whether every graph of infinite chromatic number $\mathfrak{m}$ has, for each
$r\ge1$, a subgraph of chromatic number $\mathfrak{m}$ with no odd cycle of
length at most $r$; for $r=3$ it is the Erdős–Hajnal conjecture that every
$\mathfrak{m}$-chromatic graph has an $\mathfrak{m}$-chromatic triangle-free
subgraph. The first obstruction is
[[problems/graph_coloring/E0740/claims/1988_09_01_komjath_shelah|Komjáth and Shelah's consistent counterexample]]
([[../library/set_theory/komjath_1988_forcing_constructions_uncountably_chromatic_graphs/_index|card]]):
in a model of ZFC with CH there is a graph of chromatic number $\aleph_1$ on
$\omega_1$ all of whose triangle-free subgraphs are countably chromatic, and in
another, with $2^{\aleph_0}=\aleph_2$, one all of whose subgraphs without a
$K(\omega+1)$ are countably chromatic; a subgraph with no odd cycle of length at
most $r\ge3$ is triangle-free, so the statement fails at $\mathfrak{m}=\aleph_1$
for every $r\ge3$ in those models, and ZFC, if consistent, does not prove it.
That is one side of an independence result, a partial claim. The result says
nothing about disprovability; the authors wrote that the conjecture is probably
false in ZFC already but that they could not show it. Komjáth's 2025 survey of
the Erdős–Hajnal problem list
([[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|card]])
records the $r=3$ conjecture as its Problem 45(A), consistently false at
$\aleph_1$ by this result.

The other accepted partial claim is
[[problems/graph_coloring/E0740/claims/1977_06_01_rodl|Rödl's theorem]] (Proc.
Amer. Math. Soc. 64 (1977)): a finite graph of large enough chromatic number
contains a complete graph $K_m$ or a triangle-free subgraph of chromatic number
above $n$, which with the de Bruijn–Erdős theorem and a disjoint union gives the
case $\mathfrak{m}=\aleph_0$ with $r\le4$, the case erdosproblems.com credits to
Rödl, whose finitary form is Rödl's finite theorem, the case $r=4$ of
[[problems/graph_coloring/E0108/_index|Problem 108]]. The erdosproblems.com
notes also record the girth variant from Erdős's 1981 paper, which asks it for
$\mathfrak{m}=\aleph_0$: must a graph of chromatic number $\aleph_0$ contain a
subgraph of chromatic number $\aleph_0$ and girth at least $k$? Its finitary
form is Problem 108, where Rödl's theorem settles $k=4$. The
[[problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer|accepted counterexample claim]]
there refutes the variant for every $k\ge5$: as that problem's page records, a
disjoint union of the claim's graphs has chromatic number $\aleph_0$, and each
of its subgraphs of girth at least $5$ is $6$-colorable. For $r\ge5$ the
finitary form of Problem 740 is instead the odd-girth question.

For the countable case, DottedCalculator's
[[problems/graph_coloring/E0740/claims/2026_08_16_dottedcalculator|forum post]]
of 16 August 2026, with a write-up by GPT 5.6 Sol, claims an affirmative
answer for every $r$ using Steiner's finite odd-girth theorem.

[[problems/graph_coloring/E0740/claims/2026_09_06_land|Land]]
claims a graph on $2^{\aleph_0}$ injective sequences, of chromatic number
$\aleph_1$, whose triangle-free subgraphs are all countably colorable.

[[problems/graph_coloring/E0740/claims/2026_09_07_steiner|Steiner's revised preprint]]
(arXiv:2608.02522v2, 7 September 2026) states the countable case for all
$r$ as its Corollary 1.4, by the same deduction as the August post.

[[problems/graph_coloring/E0740/claims/2026_12_14_eriksson|Eriksson]]
claims the same obstruction as Land at an unspecified uncountable
chromatic number. His argument uses maximal partial functions. In both
constructions the proposed coloring uses an earlier neighbor in the
chosen subgraph. Equal colors on an edge would force a triangle there.
Both claims are compatible with the proposed positive countable case.

The related question in erdosproblems.com's
[[problems/set_theory/E1175/_index|Problem 1175]] asks the weaker form in which
the host graph may have a larger chromatic number than the triangle-free
subgraph.

Search scope: the erdosproblems.com problem page, its discussion thread (one
comment, of 28 May 2026, restating the consistency result through Problem 1175)
and its proof-claims tab, the Komjáth–Shelah paper and Komjáth's 2025 survey,
Rödl's paper in the Proceedings of the American Mathematical Society, the
Crossref records of both papers, the DottedCalculator write-up and the README of
Land's repository at the linked commits, Steiner's preprint arXiv:2608.02522 in
its versions 1 and 2, the formal-conjectures file at the linked revision, and
the community database. Chen's Palomar record, the Lean statements and
proof steps in Chen's and Eriksson's developments, and Eriksson's prize
submission were read on 20 December 2026. None of these developments has
been built or replayed here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/_index|chen_2026_formalized_disproof_erdos_problem_740_lean_4]]
- [[../library/graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/erdos_740|chen_2026_formalized_disproof_erdos_problem_740_lean_4 / erdos_740]]
- [[../library/graph_coloring/erdos_1995_problems_combinatorial_set_theory/_index|erdos_1995_problems_combinatorial_set_theory]]
- [[../library/graph_coloring/erdos_1995_problems_combinatorial_set_theory/section_4|erdos_1995_problems_combinatorial_set_theory / section_4]]
- [[../library/graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/_index|eriksson_2026_short_odd_cycles_infinite_chromatic_number]]
- [[../library/graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/obstruction|eriksson_2026_short_odd_cycles_infinite_chromatic_number / obstruction]]
- [[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|erdos_1981_combinatorial_problems_which_i_would_most]]
- [[../library/set_theory/erdos_1966_chromatic_number_graphs_set_systems/_index|erdos_1966_chromatic_number_graphs_set_systems]]
- [[../library/set_theory/erdos_1966_chromatic_number_graphs_set_systems/assertion_p73|erdos_1966_chromatic_number_graphs_set_systems / assertion_p73]]
- [[../library/set_theory/komjath_1988_forcing_constructions_uncountably_chromatic_graphs/_index|komjath_1988_forcing_constructions_uncountably_chromatic_graphs]]
- [[../library/set_theory/komjath_1988_forcing_constructions_uncountably_chromatic_graphs/theorem_1|komjath_1988_forcing_constructions_uncountably_chromatic_graphs / theorem_1]]
- [[../library/set_theory/komjath_1988_forcing_constructions_uncountably_chromatic_graphs/theorem_2|komjath_1988_forcing_constructions_uncountably_chromatic_graphs / theorem_2]]
- [[../library/set_theory/komjath_1988_forcing_constructions_uncountably_chromatic_graphs/theorem_3|komjath_1988_forcing_constructions_uncountably_chromatic_graphs / theorem_3]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]

<!-- END problem library links -->
