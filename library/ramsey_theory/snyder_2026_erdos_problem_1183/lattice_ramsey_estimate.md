---
name: ramsey_theory/snyder_2026_erdos_problem_1183/lattice_ramsey_estimate
title: Erdos1183.latticeRamsey_estimate
desc: |
  Star Fleet Math claims a linear lower bound and a quadratic upper
  bound on the guaranteed size of a monochromatic sublattice.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/snyder_2026_erdos_problem_1183/_index|Star Fleet Math]],
`check_answer/Canonical.lean`, theorem `latticeRamsey_estimate`.

**Statement.** For each nonnegative integer $n$, let $f(n)$ be the
largest guaranteed size of a monochromatic family closed under unions and
intersections in a two-coloring of all subsets of an $n$-set. The claim is

$$
\left\lfloor\frac{n+2}{2}\right\rfloor\le f(n)\le n^2+n+1.
$$

**Proof pointer.** The lower bound uses a chain. The upper bound
at line 4226 applies `exists_coloring_bounding_latticeFamilies` to
the defining maximum.

**Read status.** Claims checked against the definitions and theorem.
The proof was sampled only. The Lean development was not built here.

**Bears on.** This estimates the sublattice parameter of
[[../wiki/problems/ramsey_theory/E1183/_index|Problem 1183]].
