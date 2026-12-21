---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1
title: Theorem 1 on the balanced coloring conjecture
desc: |
  For each integer $r\ge3$ the authors claim a set of $r+1$ vertices
  avoiding some color in every $r$-coloring on $r^2+1$ vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1, p. 1 of the 214-page manuscript, and
[Lean/Erdos617.lean, lines 30--52](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617.lean#L30-L52).

**Theorem 1.** Let $r\ge3$ be an integer, $|V|=r^2+1$ and
$\chi:\binom V2\to\{1,\ldots,r\}$ any map. The authors claim that some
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
independent set. For $r\ge19$ the authors use weighted graphs, recovering
weight after deleting a closed neighborhood by introducing vertices for
nonadjacent pairs. Section 59 (p. 214) assembles the ranges.

**Formalization.** `Erdos617.erdos_617` allows any finite vertex type
of the required cardinality with decidable equality. A coloring on
`Sym2 V` includes diagonal values, but the conclusion only tests distinct
vertices. Its nine cases start at $3,17,24,35,46,56,70,160,1000$.

**Read status.** Claims checked against the print and Lean statement on
2026-12-20. The outline, final assembly and Lean case split were read.
The individual bounds and formal proof were not verified here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0617/_index|Problem 617]].
  The missing
  color is allowed to depend on the coloring.
