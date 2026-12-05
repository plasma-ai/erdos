---
name: extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2
title: "Corollary 1.2 (p. 2): every chordal graph has cp at most floor(n(n+1)/6) + O(1)"
desc: |
  Okechukwu's claimed corollary that every chordal graph on n vertices has
  clique partition number at most floor(n(n+1)/6) + O(1), with maximum exactly
  floor(n(n+1)/6) at all large n, attained only by complete-split graphs.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Corollary 1.2, p. 2, the case $s=0$ of Theorem 1.1, p. 2, of
O. Okechukwu, *Clique partitions and bounded simplicial defect*,
arXiv:2609.20871v1, 15 September 2026; the edition read is identified on the
[[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/_index|source card]].
The preprint is not refereed.

## Statement

Setting (pp. 1--2). $\operatorname{cp}(G)$ is the least number of cliques of
order at least two whose edge sets partition $E(G)$; $F_n=\lfloor
n(n+1)/6\rfloor$; $\vee$ is the join and $\overline{K}_m$ the edgeless graph
on $m$ vertices.

**Corollary 1.2** (p. 2), in the corpus's words. There is an absolute
constant $K$ such that every chordal graph $G$ on $n$ vertices has
$\operatorname{cp}(G)\le\lfloor n(n+1)/6\rfloor+K$. For all sufficiently large
$n$ the largest clique partition number of a chordal graph on $n$ vertices is
exactly $F_n$, and the graphs attaining it are exactly $K_k\vee\overline
K_{n-k}$ with $k$ a nearest integer to $(2n+1)/6$.

The constant and the threshold come from Theorem 1.1 with $s=0$ ($K_0$ and
$N_0$), and the paper gives no value for either. Since $F_n\le n^2/6+n/6$, the
first sentence gives $\operatorname{cp}(G)\le n^2/6+n/6+O(1)$, as the
abstract says, and so the bound $n^2/6+O(n)$ asked by Erdős, Ordman and
Zalcstein.

**Read status.** Claims checked: the statement, Theorem 1.1 and the
definitions were read on the page image of p. 2 and in the text layer of
pp. 1--2. No proof was read, and nothing here is checked or independently
reviewed; this is what the preprint claims.

## Proof pointer

Sections 3--5 (not read). The introduction (p. 2) says that a signed
fractional optimum is first localized at an actual clique, with the
Haxell--Rödl theorem in Yuster's fixed-family form used only for that step,
and that a separate construction, using Galvin's list edge-coloring theorem,
then gives an exact partition near the extremal configuration.

## Dependencies

As the paper cites them (p. 23): P. E. Haxell and V. Rödl, *Integer and
fractional packings in dense graphs*, Combinatorica 21 (2001), 13--38;
R. Yuster, *Integer and fractional packing of families of graphs*, Random
Structures Algorithms 26 (2005), 110--118; F. Galvin, *The list chromatic
index of a bipartite multigraph*, J. Combin. Theory Ser. B 63 (1995),
153--158; and Dirac's theorem on simplicial vertices of chordal graphs.

## Bears on

[[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]] asks
whether every chordal graph on $n$ vertices has a clique partition into
$n^2/6+O(n)$ cliques; the corollary claims the answer yes, with the linear term
$n/6$ that the complete-split graphs show to be necessary.
