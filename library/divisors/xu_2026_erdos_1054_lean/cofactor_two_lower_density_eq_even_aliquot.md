---
name: divisors/xu_2026_erdos_1054_lean/cofactor_two_lower_density_eq_even_aliquot
title: Erdos1054.Palomar.cofactor_two_lower_density_eq_even_aliquot
desc: |
  Xu proves that aliquot sums of even inputs and even aliquot values
  have the same lower densities and the same upper densities.
created: 2026-12-22T03:14:38Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** [[divisors/xu_2026_erdos_1054_lean/_index|Linmiao Xu]],
`erdos-1054/Challenge.lean`, Section 4, and `erdos-1054/Solution.lean`,
lines 297–317, in `Erdos1054.Palomar`.

**Statement.** Write $s(m)$ for the sum of the proper positive divisors
of $m$ and set

$$
U=\{s(2d):d\ge1\},\qquad V=\{s(m):m\ge1,\ s(m)\text{ even}\}.
$$

Then $\underline d(U)=\underline d(V)$ and
$\overline d(U)=\overline d(V)$. The latter equality is
`cofactor_two_upper_density_eq_even_aliquot`. These densities count
distinct values through $X$ with no bound on $m$ or $d$. Existence
of either natural density would give both, with equal values.

**Proof pointer.** `erdos-1054/Proofs/AliquotEquivalence1054.lean`
bounds the counts of both $U\setminus V$ and $V\setminus U$ through
$X$ by $o(X)$ using parity of divisor sums. The sets differ, since
$s(2)=1$ belongs to $U$ alone and $s(1)=0$ to $V$ alone.

**Read status.** Proof verified for both density equalities by
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the distinction between even inputs and even outputs.

**Bears on.** [[../wiki/problems/divisors/E1054/_index|Problem 1054]].
For $m=2d$, the prefix ending at $d$ consists of all proper divisors,
so its sum belongs to $U$.
