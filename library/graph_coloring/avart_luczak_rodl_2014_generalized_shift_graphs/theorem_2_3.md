---
name: graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/theorem_2_3
title: Theorem 2.3(i) for triples
desc: |
  The graph of type $112122$ on the triples of an infinite cardinal has
  order and chromatic number equal to that cardinal.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/_index|Avart, Łuczak and Rödl]],
Theorem 2.3(i), p. 177, specialized to $k=3$, with $\delta_3$ on p. 174.

**Statement.** For any infinite cardinal $\kappa$, let $D_3$ have as vertices
the increasing triples of ordinals below $\kappa$. Two are adjacent when,
in one order, their coordinates satisfy
$a_1<a_2<b_1<a_3<b_2<b_3$. Then $|V(D_3)|=\chi(D_3)=\kappa$.

**Proof pointer.** The authors invoke Theorem 2.1. For regular $\kappa$,
including $\aleph_1$, the argument on pp. 176–177 finds a monochromatic
family in which successive coordinates can be chosen cofinally, then
chooses two triples in the required order.

**Textual note.** Part (ii) displays $|V(D_k)|$ in a bound on a finite
subgraph $G$. The proof counts the points used by $G$ and bounds their
number by $k|V(G)|$. For triples the explicit finite estimate in
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8|Lemma 3.8]]
suffices without using that display.

**Read status.** Claims checked. The triple case and the proof discussion
were read on 20 December 2026. The proof was not independently verified.

**Bears on.** Taking $\kappa=\aleph_1$ supplies both cardinal requirements
of [[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
