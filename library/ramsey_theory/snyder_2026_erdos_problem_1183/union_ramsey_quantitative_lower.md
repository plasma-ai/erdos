---
name: ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_quantitative_lower
title: Erdos1183.unionRamsey_quantitative_lower
desc: |
  Star Fleet Math claims $F(n)\ge n^k$ for every nonnegative integer $k$
  once $n\ge2^{2^{2^{k+16}}}$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/snyder_2026_erdos_problem_1183/_index|Star Fleet Math]],
`check_answer/Canonical.lean`, theorem `unionRamsey_quantitative_lower`.

**Statement.** For all nonnegative integers $k,n$ with
$n\ge2^{2^{2^{k+16}}}$, every two-coloring of the subsets of an $n$-set
admits a monochromatic union-closed family of size at least $n^k$.
For a fixed real $c$ take $k>c$ to get $F(n)>n^c$ eventually.

**Proof pointer.** The quantitative argument starting at line 3794
uses a cube of dimension $k+2$. The earlier cube argument selects many
cubes with a common top and combines them into a union-closed family.

**Read status.** Claims checked against the definitions and theorem.
The proof was sampled only. The Lean development was not built here.

**Bears on.** This estimates the union-closed parameter of
[[../wiki/problems/ramsey_theory/E1183/_index|Problem 1183]].
