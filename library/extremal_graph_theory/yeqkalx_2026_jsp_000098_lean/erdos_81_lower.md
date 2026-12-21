---
name: extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_lower
title: JSP000098.erdos_81_lower
desc: |
  The Lean theorem claims a chordal graph requiring at least
  $\lfloor n(n+1)/6\rfloor$ cliques for each $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/_index|yeqkalx]],
`JSP000098/LowerBound.lean`, line 1061.

**Statement.** For every natural $n$ there is a chordal graph on
$\mathrm{Fin}\,n$ such that every partition of its edges into cliques has
at least $\lfloor n(n+1)/6\rfloor$ parts and at least $n^2/6-1/3$ parts.

**Proof pointer.** `exists_chordal_cp_eq_extremalCp` supplies a
complete-split graph attaining the integer bound. The second estimate
uses the fact that $n(n+1)$ leaves remainder $0$ or $2$ modulo six.

**Read status.** Claims checked on 2026-12-20. Read the statement and
the deduction from the construction. No build or replay here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]].
  The leading
  coefficient in the proposed upper bound would be sharp.
