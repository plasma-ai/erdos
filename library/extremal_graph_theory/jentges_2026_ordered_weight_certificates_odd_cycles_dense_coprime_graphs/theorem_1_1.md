---
name: extremal_graph_theory/jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs/theorem_1_1
title: Theorem 1.1, the odd-cycle assertion for every n
desc: |
  Jentges claims that exceeding the coprime graph triangle threshold forces
  every odd cycle of length at most $\lfloor n/3\rfloor+1$ for every $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs/_index|Jentges]],
version 1.1, Theorem 1.1, p. 1.

**Statement.** Jentges claims that for every integer $n\ge1$ and every
$A\subseteq\{1,\ldots,n\}$ satisfying

$$
|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor,
$$

the graph with vertex set $A$ and edges between distinct coprime elements
contains a simple $L$-cycle for each odd $3\le L\le\lfloor n/3\rfloor+1$.

**Proof pointer.** The construction orders odd vertices with coprime
endpoints and inserts distinct common neighbors between successive
vertices. An adjusted totient weight controls how many lists of possible
insertions can be short. Sections 2–4 develop the matching criterion and
its arithmetic application. Sections 5–6 and the appendices treat the
range $n\ge10^8$ by explicit bounds and smaller $n$ by arithmetic and
satisfiability certificates.

**Read status.** Claims checked on p. 1. The outline and the author's
account of verification were read. The certificate files were not checked.

**Bears on.** This would answer the first question in both wordings of
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
