---
name: arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/theorem_1
title: Zhou's Theorem 1
desc: |
  The claimed classification has exactly five solutions of
  $\sigma^*(n)=2n$ in positive integers.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/_index|Zhou]],
27 January English text, Section 1.2, Theorem 1.

**Statement.** Write $\sigma^*(n)=\prod_{p^e\parallel n}(1+p^e)$ for the
sum of unitary divisors. Zhou claims that the positive integers with
$\sigma^*(n)=2n$ are precisely $6,60,90,87360$ and

$$
2^{18}\cdot3\cdot5^4\cdot7\cdot11\cdot13\cdot19\cdot37
\cdot79\cdot109\cdot157\cdot313.
$$

**Proof pointer.** Section 2 excludes odd solutions and requires
$\sigma^*(m)/m=2^{b+1}/(2^b+1)$ for the odd part $m$ of $2^b m$.
Sections 4 and 5 handle $1\le b\le18$. Theorem 6.1 refers back to
Corollary 3.6 for the exclusion of every $b\ge19$. In Section 3, Step F
refers to Step H for the uniform exclusion. Step H derives extra congruences
when $2^b+1$ and $m/(2^b+1)$ share a prime. The concluding sentence asserts
incompatibility of the constraints without exhibiting the contradiction
for general $b$.

**Read status.** Claims checked against Theorem 1 and selected steps of the
argument on 2026-12-20. The exclusions have not been verified here.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E1052/_index|Problem 1052]].
The list implies finiteness.
