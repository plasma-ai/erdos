---
name: graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_of_ch
title: The continuum hypothesis and the second question
desc: |
  Gupta claims that the continuum hypothesis suffices for a graph of
  chromatic number $\aleph_1$ on $\omega_2^2$ with all smaller types
  countably colorable.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/_index|Gupta]],
`Solution.lean`, lines 890–894, `Erdos919.erdos_919.variants.aleph_1_of_CH`.

**Statement.** Assuming $2^{\aleph_0}=\aleph_1$, Gupta claims there exists a
graph on $\omega_2^2$ of chromatic number $\aleph_1$ whose induced subgraph
on every vertex set of order type below $\omega_2^2$ is countably colorable.

**Proof pointer.** In `erdos919_aleph1_of_CH` Gupta uses the Erdős–Hajnal
shift graph on increasing pairs from $\omega_2$. A countable coloring
would inject $\omega_2$ into the power set of the naturals. The coordinates
in any $\aleph_1$-sized set of pairs can be encoded by binary sequences,
giving the local colorings. Gupta applies the
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_iff|cardinality criterion]].

**Read status.** Claims checked. The hypothesis, conclusion and shift graph
argument were read, without checking the proof.
