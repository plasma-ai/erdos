---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices
desc: |
  Phal and Gemini claim that the maximum number of edges in an $n$-vertex
  graph with fewer chords than vertices on every cycle grows faster than
  $n$. The paper and Lean development use unbalanced bipartite graphs.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|theorem_1_1]]: Phal and Gemini claim that $f(n)/n$ tends to infinity, where $f(n)$
maximizes the number of edges subject to each cycle having fewer
chords than vertices.

[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2|theorem_1_2]]: Phal and Gemini claim bipartite graphs of arbitrarily high girth with
a large side of prescribed degree, distinct neighborhoods on that side
and fewer chords than vertices on each cycle.

***

Shubham Milind Phal and Gemini (Google DeepMind), *Dense High-Girth Graphs
Whose Cycles Have Strictly Fewer Chords Than Vertices*, 5 December 2026.
The
[paper](https://github.com/shubhamphal/erdos-642/blob/c5de51e822b34a7128a7620ee8d7655c32449dd3/paper/erdos_642.pdf)
and
[Lean development](https://github.com/shubhamphal/erdos-642/blob/c5de51e822b34a7128a7620ee8d7655c32449dd3/Erdos642.lean)
were read at the same revision.

**Digest.** The authors bound the number of edges induced by vertices
covered by a cycle or by disjoint paths. They use matchings to attach
smaller bipartite graphs, increasing the common degree on one side.
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2|Theorem 1.2]]
claims that this gives graphs of arbitrarily large girth and edge density
relative to the vertex count. The all-orders conclusion in
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|Theorem 1.1]]
would answer
[[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]]
in the negative.

**License.** The
[README](https://github.com/shubhamphal/erdos-642/tree/c5de51e822b34a7128a7620ee8d7655c32449dd3)
and `LICENSE` at this revision, read on 2026-12-20, specify Apache 2.0.
No file of this source is held.

**Read status.** Claims checked for Theorems 1.1 and 1.2 on p. 2 and the
Lean statement of the disproof. The proof overview and deductions at
the end of Section 5 were read for structure. No proof was verified or
Lean code built here.
