---
name: factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/lemma_2
title: Dai's Lemma 2
desc: |
  One congruence on the end of a block of individual central binomial
  divisibilities is claimed to suffice for factorial divisibility.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/_index|Dai]],
first draft, p. 2, Lemma 2.

**Statement.** Let $A,k,n$ be positive integers, $x=n+k$, $F=(2k+1)!$
and $M=AF\prod_{p\le2k}p$, the product over primes. Suppose
$m\mid\binom{2m}{m}$ for $n<m\le x$ and $M\mid x+1$. Then
$A(x!)^2\mid(2n)!$.

**Proof pointer.** Equation (4) uses the individual divisibility at
$m=n+i$ to treat a prime $p>2k$ dividing $m$ but not $A$. For the remaining
primes the proof uses $(x+1)\mid\binom{2x}{x}$ and reduces the product
$(2x)!/(2n)!$ modulo $x+1$.

**Read status.** Claims checked against the statement and proof steps on
p. 2 on 2026-12-20. No independent verification was made.

**Bears on.** [[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]]
through
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1|Theorem 1]].
