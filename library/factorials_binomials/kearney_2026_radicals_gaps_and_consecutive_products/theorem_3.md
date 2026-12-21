---
name: factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_3
title: "Theorem 3 on powerful neighbors"
desc: |
  Kearney claims that the powerful part of each fixed nonzero shift of $x$ is
  $x^{o(1)}$ when $\operatorname{rad}(x)=x^{o(1)}$.
created: 2026-12-20T03:22:02Z
updated: 2026-12-20T03:22:02Z
---

***

## Statement

Let $x$ tend to infinity through positive integers satisfying
$\operatorname{rad}(x)=x^{o(1)}$. For each fixed nonzero integer $h$,
the largest powerful divisor of $x+h$ is $x^{o(1)}$. Moreover, for
each $\varepsilon>0$, for all sufficiently large such $x$, the distance
to any distinct powerful positive integer is $\gg_\varepsilon
x^{1/2-\varepsilon}$. In particular each of $2^n\pm1$ and $n!\pm1$
is powerful for only finitely many $n$.

**Source.** [[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|Kearney]],
14 December revision, p. 2, Theorem 3 and the application below it.

**Read status.** Claims checked. The printed statements and the structure
of the arguments were read in the paper. No proof was independently
verified here.

## Proof pointer

Apply the gap inequality of Lemma 1 to $x,x+h$ to bound the radical
of $x+h$ from below. For a powerful $y$ the bound
$\operatorname{rad}(y)\le\sqrt{y}$ gives the separation estimate.
Powers of two have radical two, and $\operatorname{rad}(n!)\le4^n$
suffices for factorials.

## Dependencies

Lemma 1 uses the constant form of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's abc theorem]].

## Bears on

- [[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]] for all four sequences.
