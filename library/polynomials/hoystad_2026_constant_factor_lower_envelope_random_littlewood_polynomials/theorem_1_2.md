---
name: polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2
title: Theorem 1.2 on small deviations of a finite Gaussian sum
desc: |
  Høystad claims an error of order $L^2$ in the logarithm of the
  probability that a finite Gaussian Laplace sum stays below $e^{-L}$
  in absolute value.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.**
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/_index|Høystad]],
v1.1.0, `paper/erdos524_theta1.pdf`, (1) on p. 2 and Theorem 1.2,
(3) on p. 3.

**Statement.** Let $g_1,\ldots,g_n$ be independent standard normal
variables and $G_n(s)=n^{-1/2}\sum_{k=1}^n g_k e^{-ks/n}$. The author
claims that there exist $K,C_0>0$ and $L_0\ge2$ such that for all real
$L\ge L_0$ and all integers $n\ge C_0 L^6 e^{4L}$,

$$
-\frac{2L^3}{3\pi^2}-K L^2
\le\log\mathbb P\left(\sup_{s\ge0}|G_n(s)|\le e^{-L}\right)
\le-\frac{2L^3}{3\pi^2}+K L^2.
$$

For the upper bound alone the paper gives $K=4+\pi/\sqrt2$,
$L_0=\max(2,\pi/\sqrt2)$ and $n\ge e^{4L}$.

**Proof pointer.** Sections 2–4 use a discrete Cauchy determinant
estimate, sample the process at a grid of quantiles for the upper bound
and compare two independent copies for the lower bound.

**Read status.** Claims checked. The process and bounds were checked
against the print and the outline was read. The proof was not verified.
The
[[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/evidence/verify/statement_fidelity/grade|graded statement review]]
finds that none of the nine registered targets states either this
two-sided estimate or the separate upper bound.

## Bears on

- [[../wiki/problems/polynomials/E0524/_index|Problem 524]] enters in
  [[polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1|Theorem 1.1]],
  which uses this estimate to fix the lower scale up to a constant.
