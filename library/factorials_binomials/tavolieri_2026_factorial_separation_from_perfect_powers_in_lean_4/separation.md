---
name: factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/separation
title: "Separation of factorials from perfect powers"
desc: |
  The claimed distance from $n!$ to each $m^k$ exceeds $n$ once $n\ge8$.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

***

## Statement

For all natural numbers $n\ge8$ and $m,k\ge2$,
$|n!-m^k|>n$. The subtraction is in the integers.

**Source.** `FactorialSeparation.separation` in `Challenge.lean` and
`RegistrySolution.lean` of
[[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/_index|the registered repository]].

**Read status.** Claims checked. The challenge and solution declarations were
compared as text. The imported proof was not checked.

## Proof pointer

The wrapper invokes `Arxiv.«2610.25661».factorial_separation`. The
README describes a reduction to prime exponents, then separate height
and finite arguments for squares, cubes and primes at least five.

## Dependencies

The project credits Berish's signed estimate and uses a port of
OpenAI's [[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|cyclic comparison]].

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] for the Brocard equation.
