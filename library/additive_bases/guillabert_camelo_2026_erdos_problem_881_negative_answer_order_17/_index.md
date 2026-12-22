---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17
desc: |
  Guillabert and Camelo give an order-17 basis for which every infinite
  deletion prevents coverage even by sums of at most 18 terms.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:47:05Z
---

# additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17

[[additive_bases/_index|..]]

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|corollary_1_2]]: After any infinite deletion from the order-17 basis, sums of at most
18 elements miss infinitely many integers.

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 881.

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|theorem_1_1]]: The authors claim an order-17 basis containing zero with a distinct
obstruction to 18-term representation for each nonzero element.

***

Max Guillabert and C. Camelo, *Erdős Problem #881 has a negative answer at
order 17*, [arXiv:2612.07791v1](https://arxiv.org/abs/2612.07791v1),
4 December 2026. The
[Lean development](https://github.com/max-otc/crx-erdos-881)
of 1 December and its
[Palomar registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000121&version=1)
of 3 December name Max Guillabert alone. Section 8 of the paper and the
README credit Claude models with the construction, proofs and Lean code.

**Results.**
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1]]
claims that each nonzero element has a distinct integer missed by
18-term sums when that element alone is removed.
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|Corollary 1.2]]
uses this property to rule out every infinite deletion. The registered
Lean counterexample gives the obstruction for infinite deletions with
exactly 18 terms. Since the basis contains zero, this also answers
[[../wiki/problems/additive_bases/E0881/_index|Problem 881]] in the
negative for sums of at most 18 terms.

**Held source.** The
[archive](evidence/assets/erdos_881_formalization.tar.gz) contains the
entire registered tree at `41353a7b3b1e9faf39b1360da42099d8e0fd251d`.
Its `LICENSE` and `formalization.yaml` give Apache 2.0, read 2026-12-22.
The [replay script](evidence/util/replay.sh) fetches the pinned
dependencies and checks the proof offline. The arXiv record, read on
2026-12-20, gives CC BY 4.0 for the paper. The paper is not held.

**Read status.** Claims checked in the paper and at the registered Lean
statements. The
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/replay_receipt|kernel replay]]
and
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the negative answer at order 17. The two
registered statements omit the stronger assertion of Theorem 1.1 about
deleting single elements.
