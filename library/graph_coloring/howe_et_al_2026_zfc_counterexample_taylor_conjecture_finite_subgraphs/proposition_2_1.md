---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1
title: Proposition 2.1 on colorings of graphs with the same finite constraints
desc: |
  Finite colorings excluding short monochromatic odd walks would bound the
  chromatic number of every graph with the prescribed finite subgraphs by
  the continuum.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Hexagon 2611.00746v1, Proposition 2.1, pp. 1–2.

**Statement.** Suppose that for every integer $j\ge0$ the vertices of
$G$ can be colored from a finite nonempty set so that no odd closed walk
of length at most $2j+3$ is monochromatic. The authors state that if every
finite subgraph of $H$ embeds in $G$ by an injective edge-preserving map,
then $\chi(H)\le 2^{\aleph_0}$.

**Proof pointer.** For fixed $j$ the authors transfer the coloring
constraints to $H$ by compactness. The sequence of colors assigned to
each vertex partitions $H$ into at most continuum many classes with no
odd closed walk. A further two colors within each class suffice.

**Read status.** Claims checked. The statement and proof on pp. 1–2 were
read on 20 December 2026 without independent verification.

**Bears on.** This supplies the upper bound in
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|Theorem 1.1]]
for [[../wiki/problems/graph_coloring/E0736/_index|Problem 736]].
