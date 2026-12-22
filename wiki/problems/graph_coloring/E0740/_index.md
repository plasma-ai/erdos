---
name: problems/graph_coloring/E0740
title: Problem 740
desc: |
  Some graph of infinite chromatic number has a finite bound $r$ such that
  every subgraph of the same chromatic number contains an odd cycle of
  length at most $r$.
tags:
- Graph theory
- Chromatic number
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T22:39:15Z
---

# Problem 740

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0740/claims/_index|claims/]]: The 7 claim pages of Problem 740, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $\mathfrak{m}$ be an infinite cardinal and $G$ be a graph
with chromatic number $\mathfrak{m}$. Let $r\geq 1$. Must $G$ contain a subgraph
of chromatic number $\mathfrak{m}$ which does not contain any odd cycle of
length $\leq r$?

**Status.** No.
[[problems/graph_coloring/E0740/claims/2026_12_07_chen|Ying Chen's Lean proof]]
uses Johan Land's sequence tree. For some graph $G$ of infinite chromatic
number and some $r\ge1$, every subgraph of $G$ with the same chromatic
number contains an odd cycle of length at most $r$.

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
Land's own repository includes a separate Lean development. Eriksson's
[[../library/graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/obstruction|separate development]]
states the negative answer for a graph on relations.

## Current assessment

Chen's theorem leaves both $\mathfrak m$ and $r$ unspecified. The cutoff
must be at least three, since for $r<3$ the whole graph works. At $r=3$
the question asks for a triangle-free subgraph of the same chromatic
number. A counterexample at a larger cutoff need not answer that case.

[[problems/graph_coloring/E0740/claims/2026_09_06_land|Land]]
claims a counterexample in ZFC at $r=3$. His graph on $2^{\aleph_0}$
injective sequences would have chromatic number $\aleph_1$ while every
triangle-free subgraph would be countably colorable. Chen adapts Land's
construction by allowing all injective sequences of natural numbers of
countable ordinal length. Two sequences are adjacent when one is a proper
initial segment of the other.

[[problems/graph_coloring/E0740/claims/2026_12_14_eriksson|Lluis Eriksson]]
claims the same obstruction in ZFC at an unspecified uncountable
chromatic number. His argument uses maximal partial functions. In both
constructions the proposed coloring uses an earlier neighbor in the
chosen subgraph. Equal colors on an edge would force a triangle there.

The earlier result of
[[problems/graph_coloring/E0740/claims/1988_09_01_komjath_shelah|Komjáth and Shelah]]
([[../library/set_theory/komjath_1988_forcing_constructions_uncountably_chromatic_graphs/_index|card]])
concerns relative consistency. In a model of ZFC with CH there is a graph
of chromatic number $\aleph_1$ on $\omega_1$ all of whose triangle-free
subgraphs are countably colorable. In another model, with
$2^{\aleph_0}=\aleph_2$, there is such a graph even when the subgraphs
are only required to omit $K(\omega+1)$. In both models the statement
fails at $\mathfrak m=\aleph_1$ for every $r\ge3$, since avoiding those
odd cycles entails avoiding triangles. Thus ZFC, if consistent, does
not prove the statement. The forcing argument alone leaves disprovability
in ZFC undecided. Komjáth's 2025 survey of the Erdős–Hajnal problem list
([[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|card]])
records the $r=3$ conjecture as its Problem 45(A), consistently false at
$\aleph_1$ by this result.

[[problems/graph_coloring/E0740/claims/1977_06_01_rodl|Rödl's theorem]] (Proc.
Amer. Math. Soc. 64 (1977)) says a finite graph of large enough chromatic number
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

[[problems/graph_coloring/E0740/claims/2026_09_07_steiner|Steiner's revised preprint]]
(arXiv:2608.02522v2, 7 September 2026) states the countable case for all
$r$ as its Corollary 1.4, by the same deduction as the August post.

The related question in erdosproblems.com's
[[problems/set_theory/E1175/_index|Problem 1175]] asks the weaker form in which
the host graph may have a larger chromatic number than the triangle-free
subgraph. Chen's theorem does not settle that question.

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
