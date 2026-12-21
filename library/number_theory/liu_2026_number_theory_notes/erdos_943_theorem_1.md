---
name: number_theory/liu_2026_number_theory_notes/erdos_943_theorem_1
title: "JSP-000784, Theorem 1: exceptional representations"
desc: |
  Liu claims a uniform bound on representations of $N$ as a sum of two
  powerful integers for which the product of the squarefree parts away
  from $N$ exceeds $N^\delta$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, *A pointwise bound for sums of two powerful numbers*,
[JSP-000784, version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/0e04ff68b4b7857485c1eb0e4cf837f4778b5969/JSP-000784.md),
Theorem 1 in [[number_theory/liu_2026_number_theory_notes/_index|Liu's notes]].
The note is dated 13 December 2026 and the
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5774)
12 December UTC. The note itself states no license.

For positive integers $a,N$ let $q_N(a)$ be the product of the primes
$p\nmid N$ for which $v_p(a)$ is odd. For every $\delta>0$, Liu claims
that among ordered pairs of positive powerful integers $a+b=N$ at most
$O_\delta(1)$ have $q_N(a)q_N(b)>N^\delta$, uniformly in $N$.

## Proof pointer

Section 1 applies Theorem A of OpenAI's unrefereed *Vojta's conjecture
and strong Bombieri–Lang* to tuples of fractions $a/N$ on a product of
projective lines marked at $0,1,\infty$. The truncated count charges each
prime dividing $N$ just once. Away from $N$, odd positive valuations
are at least three. The claimed saving of $(\delta/2)\log N$ in each
coordinate forces the Cartesian power of the set of exceptional fractions
into a fixed proper closed set for large $N$. Polynomial interpolation
then bounds the size of the set of fractions. This is the exceptional
case of [[number_theory/liu_2026_number_theory_notes/erdos_943|Corollary 2]]
on [[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

**Read status.** Claims checked. The theorem, the definitions and Section 1
were read on 2026-12-20. The height inequality and its application were
not independently verified.
