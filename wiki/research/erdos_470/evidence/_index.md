---
name: research/erdos_470/evidence
title: Certificate for the semiperfect family
desc: Checks the seed subset sums, the finite semiperfect family and the five-prime obstruction for the excess-630 equation.
created: 2026-12-01T18:25:26Z
updated: 2026-12-01T18:34:15Z
---

# Certificate for the semiperfect family

[[research/erdos_470/_index|..]]

***

The program reconstructs the seed divisor sums and the family of prime
factorizations used in the [[research/erdos_470/_index|semiperfectness
criterion]]. It uses integer arithmetic, prime sieving and a bitset for the
initial subset sums. Its inputs are the prime ranges and inequalities in the
research note.

From the repository root, run `uv run --no-sync erdos evidence --select
wiki/research/erdos_470`. The enumeration checks 4,096 cores and 1,191,873
distinct primitive abundant products. It runs locally and
requires no external data. The prime-power induction is a mathematical argument
on the research page. The computation checks its numerical hypotheses and the
finite family.

A second pass checks the [[research/erdos_470/excess630|excess-630 construction]]
with at most five distinct primes and arbitrary positive exponents. It uses
exact integer comparisons in 2,159,842 regions and reads no data files.
The combined checks take under a minute on the tested machines.

For six prime factors with the four least fixed at 631, 641, 643 and 647,
the verifier also checks 1,690 possible fifth primes, allowing both the
last prime and all six exponents to vary.
