---
name: integer_sequences/liu_2026_jsp_000737_lean/erdos_873
title: Erdos873.erdos_873
desc: |
  For each strictly increasing sequence $A$ of positive integers and
  each $\varepsilon>0$, some $k\ge1$ gives $F(A,X,k)<X^\varepsilon$
  for every real $X>0$.
created: 2026-12-22T03:53:47Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.** [[integer_sequences/liu_2026_jsp_000737_lean/_index|Liu]],
`JSP724.lean`, lines 31–32 and 173–177, `Erdos873.F` and
`Erdos873.erdos_873`.

**Statement.** Given an infinite strictly increasing sequence
$A=(a_i)_{i\ge1}$ of positive integers and a real $\varepsilon>0$,
there is a positive integer $k$ such that for every real $X>0$,
fewer than $X^\varepsilon$ indices $i\ge1$ satisfy

$$
\operatorname{lcm}(a_i,\ldots,a_{i+k-1})<X.
$$

**Proof pointer.** Apply
[[integer_sequences/liu_2026_jsp_000737_lean/uniform|Erdos873.uniform]]
at $\varepsilon$ and use its witness for the given $A$. The statement
here allows $k$ to depend on $A$. It still forces $k>0$, since every
empty block has least common multiple one and would count at $X=2$.

**Read status.** Proof verified for `Erdos873.erdos_873`. The
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the specialization and its full proof.
The
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day identifies it with the question for a fixed sequence.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0873/_index|Problem 873]].
  This answers the question for every positive threshold.
