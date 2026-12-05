---
name: extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3
title: "Theorem 4.3 (p. 294): every chordal graph on n vertices has cp at most (1 - c)n^2/4"
desc: |
  Erdős, Ordman and Zalcstein's theorem that for some absolute c > 0 the edges
  of every chordal graph on n vertices can be partitioned into at most
  (1 - c)n^2/4 cliques, a slight improvement on the n^2/4 that holds for all
  graphs.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 4.3, stated on p. 294 and proved on pp. 295--296, of
P. Erdős, E. T. Ordman and Y. Zalcstein, *Clique partitions of chordal graphs*,
Combin. Probab. Comput. 2 (1993), 409--415, read in its 1997 reprint; the
edition read is identified on the
[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/_index|source card]].

## Statement

Setting (pp. 291--292). Graphs are finite and simple. A clique partition of
$G$ is a set of cliques of $G$ containing each edge exactly once, and
$\operatorname{cp}(G)$ is the least size of one. $G$ is chordal when no set of
more than three vertices induces a cycle.

**Theorem 4.3** (p. 294, quoted). "There is a constant $c>0$ such that if $G$
is a chordal graph with $n$ vertices, $G$ may be partitioned into no more than
$(1-c)n^2/4$ cliques."

In the corpus's words: $\operatorname{cp}(G)\le(1/4-c/4)n^2$ for every
chordal $G$ on $n$ vertices, with one absolute $c>0$. Every graph has
$\operatorname{cp}\le n^2/4$, the bound $K_{n/2,n/2}$ attains (p. 291), so the
theorem shows that chordality lowers the quadratic coefficient, though not to
the $1/6$ of the lower-bound example. The paper gives no value of $c$ in the
theorem; after the proof it says (p. 296): "A somewhat more careful
calculation suggests that letting $c=1/400$ will easily suffice for $n\geq5$".

**Read depth.** Claims checked: the statement and the definitions were read on
the page images (pp. 291 and 294), and the remark on $c=1/400$ on the page
image of p. 296. The proof (pp. 295--296) was read in the scan's OCR text
layer for its structure only and not checked step by step. Nothing here is
independently reviewed.

## Proof pointer

Let the largest clique $A$ have $(1+a)n/2$ vertices and let $C$ be the graph
induced by the other vertices (pp. 295--296). If $a^2$ is not small,
Corollary 3.3 leaves so few edges outside $A$ that single edges cover them. If
$a$ is small and $C$ has many edges, Theorem 3.4 finds a large clique in $C$,
and $A$, that clique and single edges suffice. Otherwise $G$ is close to
$K_n-K_{(1-a)n/2}$, and the matching-and-triangle partition of Lemma 2.2
costs little more than $n^2/8$ cliques, with one extra clique per missing
edge.

## Dependencies

Lemma 2.2, Corollary 3.3 and Theorem 3.4 of the same paper, and through them
the chordal construction lemma of E. A. Bender, L. B. Richmond and
N. C. Wormald, *Almost all chordal graphs split*, J. Austral. Math. Soc. (A)
38 (1985), 214--221, as the paper cites it (Lemma 3.1, p. 293).

## Bears on

[[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]] asks
whether every chordal graph on $n$ vertices has a clique partition into
$n^2/6+O(n)$ cliques. Theorem 4.3 is the upper bound that erdosproblems.com
credits to the paper, $(1/4-\epsilon)n^2$; it falls short of the question's
coefficient $1/6$.
