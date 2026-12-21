---
name: integer_sequences/paliy_2026_erdos_problem_708/strict_cover_signed
title: Paliy's strict bound on signed intervals
desc: |
  States that every nonempty set of n distinct integers in [2,M] has a
  cover of at most 2n − 1 elements in every interval of length M.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $A\subseteq\{2,\ldots,M\}$ have size $n\ge1$. For every integer $s$,
Paliy claims there is a set $B\subseteq(s,s+M]\cap\mathbb Z$ with

$$
|B|\le2n-1,\qquad\prod_{a\in A}a\mid\prod_{b\in B}b.
$$

**Source.** [[integer_sequences/paliy_2026_erdos_problem_708/_index|Paliy]],
[initial draft](https://github.com/DenisUkranian/erdos-708-research/blob/81638e6e28d9f582b0fe9b138217dafde10e508b/research/integral_bound_2026_12_12/EP708_Integral_Bound.pdf),
Theorem 1, p. 1, and
[StrictResult.lean](https://github.com/DenisUkranian/erdos-708-research/blob/5017d6d7d9e848d15a00579adc0751a67d37785e/lean/src/StrictResult.lean),
`Erdos708.IntegralBound.strict_cover_signed`.

**Proof pointer.** Sections 1–5 of the draft take a divisor minimal among
failures and compare the fractional optimum with the rounding cost using
prime multiplicities. The Lean theorem uses `interval_proved`, which
combines `narrow_base_proved`, `scaled_vertex_existence` and
`capped_gap_proved`.

**Read status.** Claims checked against p. 1 and the Lean statement.
The outline and final applications were read without checking the proof.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]]. Taking
  $M=\max A$ gives the uniform bound with one selection to spare.
