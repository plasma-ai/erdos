---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1
title: Theorem 1.1 on Taylor's conjecture at aleph one
desc: |
  The authors claim that some graph of chromatic number $\aleph_1$ excludes
  a finite subgraph of every graph of chromatic number above $2^{\aleph_0}$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Hexagon 2611.00746v1, Theorem 1.1, p. 1, display (1.2).

**Statement.** In ZFC the authors claim a simple undirected graph $G$ with
$\chi(G)=\aleph_1$ such that every graph $H$ satisfies
$\chi(H)\le2^{\aleph_0}$ if every finite subgraph of $H$ embeds into $G$.
An embedding is injective and preserves edges. It need not preserve
nonedges.

**Proof pointer.** On p. 6 the authors apply Proposition 6.1 to their
construction, which uses a countable closure argument to rule out a
countable coloring. The finite colorings in (4.6) allow them to apply
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|Proposition 2.1]]
to bound $\chi(H)$. In `Erdos736.lean`, `Erdos736.full_solution` states
the bound and `Erdos736.erdos_736` states the negation of the question.

**Read status.** Claims checked. The theorem, final proof steps and
Lean conclusions were read on 20 December 2026. The construction was
not independently verified and the Lean proof was not built.

**Bears on.** Choosing $m=(2^{\aleph_0})^+$ gives a negative answer to
[[../wiki/problems/graph_coloring/E0736/_index|Problem 736]].
