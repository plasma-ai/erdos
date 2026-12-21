---
name: number_theory/liu_2026_number_theory_notes/erdos_886
title: Corollary 2 of JSP-000737
desc: |
  Liu claims a bound depending only on $\epsilon$ for the divisor count
  in the strict upper interval of length $n^{1/2-\epsilon}$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu, *Divisors in intervals of small relative length*,
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/dce003841dc79c101c60f68a4664398a731421d0/JSP-000737.md),
Corollary 2, dated 13 December 2026, posted 12 December UTC
([[number_theory/liu_2026_number_theory_notes/_index|collection]]).
The note has no license on record. The companion
[JSP737.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/be50ae00791cf99d78adb3f348187b85dd8a1d60/JSP737.lean)
credits OpenAI Codex and carries the Apache-2.0 notice, read 2026-12-20.

**Statement.** For every $\epsilon>0$ Liu claims a constant $B_\epsilon$
such that every positive integer $n$ has at most $B_\epsilon$ divisors in
$(\sqrt n,\sqrt n+n^{1/2-\epsilon})$.

**Proof pointer.** Set $X=\sqrt n$ and $\delta=\epsilon$ in
[[number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|Theorem 1]].
The closed interval contains the required open one. The Lean theorem
`Erdos886.erdos_886` uses `ShortDivisors.short_interval` to give the
eventual bound with coefficient one.

**Read status.** Claims checked. Read the note and the Lean statement and
deduction on 2026-12-20. No build or proof verification.

**Bears on.** The claim covers every exponent in
[[../wiki/problems/divisors/E0886/_index|Problem 886]].
