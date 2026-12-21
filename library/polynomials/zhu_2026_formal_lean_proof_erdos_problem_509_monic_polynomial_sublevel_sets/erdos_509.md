---
name: polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/erdos_509
title: "erdos_509: a strict bound for polynomial sublevel sets"
desc: |
  States that for a monic polynomial of degree n at least one and any
  positive ε the closed sublevel set at ε^n has a cover by at most n
  closed disks of total radius strictly below 2ε.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

For every monic $f\in\mathbb C[z]$ of degree $n\ge1$ and every
$\varepsilon>0$,
[[polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/_index|Zhu]]
claims that there exist $k\le n$, $c_1,\ldots,c_k\in\mathbb C$ and
$r_1,\ldots,r_k>0$ with

$$
\sum_{i=1}^k r_i<2\varepsilon,\qquad
\{z:|f(z)|\le\varepsilon^n\}
\subseteq\bigcup_{i=1}^k\{z:|z-c_i|\le r_i\}.
$$

**Source.** `ErdosProblem509.erdos_509`, `Solution.lean`, v1.1.1,
from `Erdos509.polynomial_covering` in `Erdos509Proof/Closed509.lean`.

**Read status.** Claims checked against both declarations and the target
in `Challenge.lean`. The final deduction and proof outline were read
without verifying the imports or rebuilding the proof.

## Proof pointer

The proof in `Closed509.lean` applies `polynomialCovering_of_fiberSplit`.
The README describes an induction on connected pieces. A comparison
of energies on squares supplies estimates for the parts of a split via
finite products of distances. An auxiliary polynomial gives strictness.
The final declaration in `Solution.lean` expresses the pointwise cover
as containment in a union of closed balls.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]].
Taking $\varepsilon=1$ gives a sum strictly less than two.
