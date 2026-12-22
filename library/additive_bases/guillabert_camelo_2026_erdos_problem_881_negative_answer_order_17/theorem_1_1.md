---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1
title: Theorem 1.1 of Guillabert and Camelo
desc: |
  The authors claim an order-17 basis containing zero with a distinct
  obstruction to 18-term representation for each nonzero element.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/_index|Guillabert and Camelo]],
arXiv:2612.07791v1, p. 2, Theorem 1.1.

**Statement.** Write $hX$ for sums of exactly $h$ elements of $X$, allowing
repetition. The authors claim a set $A\subseteq\mathbb Z_{\ge0}$ and an
integer $t_0\ge0$ with $0\in A$ and every integer from $t_0$ onward in
$17A$. To each nonzero $a\in A$ one can assign a nonnegative integer
$n_a\notin18(A\setminus\{a\})$, with all the $n_a$ distinct.

**Proof pointer.** Section 2 describes the congruences used to exclude sums
at a designated integer for each element. Section 7 (p. 8) iterates the
construction of Section 6. Each stage adds elements while preserving the
exclusions made at earlier stages.

**Bears on.**
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|Corollary 1.2]]
uses the distinct integers to rule out infinite deletions in
[[../wiki/problems/additive_bases/E0881/_index|Problem 881]].

**Read status.** Claims checked on p. 2 on 2026-12-20. The proof was read
in outline only. The
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 distinguishes this theorem from the registered targets.
The order-17 target supplies $0\in A$ and coverage by $17A$. Its
obstruction concerns infinite deletions, so it cannot be applied to
$B=\{a\}$. Neither target states the existence of the distinct $n_a$.
