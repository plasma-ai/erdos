---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2
title: Corollary 1.2 of Guillabert and Camelo
desc: |
  After any infinite deletion from the order-17 basis, sums of at most
  18 elements miss infinitely many integers.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/_index|Guillabert and Camelo]],
arXiv:2612.07791v1, Corollary 1.2, pp. 2–3.

**Statement.** For $A$ as in
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1]],
$A$ is an asymptotic basis of order $17$, but for any infinite
$B\subseteq A$ the set $C=A\setminus B$ is an asymptotic basis of
neither order $17$ nor order $18$. This holds both with exactly the indicated
number of terms and with at most that many.

**Proof pointer.** For each nonzero $a\in B$, even $C\cup\{0\}$ is contained
in $A\setminus\{a\}$. Thus padding with zeros cannot give an 18-term sum for
$n_a$. Infinitely many such integers are missed. Exact 17-term coverage
of a tail by $C$ would also give exact 18-term coverage of a tail by adding
any fixed element of $C$.

**Formalization.** The registered `Solution.lean` proves
`Erdos881.erdos_881_disproof`, the negation of the exact-term question,
and `Erdos881.erdos_881_counterexample`. The latter gives a set $A$
containing zero with all sufficiently large integers in $17A$ and, for
each infinite $B\subseteq A$, infinitely many integers outside $17C$
and infinitely many outside $18C$. For the at-most conclusion, apply
the exact 18-term obstruction to $B\setminus\{0\}$, still infinite.
The remainder is $C\cup\{0\}$, so every sum of at most 18 elements of
$C$ occurs among its exact 18-term sums.

**Bears on.** [[../wiki/problems/additive_bases/E0881/_index|Problem 881]]
uses the at-most convention. In the positive integers one can delete zero
from the initial set as well, discarding zeros from its covering sums.

**Read status.** Claims checked on pp. 2–3 and in `Challenge.lean` and
`Solution.lean`. The
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/replay_receipt|kernel replay]]
of 2026-12-22 establishes the exact-term counterexample. The
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the passage to shorter sums for this witness. It separately
verifies the written implication for every $A$ satisfying the hypotheses
of Theorem 1.1. Neither target states that general implication.
