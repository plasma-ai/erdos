---
name: graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_iff
title: A cardinality criterion for the second question
desc: |
  Gupta claims a reduction of the $\aleph_1$ question to uncountable
  chromatic number on $\aleph_2$ vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/_index|Gupta]],
`Solution.lean`, lines 866–872, `Erdos919.erdos_919.variants.aleph_1_iff`.

**Statement.** Gupta claims that the following existence statements are
equivalent.

- A graph on $\omega_2^2$ has chromatic number $\aleph_1$, and every induced
  subgraph on a set of smaller order type is countably colorable.
- A graph on $\aleph_2$ vertices has uncountable chromatic number, and every
  induced subgraph on $\aleph_1$ vertices is countably colorable.

**Proof pointer.** In `erdos919_aleph1_iff` the reverse direction takes the
tensor product with the complete graph on $\omega_1$. Projection onto its
second coordinate gives an $\aleph_1$-coloring, while `tensorTop_lower`
rules out a countable coloring. Gupta then applies the row construction.

**Read status.** Claims checked. The equivalence and proof outline were
read, without checking the proof.
