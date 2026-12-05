---
name: extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_2
title: "Conjecture 2 (p. 294): no chordal graph needs more cliques than K_n minus K_{2n/3}"
desc: |
  Erdős, Ordman and Zalcstein's conjecture that no chordal, split or threshold
  graph on n vertices needs more cliques to partition its edges than
  K_n - K_{2n/3}, the exact form of their Conjecture 1.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Conjecture 2, p. 294, of P. Erdős, E. T. Ordman and Y. Zalcstein,
*Clique partitions of chordal graphs*, Combin. Probab. Comput. 2 (1993),
409--415, read in its 1997 reprint; the edition read is identified on the
[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/_index|source card]].

## Statement

Setting (pp. 291--292). $\operatorname{cp}(G)$ is the least number of cliques
of $G$ containing each edge of $G$ exactly once, and $K_n-K_m$ is an $m$-vertex
independent set joined completely to $K_{n-m}$.

**Conjecture 2** (p. 294, quoted). "No chordal, threshold, or split graph on
$n$ vertices requires more than $cp(K_n-K_{2n/3})$ cliques to partition it."

In the corpus's words: for every $n$ for which $K_n-K_{2n/3}$ is defined, its
clique partition number, $n^2/6+n/6$ when $6\mid n$ by
[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|Example 4.1]],
is the largest over chordal graphs on $n$ vertices. Just before it the paper
says that "Some very minor adjustments to $n^2/6+n/6$ may be needed because of
round-off error" and that it is "unclear how one would go about proving" this
conjecture (p. 294). It implies
[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|Conjecture 1]].

**Read depth.** Claims checked: the conjecture and the remarks before it were
read on the page image of p. 294. Nothing here is independently reviewed.

## Proof pointer

None: the conjecture is posed, not proved.

## Dependencies

None.

## Bears on

[[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]] asks only
for $n^2/6+O(n)$, the weaker Conjecture 1. Conjecture 2 is the exact version:
the 2026 claims recorded on the problem page that the largest clique partition
number of an $n$-vertex chordal graph is $\lfloor n(n+1)/6\rfloor$ for all
large $n$ bear on it.
