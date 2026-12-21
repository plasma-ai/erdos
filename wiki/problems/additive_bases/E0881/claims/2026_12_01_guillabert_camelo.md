---
name: problems/additive_bases/E0881/claims/2026_12_01_guillabert_camelo
title: Guillabert and Camelo's counterexample of order 17
desc: |
  Guillabert and Camelo claim a basis at order 17 that loses coverage at
  order 18 under every infinite deletion, even with shorter sums allowed.
authors:
- Max Guillabert
- C. Camelo
status: claimed
claim: disproved
scope: full
published: 2026-12-01
submitted: 2026-12-03
links:
- url: https://github.com/google-deepmind/formal-conjectures/issues/8954
  kind: discussion
  date: 2026-12-01
- url: https://github.com/max-otc/crx-erdos-881/tree/41353a7b3b1e9faf39b1360da42099d8e0fd251d
  kind: formalization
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
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Guillabert and Camelo claim an asymptotic basis $A$ of order 17
for which no infinite deletion leaves an asymptotic basis of order 18.
This also rules out order 17 after deletion and so answers
[[problems/additive_bases/E0881/_index|Problem 881]] in the negative.

**Submission note.** Palomar entry PALOMAR-2026-12-03-000121, version 1,
registered 3 December 2026, names Max Guillabert alone and links the
repository of max-otc. Its abstract reads as follows.

> A Lean 4 proof that the answer to Erdős Problem 881 is no. There is a set A
> of natural numbers, containing 0, that is an asymptotic additive basis of
> order 17 such that A \ B is not an asymptotic additive basis of order 18 for
> any infinite subset B of A. In particular A is minimal in the sense of the
> problem. Author: Max Guillabert, Co-founder, CRX.

**Depends on.**
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|Corollary 1.2]]
deduces the at-most reading from the distinct missed integers of
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1]].
The registered theorem `Erdos881.erdos_881_counterexample` uses exact
sums and asserts $0\in A$. For an infinite deletion $B$, restore zero if
necessary. Infinitely many nonzero elements are still missing, so padding
short sums with zeros cannot restore coverage at order 18.

**Dating.** On 1 December 2026 max-otc announced the order-17 example and
public Lean repository in formal-conjectures issue 8954. The paper submitted
to arXiv on 4 December names both Guillabert and Camelo and gives the
at-most argument on p. 3.

**Standing.** The statements were checked here. Neither the construction nor
the Lean proof was independently verified here.
