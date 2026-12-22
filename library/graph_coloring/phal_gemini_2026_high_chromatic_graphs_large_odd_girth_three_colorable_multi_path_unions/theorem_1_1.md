---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1
title: Theorem 1.1 on induced subgraphs spanned by paths
desc: |
  The claimed construction prescribes the chromatic number and a lower
  bound on odd girth while keeping every union of up to $t$ paths
  $3$-colorable.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.**
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/_index|Phal and Gemini]],
Theorem 1.1, p. 3.

**Statement.** For integers $N\ge3$, $t\ge1$ and $g\ge3$, the authors
claim an explicit finite connected simple graph $G$ with $\chi(G)=N$ and
no odd closed walk of length at most $g$. Its clique number is two.
For any $0\le m\le t$ and simple paths $P_1,\ldots,P_m$, possibly
overlapping, $G[\bigcup_i V(P_i)]$ is $3$-colorable. Each simple cycle
also spans a $3$-colorable graph, with equality on some odd cycle.

**Proof pointer.** Section 5 takes a component of chromatic number $N$
from the recursive construction of section 4. The positions assigned to
its vertices on a sphere control odd walks. On a union of paths a
two-coloring of a selected subset extends to a three-coloring of the
union. Deleting one cycle edge gives a path on the same vertex set.

**Read status.** Claims checked. The statement and the deduction from the
construction were read on 20 December 2026. The two Lean statements
checked for Corollary 1.2 do not cover this construction. In particular,
control of odd cycles alone would allow $K_4$, where a four-cycle
spans a graph needing four colors.

**Bears on.** The paper uses the case $t=1$ to deduce
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|Corollary 1.2]]
for [[../wiki/problems/graph_coloring/E0640/_index|Problem 640]].
