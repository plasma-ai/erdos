---
name: factorials_binomials/elias_2026_erdos_problem_396/consecutive_runs
title: Elias's intermediate assertion on consecutive integers
desc: |
  The review reports arbitrarily long intervals of integers that divide
  their respective central binomial coefficients.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** [[factorials_binomials/elias_2026_erdos_problem_396/_index|Elias]],
[Conjectures.io review](https://conjectures.io/results/ffdec10d-9647-4cb7-a69b-ace4ac5032b5),
Review decision.
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1|Dai]]
states the input on p. 2, equation (3), and identifies its source as
`e396_carry_all` and `carryGoodRun_of_sampling`.

**Statement.** For every positive integer $R$ there exists a positive
integer $a$ such that $m\mid\binom{2m}{m}$ for all integers $a\le m<a+R$.

**Proof pointer.** The review places the individual divisibilities before
the choice of a witness for the descending product. The final existential
statement for a single index does not itself assert these simultaneous
conditions.

**Read status.** Claims checked against the review and Dai's equation (3)
on 2026-12-20. The corresponding declarations in the full source were
unavailable for inspection.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]],
the input used in the written transfer.
