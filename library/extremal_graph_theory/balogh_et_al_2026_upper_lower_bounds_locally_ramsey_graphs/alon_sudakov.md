---
name: extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/alon_sudakov
title: LocallyRamsey.alon_sudakov
desc: |
  With natural logarithms the December formalization claims that the
  local Ramsey property fails even at the hundredth power.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/_index|Balogh, Bucić, Luo and Methuku]],
[December version](https://github.com/methuku-git-hub/locally-ramsey-lean/tree/8b73c26e8647dc9347a6f5165e4deb59e7c8128d),
`Consequences.lean`, lines 50--54.

**Statement.** For all sufficiently large integers $n$ and every simple
graph on $n$ vertices, the authors claim that some
$\lceil(\ln n)^{100}\rceil$ vertices contain no clique of size
$\lceil\ln n\rceil$ or no independent set of that size.

**Proof pointer.** `Power.alon_sudakov_of_lower` applies the estimate
derived from the
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|December lower bound]].
The file describes restricting the graph to $\lfloor\sqrt n\rfloor$
vertices. The base-two target there is at most $\lceil\ln n\rceil$.

**Read status.** Claims checked on 2026-12-20. Read the statement,
transfer description and final invocation. No replay here. The Palomar
v2 comparison does not include this declaration.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0805/_index|Problem 805]]. A subset
  of the bad set is still missing the same type of homogeneous set, so
  the claim excludes the cubic case with natural logarithms as well.
