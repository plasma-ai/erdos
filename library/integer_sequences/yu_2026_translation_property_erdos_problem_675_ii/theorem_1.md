---
name: integer_sequences/yu_2026_translation_property_erdos_problem_675_ii/theorem_1
title: Theorem 1 on the translation property of a prime-generated set
desc: |
  Claims translation invariance on each initial interval for integers
  whose prime factors belong to a suitable half of the primes.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.**
[[integer_sequences/yu_2026_translation_property_erdos_problem_675_ii/_index|Yu, Theorem 1]],
`erdos675ii_independent.tex`, Section 1. There is a set $P$ of primes for
which both $P$ and its complement among the primes have counting function
asymptotic to $x/(2\log x)$. Let $A$ consist of all positive integers with
every prime factor in $P$, including $1$. For each $n$ there is a positive
integer $t$ such that $a\in A$ if and only if $a+t\in A$ for every
$1\le a\le n$.

**Proof pointer.** Put $M=n!\prod_{p\le Y}p$. Averaging over $t=Ms$,
$1\le s\le Y^2$, controls the primes dividing the cofactors $1+t/a$.
For each $n$ choose $Y$ large enough that these primes occupy at most a
$2^{-n}$ fraction of the primes up to every cutoff. The union of these
finite sets then has relative density zero. Adding it to the even-indexed
primes preserves their relative density. Since $a+t=a(1+t/a)$, membership
is preserved in both directions.

**Read status.** Claims checked on 2026-12-20 against the TeX definitions
and theorem, with the choice of shifts and the final deduction read. The
proof was not independently verified.
