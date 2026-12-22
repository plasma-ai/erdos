---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2
title: Theorem 1.2
desc: |
  Phal and Gemini claim bipartite graphs of arbitrarily high girth with
  a large side of prescribed degree, distinct neighborhoods on that side
  and fewer chords than vertices on each cycle.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.**
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/_index|Phal and Gemini]],
Theorem 1.2, p. 2.

**Statement.** Fix integers $r\ge3$, $R\ge2$, $g_0\ge0$ and $M_{\min}\ge0$.
The authors claim a finite simple bipartite graph with parts $A,B$ such
that $|A|\ge1$, $|B|\ge M_{\min}$ and $R|A|\le|B|$. Every vertex of $B$
has degree $r$, and no two vertices of $B$ have the same neighborhood.
Every cycle has length greater than $g_0$ and has fewer chords than
vertices.

**Proof pointer.** Sections 3–5 combine distance colorings and random
matchings with an inductive estimate on edges induced by a cycle or a
family of paths. The deduction at the end of Section 5 chooses the
local sparsity parameters to exclude cycles of length at most
$\max(g_0,4)$. Two equal neighborhoods in $B$ would give a four-cycle.

**Read status.** Claims checked against p. 2. The introduction and final
deduction were read for structure, without checking the written induction.
The Lean statements checked for
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|Theorem 1.1]]
give no conditions on bipartition sizes, degrees, neighborhoods or girth.

**Bears on.** With $r|B|$ edges, these graphs would give ratios of edges
to vertices at least $rR/(R+1)$ in
[[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]].
