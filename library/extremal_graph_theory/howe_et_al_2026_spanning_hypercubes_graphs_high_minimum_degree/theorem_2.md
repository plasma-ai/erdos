---
name: extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2
title: Theorem 2, two permutations for a dense relation
desc: |
  The authors claim that a dense relation on binary words admits two
  permutations covering all pairs at Hamming distance at most one.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/_index|Howe et al.]],
Theorem 2, p. 2.

**Statement.** Let $n\ge10^{130}$ be an integer and $W=\{0,1\}^n$. Suppose
that each row and each column of $R\subseteq W\times W$ lacks at most
$10^{-250}2^n$ entries. The authors claim that there are permutations $f,g$
of $W$ with $(f(x),g(y))\in R$ whenever $x,y\in W$ differ in at most one
coordinate.

**Proof pointer.** Section 3 sets up tests for Hall's condition on the sets
of columns common to all the images under $f$ of each closed radius-one
ball. The argument uses shared samples to constrain $f$ and a switching
estimate to bound probabilities for disjoint balls. Matching the columns
then gives $g$.

**Read status.** Claims checked on p. 2. The proof outline on pp. 1–2 was
read, without verification of the estimates.

**Bears on.** The large-dimension step of
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1]]
for [[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]].
