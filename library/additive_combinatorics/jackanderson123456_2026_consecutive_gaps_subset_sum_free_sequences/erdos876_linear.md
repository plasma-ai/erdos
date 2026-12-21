---
name: additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/erdos876_linear
title: JSP727.erdos876_linear
desc: |
  A Lean statement of Price's claim that the ratios of consecutive gaps
  to their indices have infinite limsup.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In `Prize.lean` of
[[additive_combinatorics/jackanderson123456_2026_consecutive_gaps_subset_sum_free_sequences/_index|the Lean development]],
let $A=\{a_1<a_2<\cdots\}$ be an infinite set of positive integers in
which no term is a sum of distinct smaller members. For every pair of
nonnegative integers $K,N$ the theorem asserts the existence of a
positive $n\ge N$ such that $a_{n+1}-a_n>Kn$.

**Proof pointer.** The argument enumerates $A$ using `Nat.nth`. An eventual
linear bound could be enlarged to cover the finitely many earlier gaps.
The proof then invokes `no_linear_gaps`.

**Read status.** Claims checked against `Prize.lean`, including
`IsSubsetSumFree`, `gap` and the passage from sets to sequences, on
20 December 2026. The proof was not built or verified here.

**Bears on.** Taking $K=1$ would exclude eventual gaps below $n$ in
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]].
The quantifier over $K$ gives Price's stronger conclusion.
