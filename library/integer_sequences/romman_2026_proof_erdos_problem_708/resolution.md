---
name: integer_sequences/romman_2026_proof_erdos_problem_708/resolution
title: Romman's asymptotic upper bound
desc: |
  States the uniform asymptotic upper bound for intervals of either sign
  and all input sets of sufficiently large cardinality.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For each real $\varepsilon>0$ there is an integer $N$ such that for any
nonempty finite set $A$ of integers at least two with $n=|A|\ge N$ and
every $x\in\mathbb Z$ there is a set $B\subseteq(x,x+\max A]\cap\mathbb Z$
with $|B|\le(2+\varepsilon)n$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$.

**Source.**
[[integer_sequences/romman_2026_proof_erdos_problem_708/_index|Romman]],
[27 November revision](https://github.com/aliromman/math/tree/fc23703ea936a323d2eb4de7ce252d0fa45b40df/conjectures/ErdosSuranyi708),
`Statement.lean`, `Conjecture` and `IntegerIntervalBound`, and
`Proof.lean`, `ErdosSuranyi708.resolution`.

**Proof pointer.** This revision applies `signed_of_transfer` to `transfer`.
The 28 November
[outline](https://github.com/aliromman/math/blob/6696e099365f72e693821a7ae78b6f8ad3a16f1d/conjectures/ErdosSuranyi708/README.md)
describes random sampling of prime factors with probability $s<1/2$.
The cost per input approaches two as $s$ increases to one half. In v1.1.0
`interval_of_pointwise` instead applies the
[[integer_sequences/romman_2026_proof_erdos_problem_708/pointwise_resolution|uniform bound]].

**Read status.** Claims checked against the definitions and statement in
Lean. Neither argument was verified.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], the first
  question of the modified Statement.
