---
name: factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_8
title: "Theorem 8 on the logarithmic width deficit"
desc: |
  With abc at exponent two, Kearney claims $n-(1+o(1))\log_2 n\le f(n)\le n-2$.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:22:02Z
---

***

## Statement

For the minimum width $f(n)$ of a product of at least two distinct
positive integers equal to $n!$, as $n\to\infty$,
$$
n-(1+o(1))\log_2 n\le f(n)\le n-2.
$$
The proof uses the constant form of abc at exponent two.

**Source.** [[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|Kearney]], revision of 14 December 2026,
p. 6, Theorem 8. The same bound appears on p. 6 of the first edition.

**Read status.** Claims checked. The statement and proof structure were read
in the PDF. No independent verification of the argument was made.

## Proof pointer

The upper bound uses $2\cdots n$. The lower bound applies the gap
inequality to two factors with small radicals and counts prime powers
in the omitted integers. The final estimate uses the binary digit sum
formula for the exponent of $2$ in $(n-f(n))!$.

## Dependencies

The constant form of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's abc theorem]], an unrefereed input.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]] for the upper bound on the gap.
