---
name: ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_number_le_sqrt_power
title: Erdos1183.unionRamseyNumber_le_sqrt_power
desc: |
  Star Fleet Math claims $F(n)\le n^{\lfloor\sqrt n\rfloor+1}$ for
  $n\ge121$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/snyder_2026_erdos_problem_1183/_index|Star Fleet Math]],
`check_answer/Canonical.lean`, theorem `unionRamseyNumber_le_sqrt_power`.

**Statement.** For each $n\ge121$ some two-coloring of the power set
of an $n$-set has no monochromatic union-closed family larger than
$n^{\lfloor\sqrt n\rfloor+1}$. The logarithm of this bound is $o(n)$,
giving the claimed subexponential upper bound.

**Proof pointer.** The proof applies `firstMoment_sqrt` to the
bound by a sum of binomial coefficients and estimates that sum by the
displayed power. The final asymptotic target is
`unionRamsey_subexponential`.

**Read status.** Claims checked against the definitions and theorem.
The proof was sampled only. The Lean development was not built here.

**Bears on.** This estimates the union-closed parameter of
[[../wiki/problems/ramsey_theory/E1183/_index|Problem 1183]].
