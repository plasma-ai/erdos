---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i
title: erdos_883.parts.i, odd cycles for all orders
desc: |
  Hamilton proves that above the triangle threshold, the coprime graph
  contains a simple cycle of each odd length from $3$ through $n/3+1$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:33:25Z
---

***

**Source.**
[[extremal_graph_theory/hamilton_2026_erdos883_lean/_index|Hamilton]],
version 1.0.0,
[`Erdos883.erdos_883.parts.i`](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Main.lean#L28-L51)
with the
[graph and cycle definitions](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Defs.lean#L18-L32).

**Statement.** For every natural number $n$ and every
$A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$,
the coprime graph induced on $A$ has a simple cycle of length $L$ for
each odd $3\le L\le\lfloor n/3\rfloor+1$. Edges join distinct coprime
integers. The cycles may have chords and may share vertices. No length
is required for $n<6$.

**Proof pointer.** Hamilton adapts the
[[extremal_graph_theory/jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs/theorem_1_1|ordered matching construction of Jentges]]
for $L=2k+1$ with $1\le k\le\lfloor n/6\rfloor$. Choose $k+1$ distinct
odd elements of $A$ with coprime endpoints. Order the interior vertices
by decreasing weight. For each gap list available common neighbors in
$A$ outside the chosen vertices.

The
[matching lemma](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/OrderedHall.lean#L100-L120)
requires at most $j$ lists of size at most $j$ for each $0\le j<k$.
Thus any $j+1$ lists have at least $j+1$ elements in their union.
Hall's theorem gives distinct representatives. Insert one in each gap
and close the cycle with the edge between the endpoints.

The proof of `erdos_883_part_i` combines four estimates for these list
sizes. Up to $255$ Hamilton checks exact ranks. From $256$ to $5000$
he uses Bonferroni weights and a discrepancy bound for the primes
$3,5,7,11,13$. For $5000<n\le10^9$ he uses divisor counts and moment
bounds. Beyond $10^9$ he combines an adjusted product bound with
higher moments. The finite checks run inside the Lean kernel.

**Read status.** Proof verified on 22 December 2026 by
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/grade|graded statement review]].
The
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/report|review]]
checks simplicity and the exact length bounds. The replay does not
check Jentges's separate certificate archive.

**Bears on.** Both wordings of the first question in
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
