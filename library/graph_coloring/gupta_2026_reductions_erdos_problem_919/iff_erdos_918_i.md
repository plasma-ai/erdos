---
name: graph_coloring/gupta_2026_reductions_erdos_problem_919/iff_erdos_918_i
title: The equivalence with Problem 918(i)
desc: |
  Gupta claims that for chromatic number $\aleph_2$ the smaller-order-type
  condition and the smaller-cardinality condition give equivalent existence
  statements.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/_index|Gupta]],
`Solution.lean`, lines 855–861, `Erdos919.erdos_919.variants.iff_erdos_918_i`.

**Statement.** Gupta claims that a graph of chromatic number $\aleph_2$ on
$\omega_2^2$ with countably colorable induced subgraphs on every set of order
type below $\omega_2^2$ exists if and only if there is a graph of size and
chromatic number $\aleph_2$ with countably colorable induced subgraphs on
every set of size $\aleph_1$.

**Proof pointer.** The forward direction uses the order type of a set of
size $\aleph_1$. For the converse, label the given graph $H$ by $\omega_2$.
For $\xi<\xi'$, put an edge between $(\xi,\eta)$ and $(\xi',\eta')$ if and
only if $\xi$ and $\xi'$ are adjacent in $H$ and $\eta\ge\xi'$. Order the
pairs lexicographically. In `bigGraph_smallType` the rows in which a set of
smaller type is unbounded have bounded indices. The chromatic lower bound
uses `bigGraph_lower`.

**Read status.** Claims checked. The statement and selected construction
steps were read, without checking the proof.
