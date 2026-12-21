---
name: integer_sequences/romman_2026_proof_erdos_problem_708/pointwise_resolution
title: Romman's uniform bound on signed intervals
desc: |
  States that twice the input size suffices for every integer shift, with
  no lower bound on the size of the nonempty input set.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $A$ be a nonempty finite set of integers at least two. For every
$x\in\mathbb Z$ there is a set $B\subseteq(x,x+\max A]\cap\mathbb Z$ with

$$
|B|\le2|A|,\qquad \prod_{a\in A}a\mid\prod_{b\in B}b.
$$

**Source.**
[[integer_sequences/romman_2026_proof_erdos_problem_708/_index|Romman]],
[28 November revision](https://github.com/aliromman/math/tree/9ec7fe9391540c1053b5bc7b29a27b1e6fd99616/conjectures/ErdosSuranyi708)
and
[v1.1.0](https://github.com/aliromman/math/tree/v1.1.0/conjectures/ErdosSuranyi708),
`Statement.lean`, `PointwiseConjecture` and `PointwiseIntervalBound`,
and `Proof.lean`, `ErdosSuranyi708.pointwise_resolution`.

**Proof pointer.** The theorem applies `PointwiseCharge.signed_of_envelope`
to `exact_envelope`. In the release, `Pointwise/Matching.lean` matches
inputs to positions that can cover all but one prime power each. The
argument compares weighted counts of prime factors in the two intervals,
then rounds a fractional selection with a total budget of $2|A|+1/2$.
Integrality gives the bound. See the guide in `Proof.lean` and
`Pointwise/Rounding.lean`.

**Read status.** Claims checked at both revisions. The proof outline
and final application were read. No build or proof check was made here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both questions
  of the modified Statement, including intervals with negative elements.
