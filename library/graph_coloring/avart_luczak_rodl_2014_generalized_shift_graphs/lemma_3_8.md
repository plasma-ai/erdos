---
name: graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8
title: Lemma 3.8 on finite triple graphs
desc: |
  The graph of type $112122$ on triples of an ordered set of $m\ge6$ points
  has chromatic number at most $2\log_2 m$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/_index|Avart, Łuczak and Rödl]],
Lemma 3.8, p. 180.

**Statement.** For an integer $m\ge6$, put an edge between increasing
triples of $[m]$ when, after interchanging them if necessary, their entries
satisfy $a_1<a_2<b_1<a_3<b_2<b_3$. This graph $G(m,\delta_3)$ satisfies
$\chi(G(m,\delta_3))\le2\log_2 m$.

**Proof pointer.** On doubling the ground set, reuse one coloring in
both halves. The triples meeting both halves take two further colors,
according to how many entries lie in the first half.

**Read status.** Claims checked. The statement and doubling argument were
read on 20 December 2026. The proof was not independently verified.

**Bears on.** The $n$ vertices in a finite subgraph of the graph in
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/theorem_2_3|Theorem 2.3(i)]]
use at most $3n$ points. For $n\ge2$ they therefore embed in the graph
on triples of $[3n]$. This gives the finite coloring for the first part
of [[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
