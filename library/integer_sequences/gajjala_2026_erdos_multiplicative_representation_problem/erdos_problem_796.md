---
name: integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/erdos_problem_796
title: "Erdos796.erdosProblem796 on the second-order constant"
desc: |
  Gajjala proves convergence of the normalized error in the maximum
  size of a set with at most two strict representations of any product.
created: 2026-12-22T04:52:37Z
updated: 2026-12-22T04:56:54Z
---

***

**Source.** [[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/_index|Rishikesh Gajjala]],
15 July 2026,
[`Erdos796.erdosProblem796` in FullProof.lean](https://github.com/rishigajjala/erdos-796-lean/blob/37f72e245ffec2bc31326d2388547f05ab02f13c/Erdos796/FullProof.lean#L17-L34).

## Statement

For each positive integer $n$, let $g_3(n)$ be the maximum size of
a subset of $\{1,\ldots,n\}$ with at most two representations
of any number as a product of two distinct members in strictly
increasing order. There exists a real constant $c$ such that

$$
g_3(n)=\frac{n\log\log n}{\log n}+(c+o(1))\frac{n}{\log n}
$$

as $n$ tends to infinity through the positive integers.

## Proof

The formal statement uses natural logarithms. It subtracts the
leading term from $g_3(n)$ and divides by $n/\log n$. This scale
is positive for $n>1$, so convergence of the quotient to $c$ gives
the displayed expansion and conversely.

In `FullProof.lean`, `baselineAsymptotic` combines the semiprime
asymptotic with the prime number theorem. The next step combines
this estimate with a structural reduction and a limit for the cofactor
model. The final declaration packages the resulting witness in an
existential statement.

**Scope.** The selected type addresses the current formulation of
[[../wiki/problems/integer_sequences/E0796/_index|Problem 796]].
It does not identify the constant, assert numerical bounds on it or
give the expansion at the historical scale $n/(\log n)^2$. The proof
description follows the final assembly in the source.

**Read status.** Proof verified for the existence theorem. The
[[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/replay_receipt|kernel replay]]
and
[[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the displayed expansion with an unspecified
real constant. The manuscript proof remains unchecked.
