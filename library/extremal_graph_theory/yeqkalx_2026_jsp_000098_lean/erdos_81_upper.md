---
name: extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_upper
title: JSP000098.erdos_81_upper
desc: |
  The all-orders Lean theorem claims an edge partition into at most
  $n^2/6+Cn$ cliques for an absolute real $C$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/_index|yeqkalx]],
`JSP000098/Main.lean`, line 99.

**Statement.** There exists $C\in\mathbb R$ such that for every natural
number $n$ and every chordal graph $G$ on $\mathrm{Fin}\,n$, some finite
family of cliques covers each edge exactly once and has cardinality at
most $n^2/6+Cn$.

**Proof pointer.** The proof takes $C=N+1$ for the threshold of the
eventual upper bound used in
[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_eventual_exact|erdos_81_eventual_exact]].
For $n<N$ it bounds the minimum partition size by the edge count, at most
$n^2$.

**Read status.** Claims checked. Read the definitions, statement and
deduction on 2026-12-20. The eventual bound was not verified here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]].
  The theorem
  takes no unproved result as a hypothesis.
