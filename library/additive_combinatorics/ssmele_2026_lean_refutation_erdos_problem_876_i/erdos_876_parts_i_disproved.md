---
name: additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/erdos_876_parts_i_disproved
title: E876.erdos_876_parts_i_disproved
desc: |
  The Lean submission negates the existence of an infinite sum-free set
  whose $n$th gap stays below $n$ for all large $n$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In the
[[additive_combinatorics/ssmele_2026_lean_refutation_erdos_problem_876_i/_index|ssmele development]],
`submission/Erdos876.erdos_876.parts.i.lean`, lines 7861–7871,
`E876.erdos_876_parts_i_disproved` and `OMA.disproof` negate the
[29 October statement](https://github.com/google-deepmind/formal-conjectures/blob/983809371205c75d9d314e5f135172edfa064ffa/FormalConjectures/ErdosProblems/876.lean).
Thus for each infinite set $a_1<a_2<\cdots$ of positive integers in which
no term is a sum of distinct smaller members,
$a_{n+1}-a_n\ge n$ for infinitely many $n$.

**Proof pointer.** The proof uses `setup` and `no_sumFree_linear_gaps`
(line 7580). Under zero-based indexing, a strict gap bound at the
one-based index $m+1$ becomes $a(m+1)\le a(m)+m$. The proof argues by
contradiction using a subsequence at every fourth index and a
completeness argument.

**Read status.** Claims checked on 20 December 2026 against the imported
statement, `SeqSumFree`, the linear inequality and the final declarations.
The proof was not built or verified here.

**Bears on.** This is the negative answer claimed for the eventual
inequality in
[[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]].
It does not give a bound for every slowly varying factor.
