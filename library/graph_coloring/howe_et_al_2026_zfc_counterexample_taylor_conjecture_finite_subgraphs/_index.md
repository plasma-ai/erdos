---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs
title: A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a graph of chromatic number
  $\aleph_1$ such that every graph whose finite subgraphs occur in it
  has chromatic number at most the continuum.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs

[[graph_coloring/_index|..]]

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|proposition_2_1]]: Finite colorings excluding short monochromatic odd walks would bound the
chromatic number of every graph with the prescribed finite subgraphs by
the continuum.

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|theorem_1_1]]: The authors claim that some graph of chromatic number $\aleph_1$ excludes
a finite subgraph of every graph of chromatic number above $2^{\aleph_0}$.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs*,
[Hexagon 2611.00746v1](https://hexagonmath.org/abs/2611.00746v1), 20
November 2026.
The manuscript is dated 10 November. The authors linked their
[paper](https://github.com/Ghuffy1/erdos736-jsp/blob/9a07b93bc7466a489650c3951e0642689c5d8bc5/paper/erdos736.pdf)
and
[Lean development](https://github.com/Ghuffy1/erdos736-jsp/blob/9a07b93bc7466a489650c3951e0642689c5d8bc5/Erdos736.lean)
in [a prize submission](https://github.com/TheJustinSunPrize/awards/pull/5561)
on 11 November. The theorem locators below refer to the Hexagon edition.

**License.** The Hexagon record and `LICENSE-PAPER` in the
[repository](https://github.com/Ghuffy1/erdos736-jsp) give CC BY 4.0 for the
paper.
`LICENSE` gives MIT for the development (read 20 December 2026).
No file of this source is held.

**Digest.** The authors combine a graph built from hereditarily countable
data with a
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|compactness argument]]
for finite colorings. Their
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|Theorem 1.1]]
would refute [[../wiki/problems/graph_coloring/E0736/_index|Problem 736]] in
ZFC.

**Read status.** Claims checked. The statements, the compactness argument,
the final deduction and the Lean conclusions were read on 20 December 2026.
The proof was not verified and the development was not built.
