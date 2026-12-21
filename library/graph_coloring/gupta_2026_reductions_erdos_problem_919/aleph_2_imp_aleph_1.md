---
name: graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_2_imp_aleph_1
title: Implication between the two existence statements
desc: |
  Gupta claims that a positive answer for $\aleph_2$ implies a positive
  answer for $\aleph_1$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/_index|Gupta]],
`Solution.lean`, lines 876–886,
`Erdos919.erdos_919.variants.aleph_2_imp_aleph_1`.

**Statement.** Consider graphs on $\omega_2^2$ whose induced subgraphs on
sets of smaller type are countably colorable. Gupta claims that if such a
graph has chromatic number $\aleph_2$, then there exists such a graph of
chromatic number $\aleph_1$.

**Proof pointer.** The first graph has size $\aleph_2$, has no countable
coloring, and its induced subgraphs on $\aleph_1$ vertices are countably
colorable. This meets the
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_iff|cardinality criterion]].

**Read status.** Claims checked. The implication and its reduction were
read, without checking the underlying equivalences.
