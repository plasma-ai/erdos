---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1
title: Theorem 1 on the balanced coloring conjecture
desc: |
  For every integer $r\ge3$, each $r$-coloring of the edges of
  $K_{r^2+1}$ misses a color on some $r+1$ vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T06:06:37Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1, p. 1 of the 214-page manuscript, and
[Lean/Erdos617.lean, lines 30--52](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617.lean#L30-L52).

**Theorem 1.** Let $r\ge3$ be an integer, $|V|=r^2+1$ and
$\chi:\binom V2\to\{1,\ldots,r\}$ any map. Then some
$S\subseteq V$ of size $r+1$ and some $i\in\{1,\ldots,r\}$ satisfy
$\chi(e)\ne i$ for every $e\in\binom S2$.

**Proof pointer.** A counterexample would make the independence number
of each color graph at most $r$. In a sparsest color graph $G$, the other
colors would therefore force

$$
\binom{|X|}{2}-e(G[X])\ge (r-1)(|X|-r)
$$

for each $X\subseteq V$. Indeed, deleting one vertex per edge of any
other color leaves an independent set in that color. The proof outline
on pp. 1--2 combines such constraints with counts around a maximum
independent set. The manuscript uses counting and packing for $r\le18$
and weighted graphs for $r\ge19$. Section 59 (p. 214) assembles the
ranges.

**Formalization.** `Erdos617.erdos_617` allows any finite vertex type
of the required cardinality with decidable equality. A coloring on
`Sym2 V` includes diagonal values. The guard $u\ne v$ excludes them
from the conclusion, so ordinary edge colorings may be extended to
the diagonal arbitrarily. The color $k$ in `Fin r` corresponds to
$i=k+1$ and is fixed before testing any pair of vertices.

The [Lean proof guide](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Guide.md)
gives nine ranges starting at $3,17,24,35,46,56,70,160,1000$.
The graph estimates handle the cases through sixteen. In the
weighted reduction the proof deletes a closed neighborhood and
replaces some of its weight by vertices representing ordered pairs
of nonadjacent neighbors. To lift an independent set, keep the old
vertices and take each represented pair's first endpoint. The
[adjacency rule](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617/Replacement.lean#L24-L108)
allows one more vertex, the second endpoint of an earliest selected
pair, or the center of the deleted neighborhood if no pair was used.
This decreases the independence bound by one. Separate inequalities
control how much weight can be retained.

**Read status.** Proof verified for Theorem 1 in Lean. The
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.35.0-rc2` and
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover only `Erdos617.erdos_617`. The
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/report|review]]
establishes full equivalence to the theorem and the problem.
The manuscript remains at claims checked. The printed statement,
outline, final assembly and Lean case split were read on 20 December
2026. The written proof and ancillary computations were not verified.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0617/_index|Problem 617]].
  This proves the conjecture for every integer $r\ge3$.
