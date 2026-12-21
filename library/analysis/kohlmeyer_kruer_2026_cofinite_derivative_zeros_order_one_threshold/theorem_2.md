---
name: analysis/kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold/theorem_2
title: "Theorem 2: order one suffices for cofinite derivative zeros"
desc: |
  States that a transcendental entire function can meet the density condition
  with log maximum modulus of order at most r log r log log r, but cannot
  have finite exponential type.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

**Theorem 2.** Kohlmeyer and Kruer claim that there exists a transcendental
entire $f$ such that every nonempty open $U\subseteq\mathbb C$ contains a
zero of $f^{(n)}$ for every $n\ge N_U$, and

$$
\log\max_{|z|=r}|f(z)|=O(r\log r\log\log r)\qquad(r\to\infty).
$$

They state that $f$ has order one and infinite exponential type, and that
no transcendental entire function with this zero property satisfies
$|f(z)|\le C e^{T|z|}$ on the plane for any finite $C,T>0$.

**Source.**
[[analysis/kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold/_index|Kohlmeyer and Kruer]],
Hexagon 2611.00759v1, (C) on p. 1 and Theorem 2 on p. 2.

**Read status.** Claims checked against pp. 1–2. The construction and
selected proof steps were read without verifying the proof.

## Proof pointer

Sections 3–5 use independent coefficients uniform on the closed unit disk
multiplied at index $j$ by $(\prod_{i=1}^j W_i)/j!$, where
$W_i=\log(i+e^e)\log\log(i+e^e)$. An inverse moment estimate and the mean
value property on zero-free disks give summable probabilities of missing
a fixed disk. Borel–Cantelli then applies on a countable basis. For the
obstruction, Section 2 compares the growth forced on successive derivative
maxima by zeros in a small disk with Cauchy's estimates.

**Bears on.** [[../wiki/problems/analysis/E0906/_index|Problem 906]].
Every infinite increasing sequence reaches the threshold for each $U$.
