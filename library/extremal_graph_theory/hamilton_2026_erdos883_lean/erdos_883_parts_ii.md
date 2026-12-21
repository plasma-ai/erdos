---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii
title: erdos_883.parts.ii, complete tripartite graphs for fixed part sizes
desc: |
  Hamilton's Lean development states the fixed-size tripartite conclusion
  above the coprime graph triangle threshold.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/hamilton_2026_erdos883_lean/_index|Hamilton]],
version 1.0.0,
[Main.lean, lines 54–60](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Main.lean#L54-L60).

**Statement.** The file states that for each integer $\ell\ge1$ and all
sufficiently large $n$ depending on $\ell$, if $A\subseteq\{1,\ldots,n\}$ has
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$, then its
coprime graph contains $K(1,\ell,\ell)$ as a subgraph.

**Proof pointer.** The declaration invokes `erdos_883_part_ii` from
`Part2.lean`. The argument uses moment estimates and a minimum-degree
version of the Kővári–Sós–Turán counting argument to find two sets
of size $\ell$ joined by all cross edges.

**Read status.** Claims checked in the main declaration. The outline and
the initial counting lemma were read. The proof was not verified.

**Bears on.** The second question in
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
The quantitative growth of $\ell$ in
[[extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_1|Sárközy's Theorem 1]]
is outside this statement.
