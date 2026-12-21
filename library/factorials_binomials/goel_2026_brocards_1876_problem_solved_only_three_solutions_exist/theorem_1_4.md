---
name: factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_4
title: "Theorem 1.4(3): simple prime factors of neighbors of powers"
desc: |
  Goel claims a positive lower bound for the logarithm of the product
  of the simple prime factors of $a^n\pm1$ for $a\ge2$ and $n\ge1000$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|Goel, version 1.11]],
Theorem 1.4(3), also stated as Corollary 3.3. Write $P(m)$ for the
product of the primes dividing $m$ exactly once. For all integers
$a\ge2$ and $n\ge1000$, the paper claims, for either sign,

$$
\log P(a^n\pm1)\ge\frac{49}{240}n\log a-\frac{191}{2}>0.
$$

In particular $a=2$ gives the exponential case of
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

The proof of Corollary 3.3 applies the gap inequality of Proposition 3.2
to $X=a^n$ and $A=\pm1$. Here $\log X\ge1000\log2>600$ and every prime
dividing $X$ occurs at least twelve times, so the weight $T_X$ vanishes.
The paper divides by $Q=1-\sqrt{5/8}$ and uses $Q>40/191$.

**Read status.** Claims checked. Theorem 1.4(3) and Corollary 3.3 with
its proof were read in the
[version 1.11 TeX source](https://github.com/david44hello/paper_brocard-factorial-powers/blob/v1.11/paper/paper_167_v1.11.tex)
on 2026-12-20. The proof of the gap inequality was not checked.
