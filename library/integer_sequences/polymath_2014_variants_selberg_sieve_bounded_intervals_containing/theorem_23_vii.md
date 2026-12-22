---
name: integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/theorem_23_vii
title: Theorem 23(vii) on the sieve quotient in dimension 54
desc: |
  D. H. J. Polymath gives the strict lower bound $M_{54}>4.00238$
  for the variational quotient on the standard simplex.
created: 2026-12-22T07:07:59Z
updated: 2026-12-22T07:07:59Z
---

***

**Source.** D. H. J. Polymath,
[[integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/_index|Variants of the Selberg sieve, and bounded intervals containing many primes]],
*Research in the Mathematical Sciences* **1** (2014), article 12,
[DOI 10.1186/s40687-014-0012-7](https://doi.org/10.1186/s40687-014-0012-7).
The journal edition gives the definitions in (31)–(33) and
Theorem 23(vii) on p. 14. The corresponding label in
[arXiv:1407.4897v4](https://arxiv.org/abs/1407.4897v4) is
Theorem 3.9(vii), with the heading on p. 13 and the bound on p. 14.

**Read depth.** Claims checked. The definitions and bound were
checked against the journal page on 22 December 2026. The arXiv
locator is a cross-reference only. The proof and numerical
calculation were not verified here.

## Statement

For $k\ge2$ let $\mathcal R_k$ be the part of $[0,\infty)^k$ where
$\sum_i t_i\le1$. Take nonzero real $G\in L^2([0,\infty)^k)$
supported on $\mathcal R_k$ up to null sets. Put

$$
I(G)=\int G(t)^2\,dt,\qquad
J_i(G)=\int \left(\int_0^\infty G(t)\,dt_i\right)^2 dt_{\ne i},
\qquad
M_k=\sup_G\frac{\sum_{i=1}^kJ_i(G)}{I(G)}.
$$

The outer integrals range over all nonnegative values of the
remaining coordinates. Theorem 23(vii) gives $M_{54}>4.00238$.

## Proof pointer

The section on small and medium dimensions describes a finite
calculation. On p. 60 the authors explain the choice of basis
and the use of a rational vector to check the quotient in (125).
The bound itself has no distribution hypothesis. The conditional
implication in Theorem 22 is separate.

## Bears on

- The reconstruction of the third answer to
  [[../wiki/problems/arithmetic_functions/E0456/_index|Problem 456]]
  uses the strict bound to choose a function with quotient
  above $4.002$. The reconstruction supplies the smooth
  approximation and a separate factor in a new coordinate.
  The positive margin uses $0.2499\cdot4.002>1$.
