---
name: factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/brocard_pairs
title: "The three Brocard pairs"
desc: |
  The claim lists all nonnegative solutions of $n!+1=m^2$.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

***

## Statement

For natural numbers $n,m$, including zero, $n!+1=m^2$ holds exactly
for $(n,m)=(4,5),(5,11),(7,71)$.

**Source.** `FactorialSeparation.brocard_pairs` in `Challenge.lean` and
`RegistrySolution.lean` of
[[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/_index|the registered repository]].

**Read status.** Claims checked. The challenge and solution declarations were
compared as text. The imported proof was not checked.

## Proof pointer

The wrapper applies `Separation.brocard_pairs`. For $n\ge8$ a
solution would have $m\ge2$ and distance one from $n!$, contrary
to separation. For $0\le n\le7$ one can check each factorial directly.

## Dependencies

[[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/separation|Factorial separation]] and the small cases.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] for the Brocard equation.
