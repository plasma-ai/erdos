---
name: problems/graph_coloring/E0075
title: Problem 75
desc: |
  A graph of order and chromatic number $\aleph_1$ has independent sets
  of size at least $n/(2\log_2(3n))$ in every subgraph on $n\ge2$ vertices.
  Existence with a fixed positive fraction is independent of ZFC if ZFC
  is consistent.
tags:
- Graph theory
- Chromatic number
parts:
- near_linear
- linear
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 75

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0075/claims/_index|claims/]]: The 3 claim pages of Problem 75, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Is there a graph of chromatic number $\aleph_1$ with $\aleph_1$
vertices such that for all $\epsilon>0$ if $n$ is sufficiently large and $H$ is
a subgraph on $n$ vertices then $H$ contains an independent set of size
$>n^{1-\epsilon}$?

What about an independent set of size $\gg n$?

**Status.** Solved. Avart, Łuczak and Rödl's graph answers the first
question affirmatively in ZFC. Davis's result shows that the linear
question is independent of ZFC if ZFC is consistent.

**Source.** [erdosproblems.com/75](https://www.erdosproblems.com/75), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #75,
https://www.erdosproblems.com/75.

**References.**

- [EHS82] Erdős, P. and Hajnal, A. and Szemerédi, E., On almost bipartite large
  chromatic graphs. Theory and practice of combinatorics (1982), 117-123.
- [Er95] Erdős, Paul, Some of my favourite problems in number theory,
  combinatorics, and geometry. Resenhas (1995), 165-186.
- [Er95d] Erdős, Paul, On some problems in combinatorial set theory. Publ. Inst.
  Math. (Beograd) (N.S.) 57(71) (1995), 61-65.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/75.lean).

## Current assessment

The erdosproblems.com formulation (page last edited 29 January 2026) asks for a
graph of chromatic number $\aleph_1$ on $\aleph_1$ vertices whose subgraphs on
$n$ vertices, for $n$ large, contain independent sets of size above
$n^{1-\epsilon}$ for every $\epsilon>0$, and then asks the same with $\gg n$ in
place of $n^{1-\epsilon}$. erdosproblems.com attributes the question to Erdős,
Hajnal and Szemerédi [EHS82] and records that Erdős's 1995 wording in [Er95]
omitted the $\aleph_1$-vertex condition by oversight, since [EHS82] already
gives such a construction; the paper *Semi-Autonomous Mathematics Discovery with
Gemini: A Case Study on the Erdős Problems* (arXiv:2601.22401, Appendix A)
reports that its agent Aletheia solved the problem as erdosproblems.com then
stated it, before experts found that wording not to be the intended one.

The
[[problems/graph_coloring/E0075/claims/2014_01_01_avart_luczak_rodl|2014 construction]]
uses increasing triples from $\omega_1$ and the order type $112122$.
Every $n$ triples use at most $3n$ ordinals, so the finite coloring bound
gives $\alpha(H)\ge n/(2\log_2(3n))$ for $n\ge2$. For each fixed
$\epsilon>0$ the ratio $2\log_2(3n)/n^\epsilon$ tends to zero. Hence
one graph works for every $\epsilon$, with the size threshold depending
only on $\epsilon$. The argument uses the explicit inequalities for
triples and only the upper bound in Lemma 3.8. The extra equality at
the end of its proof fails on 25 ground points.

[[problems/graph_coloring/E0075/claims/2026_04_12_chojecki|Chojecki's note]]
claims the same order of lower bound via a 2017 theorem of Avart, Kay,
Reiher and Rödl. Theorem 2 of [EHS82] gives an upper bound
$O(m\log\log m/\log m)$ for the minimum independence number on $m$ vertices
of the countable Specker graph. Thus this example fails the linear bound.

[[problems/graph_coloring/E0075/claims/2026_12_12_davis|Davis's theorem]]
uses a tree of countable sequences. In ZFC the graph has order
$2^{\aleph_0}$ and chromatic number $\aleph_1$, with independent sets
of size at least $(n+1)/3$ on each nonempty set of $n$ vertices. The
continuum hypothesis gives the required order. In the other direction
a countable support iteration of length $\omega_2$ from the generalized
continuum hypothesis preserves $\omega_1$ and $\omega_2$. In the
extension every graph on $\omega_1$ with a uniform positive independence
fraction on finite sets is countably colorable. Gödel's constructibility
theorem and set forcing give both consistency conclusions from consistency
of ZFC alone.

Plasma AI accepted both written arguments on 22 December 2026 after
[[problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/report|independent review]]
and a separate
[[problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/grade|grade]].
Chojecki's note was outside this review. The site record labels the
problem open. Other sources consulted include the
erdosproblems.com page and remarks, its discussion thread (three comments
of 12 April 2026), its proof-claims tab, Chojecki's note, the
[formal-conjectures statement file](https://github.com/google-deepmind/formal-conjectures/blob/83397bad317ac2cf180ffd418f791b8613d1a78f/FormalConjectures/ErdosProblems/75.lean)
(`erdos_75`, tagged research open, with no formal proof) and the Gemini
case-study paper. Erdős's prize offer in [Er95d] for a complete solution to all
problems of this type, with [[problems/graph_coloring/E0074/_index|Problem 74]]
as an example, is recorded by erdosproblems.com; the vertex-deletion relative is
[[problems/graph_coloring/E0750/_index|Problem 750]]. The library's card for the
original source is
[[../library/graph_coloring/erdos_1982_almost_bipartite_large_chromatic_graphs/_index|erdos_1982_almost_bipartite_large_chromatic_graphs]];
its proofs are not compiled.

## Scoped deduction

The [[research/finite_graph_coloring_obstructions/_index|explicit triple-pattern coloring]]
proves a finite bound $2\lceil\log_2(3n)\rceil$ and the resulting
independence lower bound. The general definition in Erdős–Hajnal–Szemerédi
has an inconsistent repeated index, leaving the identification with
their infinite graph uncertain. The accepted first answer uses Avart,
Łuczak and Rödl's explicit order on the triples and a direct proof of
uncountable chromatic number.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_75|davis_2026_solved_conjectures / erdos_75]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree|davis_2026_solved_conjectures / erdos_75_continuum_tree]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/_index|feng_2026_semi_autonomous_mathematics_discovery_gemini_case]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/theorem_14|feng_2026_semi_autonomous_mathematics_discovery_gemini_case / theorem_14]]
- [[../library/graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/_index|avart_luczak_rodl_2014_generalized_shift_graphs]]
- [[../library/graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8|avart_luczak_rodl_2014_generalized_shift_graphs / lemma_3_8]]
- [[../library/graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/theorem_2_3|avart_luczak_rodl_2014_generalized_shift_graphs / theorem_2_3]]
- [[../library/graph_coloring/chojecki_2026_note_n_1_epsilon_version_erdos/_index|chojecki_2026_note_n_1_epsilon_version_erdos]]
- [[../library/graph_coloring/chojecki_2026_note_n_1_epsilon_version_erdos/lemma_1|chojecki_2026_note_n_1_epsilon_version_erdos / lemma_1]]
- [[../library/graph_coloring/chojecki_2026_note_n_1_epsilon_version_erdos/theorem_1|chojecki_2026_note_n_1_epsilon_version_erdos / theorem_1]]
- [[../library/graph_coloring/erdos_1967_kromatikus_grafokrol_chromatic_graphs/_index|erdos_1967_kromatikus_grafokrol_chromatic_graphs]]
- [[../library/graph_coloring/erdos_1967_kromatikus_grafokrol_chromatic_graphs/theorem_p3|erdos_1967_kromatikus_grafokrol_chromatic_graphs / theorem_p3]]
- [[../library/graph_coloring/erdos_1982_almost_bipartite_large_chromatic_graphs/_index|erdos_1982_almost_bipartite_large_chromatic_graphs]]
- [[../library/graph_coloring/erdos_1982_almost_bipartite_large_chromatic_graphs/problem_2|erdos_1982_almost_bipartite_large_chromatic_graphs / problem_2]]
- [[../library/graph_coloring/erdos_1982_almost_bipartite_large_chromatic_graphs/theorem_2|erdos_1982_almost_bipartite_large_chromatic_graphs / theorem_2]]
- [[../library/graph_coloring/erdos_1995_problems_combinatorial_set_theory/_index|erdos_1995_problems_combinatorial_set_theory]]
- [[../library/graph_coloring/erdos_1995_problems_combinatorial_set_theory/section_3|erdos_1995_problems_combinatorial_set_theory / section_3]]

<!-- END problem library links -->
