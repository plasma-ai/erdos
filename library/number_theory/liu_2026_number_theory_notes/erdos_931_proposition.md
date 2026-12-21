---
name: number_theory/liu_2026_number_theory_notes/erdos_931_proposition
title: Liu's proposition on equal-degree polynomials
desc: |
  Liu claims that two complex polynomials of equal degree and ordered
  leading coefficients must be affinely related if the preimages of two
  integer intervals differ by at most one point.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Proposition.** Peilin Liu,
[Power separation for disjoint blocks with equal prime divisors](https://github.com/peilinliu66-dev/number-theory-notes/blob/91db66fdde17e974c5cecf371941b7efee8b918a/Erdos-931-power-separation.md),
version 1, 13 December 2026, Section 2. The note and
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
show no license for this work as read on 2026-12-20.

Take nonconstant $f,g\in\mathbb C[t]$ of equal degree with the leading
coefficient of $g$ divided by that of $f$ real and at least one. Let
$V,H$ be intervals of consecutive integers with respective sizes
$k\ge\ell\ge3$. If the sets $f^{-1}(V)$ and $g^{-1}(H)$ differ by at most
one point in total, ignoring multiplicity, Liu claims $g=af+b$ for
constants $a,b$. This addresses the one-pole case of
[[number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|power separation]]
for [[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]].

**Proof pointer.** Section 2 averages polynomials in one function over the
fibers of the other, counting roots with multiplicity. The first moment
bounds the width between matched levels. The argument then considers
the case of equal interval lengths.

**Read status.** Claims checked. The proposition and the start of its
argument were read on 2026-12-20. The proof was not verified.
