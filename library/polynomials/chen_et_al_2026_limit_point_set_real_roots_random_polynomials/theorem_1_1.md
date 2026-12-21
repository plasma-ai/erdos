---
name: polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_1
title: Theorem 1.1 on the lower limit of the real root count
desc: |
  With a finite moment of order greater than two, the preprint claims
  almost sure lower limit $1/\pi$ and upper limit at least $2/\pi$ for
  the number of distinct real roots divided by $\log n$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/_index|Chen et al.]],
arXiv:2611.16157v2, (1.1), Theorem 1.1 and (1.3), pp. 1–3.

## Statement

Let $P_n(x)=\sum_{j=0}^n\xi_jx^j$ for one sequence of independent,
identically distributed real variables of mean zero and variance one with
$\mathbb E|\xi_0|^{2+\delta}<\infty$ for some $\delta>0$. Let $N_n$ count
distinct real roots of $P_n$ and $E_n$ count those with $|x|>1$, taking both
counts to be zero for the zero polynomial. The authors claim that almost
surely

$$
\liminf_n\frac{E_n}{\log n}=0,\qquad
\liminf_n\frac{N_n}{\log n}=\frac1\pi,\qquad
\limsup_n\frac{N_n}{\log n}\ge\frac2\pi.
$$

**Proof pointer.** In Section 4 (proof beginning on p. 42), recurrence of a
reflected walk built from pairs of coefficients supplies degrees at which
Abel summation excludes exterior roots. The authors use
[[polynomials/do_2024_strong_law_large_numbers_real_roots/theorem_1_1|Do's strong law]]
for the remaining roots and the limit along dyadic degrees for the upper
limit bound.

**Read status.** Claims checked. The hypotheses, conclusions, proof outline
and opening of the proof were read. The proof was not verified.

## Bears on

- [[../wiki/problems/polynomials/E0521/_index|Problem 521]] takes uniform
  signs, for which the two limits in the theorem would preclude the
  proposed almost sure convergence.
