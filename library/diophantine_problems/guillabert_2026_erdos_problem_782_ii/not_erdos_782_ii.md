---
name: diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii
title: Erdos782.not_erdos_782_ii
desc: |
  Guillabert's Lean statement denies the existence of Hilbert cubes
  of squares with nonzero integer generators in every dimension.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**`Erdos782.not_erdos_782_ii`** in
[`Solution.lean`, lines 207–210](https://github.com/max-otc/crx-erdos-782/blob/79c61ae5e8ebd8569e16489f0112ef675d856b59/Solution.lean#L207-L210)
of
[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/_index|Guillabert's development]]
states, without a hypothesis, that there is a natural $d$ for which no
integers $a,b_1,\ldots,b_d$ with all $b_i\ne0$ have
$a+\sum_{i\in I}b_i$ a square for every subset $I$ of the indices.
Signs and repetitions are unrestricted.

## Proof pointer

`GridChart.obstruction` uses OpenAI's integer Jacobian bound through
`Menu.bound_charge`. It supplies a polynomial vanishing on grids of
rational numbers with square mixed differences. `Erdos885.grid_bound`
uses the Combinatorial Nullstellensatz to obtain an absolute bound $B$
on $\min(|X|,|Y|)$ for finite integer sets with $X+Y$ in the squares.
In `no_cubes` the two halves of a $2B$-generator cube give two sets of
subset sums of size at least $B+1$ each. Adding the base to one set
would violate this bound.

**Read status.** Claims checked on 2026-12-20 against `Definitions.lean`
and `Solution.lean`. The reduction was read without verifying the proof,
its imports or the reported replays.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0782/_index|#782]] asks in
  part (ii) about unbounded size. A larger dimension contains a subcube
  of dimension $d$, and bounded dimension bounds the number of vertices.
