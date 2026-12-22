---
name: problems/additive_bases/E0881/claims/2026_12_01_guillabert_camelo
title: Guillabert and Camelo's counterexample of order 17
desc: |
  Guillabert and Camelo give a basis of order 17 that loses coverage at
  order 18 under every infinite deletion, even with shorter sums allowed.
authors:
- Max Guillabert
- C. Camelo
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-01
submitted: 2026-12-01
links:
- url: https://github.com/google-deepmind/formal-conjectures/issues/8954
  kind: discussion
  date: 2026-12-01
- url: https://github.com/max-otc/crx-erdos-881/tree/41353a7b3b1e9faf39b1360da42099d8e0fd251d
  kind: formalization
  date: 2026-12-01
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/46727995131
  kind: record
  date: 2026-12-01
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000121&version=1
  kind: record
  date: 2026-12-03
- url: https://github.com/google-deepmind/formal-conjectures/pull/9223
  kind: discussion
  date: 2026-12-03
- url: https://arxiv.org/abs/2612.07791
  kind: preprint
  date: 2026-12-04
- url: https://github.com/TheJustinSunPrize/awards/pull/5826
  kind: discussion
  date: 2026-12-14
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T02:46:57Z
---

***

**Claim.** Guillabert and Camelo give an asymptotic basis $A$ of order 17
for which no infinite deletion leaves an asymptotic basis of order 18.
This also rules out order 17 after deletion and so answers
[[problems/additive_bases/E0881/_index|Problem 881]] in the negative.

**Submission note.** Max Guillabert (max-otc) submitted the Lean proof
to Palomar on 1 December 2026. Entry PALOMAR-2026-12-03-000121,
version 1, registered on 3 December, names him alone. Its abstract reads

> A Lean 4 proof that the answer to Erdős Problem 881 is no. There is a set A
> of natural numbers, containing 0, that is an asymptotic additive basis of
> order 17 such that A \ B is not an asymptotic additive basis of order 18 for
> any infinite subset B of A. In particular A is minimal in the sense of the
> problem. Author: Max Guillabert, Co-founder, CRX.

**Depends on.** Guillabert's
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|Erdos881.erdos_881_counterexample]]
gives an exact 17-term basis $A$ containing zero. For any infinite
$B\subseteq A$, apply the theorem to the infinite deletion
$B\setminus\{0\}$. The remainder contains zero and its exact 18-term
sums miss infinitely many integers. Every sum of at most 18 terms from
$A\setminus B$ can be padded with zeros in that remainder. This rules
out coverage at both orders after deleting $B$.

**Dating.** On 1 December 2026 Guillabert announced the order-17 example,
the public Lean repository and the Palomar submission in
[formal-conjectures issue 8954](https://github.com/google-deepmind/formal-conjectures/issues/8954).
The [submission workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/46727995131)
started at 19:35 UTC that day. The paper submitted to arXiv on 4 December
names both Guillabert and Camelo and gives the at-most argument on p. 3.
The paper and the repository credit Claude models with the construction,
proof and Lean code.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline on Lean `v4.35.0-rc2`. Comparator accepted both targets
against `Challenge.lean`. The
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay from an empty environment of all 15,276
constants for `Erdos881.erdos_881_disproof` and 15,273 for
`Erdos881.erdos_881_counterexample`. Each target type matched the
challenge and all 485 constants in each statement passed comparison.
The only axioms were `propext`, `Classical.choice` and `Quot.sound`.

A fresh GPT-6 reviewer
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/report|checked the passage to shorter sums]]
(**refutation-failed** for the negative answer). A distinct GPT-6 grader
in a fresh context
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. Only the second target specifies order 17 and zero.
The verdict **refuted-as-stated** concerns identifying the targets
with the full written results. Neither target states the distinct
missed integers of
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1]]
or the implication of Corollary 1.2 for every set satisfying that theorem.
The review verifies the implication separately under its hypotheses.
