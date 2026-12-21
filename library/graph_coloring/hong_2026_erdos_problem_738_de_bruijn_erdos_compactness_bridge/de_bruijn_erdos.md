---
name: graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos
title: Erdos738.deBruijnErdos
desc: |
  The development states that a fixed finite color bound for all finite
  induced subgraphs suffices to color the entire graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/_index|Hong's development]],
`Erdos738Bridge.lean`, `Erdos738.deBruijnErdos`, registered version 1.

**Statement.** Let $G$ be a simple graph and $c$ a natural number. If
$G[S]$ is $c$-colorable for every finite vertex set $S$, then $G$ is
$c$-colorable.

**Proof pointer.** For $c>0$ the Lean argument takes the compact product
of finite discrete color spaces indexed by the vertices. Each edge gives
a closed constraint on the color assignments. A finite set of constraints
involves only finitely many vertices. For $c=0$ the hypothesis on
singletons forces the vertex set to be empty.

**Read status.** Claims checked. The declaration and its argument were
read on 20 December 2026 without a build or independent verification.

**Bears on.** The theorem transfers the finite bound to the whole graph in
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|the argument]]
for [[../wiki/problems/graph_coloring/E0738/_index|Problem 738]].
