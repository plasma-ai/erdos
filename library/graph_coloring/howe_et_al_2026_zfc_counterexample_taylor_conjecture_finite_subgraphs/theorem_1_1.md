---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1
title: Theorem 1.1 on Taylor's conjecture at aleph one
desc: |
  Some graph of chromatic number $\aleph_1$ omits at least one finite
  subgraph of each graph of chromatic number above $2^{\aleph_0}$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.**
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/_index|Howe, Huffman, Kohlmeyer and Kruer]],
[Hexagon 2611.00746v1](https://hexagonmath.org/pdf/2611.00746v1),
Theorem 1.1, p. 1, display (1.2) and its consequence. The
[repository edition](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/paper/erdos736.pdf)
has the same theorem on p. 1.

**Statement.** There is a simple undirected graph $G$ of chromatic number
$\aleph_1$ such that every graph $H$ whose finite subgraphs occur in $G$
satisfies $\chi(H)\le2^{\aleph_0}$. A copy is an injection on vertices
that preserves edges. It need not preserve nonedges. No such $H$ can
have chromatic number $(2^{\aleph_0})^+$.

**Proof pointer.** The vertices carry hereditarily countable data.
Their ranks give a proper coloring by countable ordinals. For any
proposed coloring by natural numbers, the countable closures of Section 5
yield a vertex of some color $k$ whose chosen predecessor at label $k$
has the same color. The two are adjacent. Thus $\chi(G)=\aleph_1$
(Proposition 6.1, p. 6).

By Lemma 4.1 each edge layer is a forest, and layers with labels at
least $j$ together contain no odd closed walk of length at most $2j+3$.
Combining binary colorings of the first $j$ forests gives the finite
coloring in (4.6). A monochromatic walk uses only the remaining layers.
The final deduction on p. 6 applies
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|Proposition 2.1]]
to transfer these constraints to $H$ by compactness. Vertices with the
same sequence of colors induce a bipartite graph. Refining each sequence
class by two colors gives the continuum bound.

**Formalization.**
[`Erdos736.full_solution`](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/Erdos736.lean#L1884-L1890)
uses `ActualHost.small_chromaticCardinal` for the exact chromatic number
and applies `finiteAge_chromatic_bound` to the graph's finite colorings.
[`Erdos736.erdos_736`](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/Erdos736.lean#L1899-L1907)
negates the universal assertion using `ContainsCopy`. The proof uses
[the successor of the continuum](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/Erdos736.lean#L1768-L1777).

In the first statement `FiniteAgeIncluded H G` tests the restrictions
of $H$ to finite vertex sets. Each restriction occurs in $H$, and every
finite copy in $H$ factors through such a restriction. This gives the
ordinary subgraph test in both directions. The infimum defining
`chromaticCardinal` is attained since coloring vertices by themselves
works and the possible palette sizes are well ordered. Both statements
use one arbitrary universe for the graphs and cardinals. The same $G$
works for all $H$ in that universe. Neither statement requires the
witness to persist in larger universes.

**Read status.** Proof verified for both Lean targets on 22 December
2026 by
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/replay_receipt|kernel replay]]
and
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/grade|graded statement review]].
The paper works in ZFC. The
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/report|review]]
covers the graph statements only. It does not certify formal derivability
in ZFC, the written proof or Proposition 2.1 as a separate result.

**Bears on.** Choosing $m=(2^{\aleph_0})^+$ gives a negative answer to
[[../wiki/problems/graph_coloring/E0736/_index|Problem 736]].
