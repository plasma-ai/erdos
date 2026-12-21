---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i
title: erdos_883.parts.i, odd cycles for all orders
desc: |
  Hamilton's Lean development states the odd-cycle assertion at every
  order, using four ranges of the parameter.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/hamilton_2026_erdos883_lean/_index|Hamilton]],
version 1.0.0,
[Main.lean, lines 28–51](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Main.lean#L28-L51).

**Statement.** The file states that for every natural number $n$ and every
$A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$,
the coprime graph induced on $A$ has a simple cycle of length $L$ for
each odd $3\le L\le\lfloor n/3\rfloor+1$.

**Proof pointer.** The declaration invokes `erdos_883_part_i`, which
splits the range at $255$, $5000$ and $10^9$. Hamilton credits the
[[extremal_graph_theory/jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs/theorem_1_1|ordered matching construction of Jentges]]
and describes separate arithmetic estimates for this formalization.

**Read status.** Claims checked against the declaration, the coprime graph
and cycle definitions and the final case split. No proof verification was
made here.

**Bears on.** Both wordings of the first question in
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
