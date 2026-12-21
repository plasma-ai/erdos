---
name: factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1
title: Dai's Theorem 1
desc: |
  Dai claims arbitrary blocks of simultaneous solutions even with an extra
  fixed positive integer multiplying the squared factorial.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/_index|Dai]],
first draft, p. 1, Theorem 1, equation (2).

**Statement.** For all integers $k,A\ge1$ and $L\ge0$ there are arbitrarily
large positive integers $n$ satisfying

$$
A\,((n+i+k)!)^2\mid(2(n+i))!\qquad(0\le i\le L).
$$

**Proof pointer.** On p. 2 Dai takes
[[factorials_binomials/elias_2026_erdos_problem_396/consecutive_runs|Elias's consecutive divisibilities]]
and selects $k+L$ consecutive terms at a prescribed residue within a long
enough interval. Applying
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/lemma_2|Lemma 2]]
at length $k+L$ gives $A((n+k+L)!)^2\mid(2n)!$. Factorial divisibility
in each direction then gives every required offset. This uses an
intermediate assertion of Elias's proof, beyond its final conclusion.

**Read status.** Claims checked against pp. 1–2 on 2026-12-20. The transfer
was read, and the external proof was not independently verified.

**Bears on.** [[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]]
by taking $A=1$ and $L=0$.
