---
name: diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_2
title: Theorem 2 (Pairwise coprime local exceptions)
desc: |
  Cresswell claims infinitely many pairwise coprime integers that are
  representable modulo every positive integer but have no exact
  representation, for all pairs except $\{2,3\}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/_index|Cresswell's local and global preprint]],
Theorem 2 (p. 1), let $p,q>1$ be coprime integers with
$\{p,q\}\ne\{2,3\}$. Let $R$ be the set of sums of finite subsets of
$\{p^iq^j:i,j\ge0\}$ whose elements are pairwise nondividing. For
each positive integer $D$ there exists an infinite pairwise coprime
set $S$ of integers $n>1$ outside $R$ with $\gcd(n,pqD)=1$. For every
$n\in S$ and every fixed positive integer $m$, arbitrarily large
$t\in R$ satisfy $t\equiv n\pmod m$.

**Proof.** In the zero-density range the argument takes exceptions in a
progression through $1$ using the modulus of
[[diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_1|Theorem 1]].
For $(5,2),(9,2),(5,3),(7,2)$
and $(4,3)$, pp. 5–6 extend
[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/theorem_1|Kamegai's construction]].
They exclude sums $p^r+cq^s$ by splitting the exponent rows, using
$c=3,5,2,25,5$ respectively. Euler's theorem and an irrational rotation
allow the exponents to meet size and congruence conditions. At each step
the factors to avoid include the earlier choices.

**Read status.** Claims checked against p. 1. Selected proof steps on
pp. 4–6 were read, without independent proof verification.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  only asks for the coprime family. The congruence property is additional.
