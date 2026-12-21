---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17
desc: |
  Guillabert and Camelo claim an order-17 basis for which every infinite
  deletion prevents coverage even by sums of at most 18 terms.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17

[[additive_bases/_index|..]]

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|corollary_1_2]]: Every infinite deletion from the proposed order-17 basis leaves
infinitely many integers outside its sums of at most 18 elements.

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|theorem_1_1]]: The authors claim an order-17 basis containing zero with a distinct
obstruction to 18-term representation for each nonzero element.

***

Max Guillabert and C. Camelo, *Erdős Problem #881 has a negative answer at
order 17*, [arXiv:2612.07791v1](https://arxiv.org/abs/2612.07791v1),
4 December 2026. The
[Lean development](https://github.com/max-otc/crx-erdos-881)
registered by Guillabert on 3 December uses sums with exactly the prescribed
number of terms. Section 8 credits Claude models with producing the
construction, proofs and Lean code.

**Results.**
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1]]
assigns each nonzero element a distinct integer that cannot be represented
without it.
[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|Corollary 1.2]]
uses zero to transfer the claimed obstruction to sums with fewer terms,
answering [[../wiki/problems/additive_bases/E0881/_index|Problem 881]] in the
negative.

**License.** The arXiv record gives CC BY 4.0. The repository's LICENSE gives
Apache 2.0 for the Lean development. Both were read on 2026-12-20.
No file of this source is held.

**Read status.** Claims checked in the paper and at the registered Lean
statements on 2026-12-20. The proofs were not verified.
