---
name: number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1
title: Theorem 1 of JSP-000737
desc: |
  Liu claims a uniform bound on the number of divisors of $n$ in a closed
  interval of relative length $n^{-\delta}$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu, *Divisors in intervals of small relative length*,
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/dce003841dc79c101c60f68a4664398a731421d0/JSP-000737.md),
Theorem 1, dated 13 December 2026, posted 12 December UTC
([[number_theory/liu_2026_number_theory_notes/_index|collection]]).
No license appears in the note or its repository record read 2026-12-20.

**Statement.** Liu claims that for every real $\delta>0$ some $B_\delta$
bounds the number of positive divisors of $n$ in $[X,X(1+n^{-\delta})]$,
simultaneously for all positive integers $n$ and all real $X>0$.

**Proof pointer.** In the proof of Theorem 1, divide the divisors by the
least one and discard the ratio $1$. For $m\delta>2$, the proof applies
OpenAI's unrefereed truncated Vojta inequality to $m$ ratios at once.
Primes dividing $n$ contribute at most $\log n$ in total. The remaining
primes divide differences between numerators and denominators. For large
$n$ the estimate forces the product of the ratio sets into the zero set
of a fixed nonzero polynomial, whose degree then bounds their size.

The
[Lean proof](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/be50ae00791cf99d78adb3f348187b85dd8a1d60/JSP737/Divisors.lean)
of `ShortDivisors.short_interval` uses OpenAI's `jointRadicalBound` as a
theorem. The Lean repository's `LICENSE` gives Apache-2.0.

**Read status.** Claims checked. The note and the application of the
joint radical bound in Lean were read on 2026-12-20. No proof verification
or build.

**Bears on.** The two specializations are
[[number_theory/liu_2026_number_theory_notes/erdos_886|Corollary 2]] for
[[../wiki/problems/divisors/E0886/_index|Problem 886]] and
[[number_theory/liu_2026_number_theory_notes/erdos_887|Corollary 3]] for
[[../wiki/problems/divisors/E0887/_index|Problem 887]].
