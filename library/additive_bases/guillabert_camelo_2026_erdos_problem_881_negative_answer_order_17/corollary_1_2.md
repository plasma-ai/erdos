---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2
title: Corollary 1.2 of Guillabert and Camelo
desc: |
  Every infinite deletion from the proposed order-17 basis leaves
  infinitely many integers outside its sums of at most 18 elements.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/_index|Guillabert and Camelo]],
arXiv:2612.07791v1, Corollary 1.2, pp. 2–3.

**Statement.** For $A$ as in
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1]],
the paper claims that $A$ is an asymptotic basis of order $17$, but for any
infinite $B\subseteq A$ the set $C=A\setminus B$ is an asymptotic basis of
neither order $17$ nor order $18$. This holds both with exactly the indicated
number of terms and with at most that many.

**Proof pointer.** For each nonzero $a\in B$, even $C\cup\{0\}$ is contained
in $A\setminus\{a\}$. Thus padding with zeros cannot give an 18-term sum for
$n_a$. Infinitely many such integers are missed. Exact 17-term coverage
of a tail by $C$ would also give exact 18-term coverage of a tail by adding
any fixed element of $C$.

**Bears on.** [[../wiki/problems/additive_bases/E0881/_index|Problem 881]]
uses the at-most convention. In the positive integers one can delete zero
from the initial set as well, discarding zeros from its covering sums.

**Read status.** Claims checked on 2026-12-20. The corollary's argument and
the registered `Challenge.lean` definitions and `Solution.lean` statements
were read. The theorem `Erdos881.erdos_881_counterexample` states the
exact-term result with zero in the basis. No Lean proof was replayed.
