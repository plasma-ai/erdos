---
name: number_theory/liu_2026_number_theory_notes/erdos_887
title: Corollary 3 of JSP-000737
desc: |
  Liu claims an absolute divisor bound in every fixed fourth-root window
  once $n$ is at least the eighth power of the coefficient.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu, *Divisors in intervals of small relative length*,
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/dce003841dc79c101c60f68a4664398a731421d0/JSP-000737.md),
Corollary 3, dated 13 December 2026, posted 12 December UTC
([[number_theory/liu_2026_number_theory_notes/_index|collection]]).
The note has no license on record. The companion
[JSP738.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/7de1e30d02e20c6286f5351c9b5d2b669c4189f7/JSP738.lean)
credits OpenAI Codex and carries the Apache-2.0 notice, read 2026-12-20.

**Statement.** Liu claims one $K$ such that for all $C>0$ and integers
$n\ge\max(1,C^8)$ there are at most $K$ divisors of $n$ strictly between
$\sqrt n$ and $\sqrt n+Cn^{1/4}$.

**Proof pointer.** As $Cn^{1/4}\le n^{3/8}$, take $K=B_{1/8}$ and
$X=\sqrt n$ in
[[number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|Theorem 1]].
`Erdos887.uniform_bound` uses the same inclusion, with strict integer
endpoints given by the floor on the left and ceiling on the right.
`erdos_887.parts.ii` deduces the eventual bound. The choice in
`erdos_887.parts.i` does not identify the least bound.

**Read status.** Claims checked. Read the note and the Lean statements and
deductions on 2026-12-20. No build or proof verification.

**Bears on.** This would supply the absolute constant in
[[../wiki/problems/divisors/E0887/_index|Problem 887]].
