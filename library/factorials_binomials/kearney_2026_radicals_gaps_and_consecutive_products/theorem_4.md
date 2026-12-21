---
name: factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_4
title: "Theorem 4 on powerful parts in a block"
desc: |
  Kearney bounds both powerful-part products by $n^{2+\varepsilon}$ eventually
  and from below by a multiple of $n^2\log n$ infinitely often for $k\ge3$.
created: 2026-12-20T03:22:02Z
updated: 2026-12-20T03:22:02Z
---

***

## Statement

Let $B(m)$ be the largest powerful divisor of $m$. Put
$M_k(n)=\prod_{i=0}^{k-1}(n+i)$ and $P_k(n)=\prod_{i=0}^{k-1}B(n+i)$.
For fixed $k\ge1$ and each $\varepsilon>0$, Kearney claims that
$P_k(n)\le B(M_k(n))<n^{2+\varepsilon}$ for all sufficiently large $n$.
For $k\ge3$ he claims $B(M_k(n))/n^k\to0$ and
$P_k(n)\gg n^2\log n$ infinitely often.

**Source.** [[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|Kearney]],
Theorem 4 on p. 3 in both the 12 and 14 December editions. The
proof references below are to the revision.

**Read status.** Claims checked. The printed statements and the structure
of the arguments were read in the paper. No proof was independently
verified here.

## Proof pointer

Sections 2.1 and 2.2 use a polynomial with prescribed roots and two
critical values to bound the radical of $M_k(n)$ from below. The upper
bound gives the limit on taking $\varepsilon<k-2$. For the lower bound
Section 2.3 takes $x_j+y_j\sqrt8=(3+\sqrt8)^{3^j}$ and $n=x_j-1$.
Then $n(n+2)=8y_j^2$ is powerful and $3^{j+1}$ divides $n+1$. By
Proposition 6 the two powerful-part quantities for a triple differ by
a factor of at most two. Longer blocks contain the same triple.

## Dependencies

The upper bound uses [[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's abc theorem]]
through Lemma 1. The lower bound uses Veljjanoski's variant of the
Pell construction and does not require abc.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] for $P_k$.
- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] for $B(M_k)$.
