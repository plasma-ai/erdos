---
name: integer_sequences/jenw1n_2026_erdos_145_lean_proof/target
title: Bounty.target on the squarefree gap moments
desc: |
  The target displayed for JenW1N states that the normalized sum of gap
  powers converges for each real exponent at least zero.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

The Conjectures.io target is an equivalence between `True` and the
following assertion. For each $\alpha\ge0$ there is $\beta$ such that

$$
\frac1x\sum_{n\in A(x)}(s(n+1)-s(n))^\alpha\longrightarrow\beta
\qquad (x\to\infty).
$$

Under the formal-conjectures definitions, $s$ enumerates the squarefree
integers, $A(x)$ consists of indices with $s(n)\le x$, and $\alpha$,
$\beta$ and $x$ are real. The display uses `Erdos145.s` and `Erdos145.A`
by name, without their definitions.

**Source.** JenW1N, 15 December 2026, the formal statement and the
verification report for
[`Bounty.target`](https://conjectures.io/results/59a1e8f4-db16-43c9-8926-ab4cc0cdd58f),
as recorded on the
[[integer_sequences/jenw1n_2026_erdos_145_lean_proof/_index|card]].

**Read status.** Claims checked on 2026-12-20 against the displayed target
only. The task definitions and the proof source were unavailable.

## Proof pointer

The report identifies `Solution.lean` and names `propext`, `Quot.sound`
and `Classical.choice` as permitted axioms. It gives no mathematical
argument. The inputs of the claimed proof are unknown.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] has
  the same quantifiers and normalization under the definitions above.
