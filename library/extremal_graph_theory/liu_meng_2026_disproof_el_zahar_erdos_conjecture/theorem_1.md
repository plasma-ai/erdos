---
name: extremal_graph_theory/liu_meng_2026_disproof_el_zahar_erdos_conjecture/theorem_1
title: Theorem 1
desc: |
  For any $d\ge1$ and $g\ge4$, Liu and Meng claim a graph of chromatic
  number at least $d$ and girth at least $g$ in which each anticomplete
  pair has a side of chromatic number at most six.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/liu_meng_2026_disproof_el_zahar_erdos_conjecture/_index|Liu and Meng]],
arXiv:2611.24735v1, Theorem 1, p. 1.

**Statement.** For each pair of integers $d\ge1$, $g\ge4$ the authors
claim a finite simple graph $G$ with $\chi(G)\ge d$ and girth at least
$g$ such that any two disjoint sets inducing graphs of chromatic number
at least seven have an edge between them.

**Proof pointer.** Lemma 2 uses a cut in the order of the blocks to split
one side of an anticomplete pair into two three-colorable sets. Lemma 3
supplies the required conditions on random edges between blocks and
bounds the number of short cycles. On p. 4 the authors use $2d+2$
independent blocks of size $n$, bound the independence number by $2n$
and delete at most $\sqrt n$ vertices to remove cycles shorter than $g$.

**Read status.** Claims checked against p. 1. The block argument and
deduction on p. 4 were read for structure. The probability estimates
were not verified.

**Bears on.** Taking $g=4$ would give a triangle-free counterexample at
every proposed threshold for $t=3$, $c=7$ in
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]].
