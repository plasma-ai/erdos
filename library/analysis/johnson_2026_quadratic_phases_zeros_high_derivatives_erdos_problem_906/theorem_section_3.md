---
name: analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/theorem_section_3
title: "Section 3, Theorem: growth of functions with cofinite derivative zeros"
desc: |
  Claims that an eventual upper bound r H(r) for the log maximum modulus
  is possible exactly when H tends to infinity.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

For any $H:[1,\infty)\to(0,\infty)$,
[[analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/_index|Johnson]]
(Zenodo 25123477, Section 3, Theorem, p. 3) claims the following equivalence.
There exists a transcendental entire $f$ such that each fixed open disk
meets the zero set of every sufficiently high derivative and

$$
\log\max_{|z|=r}|f(z)|\le rH(r)
$$

for all sufficiently large $r$ if and only if $H(r)\to\infty$. The
function $H$ need not be monotone.

**Read status.** Claims checked against the print on p. 3. Proof steps on
pp. 3–4 were read without verifying them.

## Proof pointer

For sufficiency Section 3 uses the infima of $H$ on tails to choose the
successive weights in the
[[analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/section_2|series of Section 2]].
For necessity it selects large Taylor coefficients of the derivatives
and estimates the remaining terms by Cauchy's inequalities. Bounded
$\log M_f(r)/r$ along arbitrarily large radii would give a fixed disk
missed by arbitrarily high derivatives.

**Bears on.** [[../wiki/problems/analysis/E0906/_index|Problem 906]],
with an additional restriction on growth.
