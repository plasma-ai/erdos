---
name: integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii
title: A good sequence with subexponential growth
desc: |
  States the existence of a good sequence with $\log u_n=o(n)$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.** In
[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/_index|Umaru's development]],
`Erdos1101/Main.lean`, line 286, `Erdos1101.erdos_1101.parts.ii` states
that some strictly increasing pairwise coprime sequence $u$ of natural
numbers has summable reciprocals, $\log u_n=o(n)$ and the following property.
Write $a_k$ for the increasing enumeration of the natural numbers divisible
by none of the $u_i$, $\delta=\prod_i(1-1/u_i)$ and $t_x$ for the greatest
$k$ with $\prod_{i<k}u_i\le x$, counting indices from zero. For every
$\epsilon>0$, for all sufficiently large natural $x$ and every $k$ with
$a_k<x$,
$$
a_{k+1}-a_k<(1+\epsilon)t_x/\delta.
$$
These are the conditions in `IsGood` of `Erdos1101/Defs.lean`, with the
growth condition added as in
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]], part two.

**Proof pointer.** The last three lines take `U` from `exists_good_config`.
For `seqOf U` they apply `isGood_of_avoiding` to get the gap condition and
`log_seqOf_isLittleO` for growth. The Palomar abstract describes the use
of a generating function to bound the tail before the successive choices
by conditional expectation.

**Read status.** Claims checked against the definitions, statement and
closing steps on 2026-12-20. The proof was neither verified nor replayed.
