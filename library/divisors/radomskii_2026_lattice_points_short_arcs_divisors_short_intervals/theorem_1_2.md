---
name: divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2
title: Theorem 1.2
desc: |
  Radomskii claims a bound depending only on $\epsilon>0$ on the number
  of divisors of $m$ in $[x,x+xm^{-\epsilon}]$ for every $x\ge1$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/_index|Radomskii]],
version 1, p. 4, Theorem 1.2, (1.7), with the definition on p. 3.

**Statement.** For every real $\epsilon>0$ Radomskii claims a constant
$C(\epsilon)>0$ such that for every positive integer $m$ and every real
$x\ge1$, at most $C(\epsilon)$ positive divisors of $m$ belong to
$[x,x+xm^{-\epsilon}]$.

**Proof pointer.** Section 4, pp. 10–11. Divide by the least divisor
in the interval and discard the ratio one. For each remaining reduced
ratio $a/b$, both $a$ and $b$ divide $m$ and $a-b\le am^{-\epsilon}$.
The proof takes $r=\lfloor4/\epsilon\rfloor+1$ such ratios, allowing
repetitions. Off a fixed polynomial zero set, the joint radical estimate
of Proposition 1.1, drawn from OpenAI's `jointRadicalBound`, would bound
$\log m$ in terms of $\epsilon$. For larger $m$, Lemma 2.1 bounds the
number of ratios by the maximum individual degree of that polynomial.

**Read status.** Claims checked. The statement and Section 4 argument
for Theorem 1.2 were read on 2026-12-20. No proof verification.

**Bears on.**
[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|The square-root case]]
would give [[../wiki/problems/divisors/E0886/_index|Problem 886]] and,
at a fixed exponent, [[../wiki/problems/divisors/E0887/_index|Problem 887]].
