---
name: extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1
title: "Conjecture 1 (p. 294): cp of a chordal graph exceeds n^2/6 by at most a linear term"
desc: |
  Erdős, Ordman and Zalcstein's conjecture that the clique partition number of
  a chordal, split or threshold graph on n vertices is at most n^2/6 plus a
  term linear in n, the question of Erdős Problem 81.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Conjecture 1, p. 294, with Example 4.1, p. 294, of P. Erdős,
E. T. Ordman and Y. Zalcstein, *Clique partitions of chordal graphs*, Combin.
Probab. Comput. 2 (1993), 409--415, read in its 1997 reprint; the edition read
is identified on the
[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/_index|source card]].

## Statement

Setting (pp. 291--292). $\operatorname{cp}(G)$ is the least number of cliques
of $G$ containing each edge of $G$ exactly once. $K_n-K_m$ is $K_n$ with the
edges among $m$ of its vertices deleted, that is, an $m$-vertex independent set
joined completely to $K_{n-m}$; it is a threshold graph, hence split and
chordal.

**Conjecture 1** (p. 294, quoted). "The clique partition number of a chordal
graph, split graph, or threshold graph on $n$ vertices cannot exceed $n^2/6$
(except by a term linear in $n$)."

In the corpus's words: there is an absolute $C$ with
$\operatorname{cp}(G)\le n^2/6+Cn$ for every chordal graph $G$ on $n$
vertices; the split and threshold cases follow, since those graphs are
chordal. The paper states it after Example 4.1 (p. 294), credited to Erdős,
Faudree and Ordman (1988): $K_n-K_{2n/3}$ "requires $n^2/6+n/6$ cliques to
partition it", so the coefficient $1/6$ cannot be lowered. The paper adds that
it does not know whether $\operatorname{cp}$ can significantly exceed $n^2/6$
even for split or threshold graphs (p. 294).

**Read depth.** Claims checked: the conjecture, Example 4.1 and the
surrounding remarks were read on the page image of p. 294. Nothing here is
independently reviewed.

## Proof pointer

None: the conjecture is posed, not proved. The paper proves only the upper
bound $(1-c)n^2/4$ of
[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3|Theorem 4.3]].

## Dependencies

Example 4.1 rests on P. Erdős, R. Faudree and E. Ordman, *Clique coverings
and clique partitions*, Discrete Mathematics 72 (1988), 93--101, as the paper
cites it (its reference [7], p. 297).

## Bears on

[[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]] is this
conjecture as erdosproblems.com words it: can the edges of every chordal graph
on $n$ vertices be partitioned into $n^2/6+O(n)$ cliques?
