---
name: factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_3
title: "Theorem 3 on the deficit in factorial width"
desc: |
  Kearney claims $n-f(n)=O_\varepsilon(n^{1/2+\varepsilon})$ for each
  $\varepsilon>0$.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

***

## Statement

With $f(n)$ the minimum width in Theorem 1, for every $\varepsilon>0$,
$n-f(n)=O_\varepsilon(n^{1/2+\varepsilon})$ as $n\to\infty$. In
particular $f(n)\sim n$.

**Source.** [[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/_index|Kearney]], p. 2, Theorem 3.

**Read status.** Claims checked. The statement was checked against the original
PDF and the proof read for its structure. This result is outside the
Lean targets.

## Proof pointer

Apply abc to successive disjoint pairs of factors. Lemma 2 controls
the product of their radicals through a multinomial coefficient. This
bounds the number of factors from below. Counting powers of two in
their interval converts the count into a width bound.

## Dependencies

The constant form of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's abc theorem]], an unrefereed input.
The proof also uses Lemma 2 and the endpoint estimate in
[[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_1|Theorem 1]].

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]] for the leading asymptotic.
