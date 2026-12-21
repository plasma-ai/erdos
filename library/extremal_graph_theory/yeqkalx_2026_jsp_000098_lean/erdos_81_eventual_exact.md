---
name: extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_eventual_exact
title: JSP000098.erdos_81_eventual_exact
desc: |
  The formalization claims that the maximum clique partition number
  of an $n$-vertex chordal graph equals $\lfloor n(n+1)/6\rfloor$ for
  all sufficiently large $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/_index|yeqkalx]],
`JSP000098/Main.lean`, line 88.

**Statement.** There exists a natural $N$ such that for every $n\ge N$,
all chordal graphs $G$ on $\mathrm{Fin}\,n$ satisfy
$\operatorname{cp}(G)\le\lfloor n(n+1)/6\rfloor$, and at least one such
graph attains equality.

**Proof pointer.** `erdos_81_eventual_upper` uses stability near complete
split graphs and a transfer from fractional to integral packings away
from them. The witness is the complete-split graph used in
[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_lower|erdos_81_lower]].

**Read status.** Claims checked against the declaration and case split
on 2026-12-20. No build or replay here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. The exact
  maximum is claimed only for sufficiently large orders.
