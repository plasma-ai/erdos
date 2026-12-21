---
name: divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/theorem_1
title: Theorem 1
desc: |
  The manuscript claims that every integer from 1 to n! can be represented
  by at most a constant times the ninth power of log n distinct divisors
  of n!, for every sufficiently large n.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/_index|Howe, Huffman, Kohlmeyer and Kruer]],
`paper/manuscript.md`, Section 1, Theorem 1. The Lean version is
`Erdos18c.ninthPowerBound` in `lean/Erdos18c/FinalBound.lean`, with the
bound defined in `Target.lean` in the same directory.

**Statement.** The authors claim absolute constants $C>0$ and $n_0$
such that whenever $n\ge n_0$ and $1\le R\le n!$, a set of at most
$C(\log n)^9$ distinct positive divisors of $n!$ sums to $R$. This is
the quantitative bound for the last question of
[[../wiki/problems/divisors/E0018/_index|Problem 18]].

**Proof pointer.** Sections 2–4 use shifts by powers of two, chosen with
probabilities proportional to the reciprocals of the shift lengths plus
one. The aim is to turn lower bounds on the entropy of the low bits into
support on more than half the residues modulo $2^k$. Two copies then
cover all residues. Sections 5–6 lift to exact sums, remove repetitions
by binary carrying and combine the sums in a factorial radix.

**Read status.** Claims checked on 2026-12-20 against the theorem and the
Lean bound. The proof was read for its structure only and was not verified.
