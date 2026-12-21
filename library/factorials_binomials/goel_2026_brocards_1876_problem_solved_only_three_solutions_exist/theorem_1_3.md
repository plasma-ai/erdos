---
name: factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_3
title: "Theorem 1.3(3): powerful neighbors of factorials"
desc: |
  Goel claims that each of $n!+1$ and $n!-1$ has a prime divisor of
  multiplicity one for every integer $n\ge9.3\times10^7$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|Goel, version 1.11]],
Theorem 1.3(3), first sentence. For either sign, if $n!\pm1$ is powerful,
then $n<9.3\times10^7$. This is the factorial case of
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

Let $P(m)$ be the product of the primes dividing $m$ exactly once.
In Section 2, Goel uses a twelfth root of $-\sigma/n!$, $\sigma=\pm1$,
in the spectral height inequality of OpenAI's Erdős–Mollin–Walsh
manuscript to bound the contribution of repeated primes. Proposition 2.4,
Lemma 2.5 and explicit bounds on Chebyshev's $\theta$ lead in part (2)
to the estimate, for $n\ge9.3\times10^7$,

$$
\log P(n!+\sigma)>
\frac{49}{240}n(\log n-1)-3.54114n-19.101>0.
$$

A powerful value would give $P(n!+\sigma)=1$.

**Read status.** Claims checked. The statement and the deduction from
part (2) were read in the
[version 1.11 TeX source](https://github.com/david44hello/paper_brocard-factorial-powers/blob/v1.11/paper/paper_167_v1.11.tex)
on 2026-12-20. The spectral input and proof were not verified here.
