---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices
desc: |
  Phal and Gemini prove that the maximum number of edges in an $n$-vertex
  graph with fewer chords than vertices on every cycle grows faster than
  $n$. The paper and Lean development use unbalanced bipartite graphs.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

# extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 642.

[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|theorem_1_1]]: Phal and Gemini prove that $f(n)/n$ tends to infinity, where $f(n)$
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
were read at the same revision. The paper and `formalization.yaml`
list both authors. The latter credits Gemini with constructing the
proof, formalizing it in Lean and preparing the paper.

**Digest.** The authors bound the number of edges induced by vertices
covered by a cycle or by disjoint paths. They use matchings to attach
smaller bipartite graphs, increasing the common degree on one side.
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2|Theorem 1.2]]
claims that this gives graphs of arbitrarily large girth and edge density
relative to the vertex count. The limit in
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|Theorem 1.1]]
answers
[[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]]
in the negative. For each fixed $D>0$ the maximum exceeds $Dn$ at
every sufficiently large order $n$.

**License.** The
[README](https://github.com/shubhamphal/erdos-642/tree/c5de51e822b34a7128a7620ee8d7655c32449dd3)
and `LICENSE` at this revision, read on 2026-12-20, specify Apache 2.0.
The [archive](evidence/assets/erdos_642_formalization.tar.gz) holds
the complete tree of
[shubhamphal/erdos-642](https://github.com/shubhamphal/erdos-642)
at `c5de51e822b34a7128a7620ee8d7655c32449dd3`, including the paper.
The [replay script](evidence/util/replay.sh) fetches the dependencies
and checks the development offline on Lean `v4.35.0-rc2`.

**Read status.** Proof verified in Lean for Theorem 1.1. The
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover `Erdos642.not_erdos_642` and
`Erdos642.tendsto_maxEdges_div_atTop`. The written statements of
Theorems 1.1 and 1.2 were checked on p. 2. The proof overview and
deductions at the end of Section 5 were read for structure. The
separate construction of Theorem 1.2 lies outside the two checks.
