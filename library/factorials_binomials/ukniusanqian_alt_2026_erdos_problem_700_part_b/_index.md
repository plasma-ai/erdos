---
name: factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b
title: "Erdős Problem 700, part (b): infinitely many composite n with f(n) > sqrt(n)"
desc: |
  A Lean development adapts Tresmontant's three-prime argument for the
  square-root question.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# Erdős Problem 700, part (b): infinitely many composite n with f(n) > sqrt(n)

[[factorials_binomials/_index|..]]

[[factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/erdos_700_parts_ii|erdos_700_parts_ii]]: The Lean theorem asserts that infinitely many composite integers satisfy
$f(n)^2>n$ for the minimum gcd of the problem.

***

`ukniusanqian-alt`,
[Erdős Problem 700, part (b)](https://github.com/ukniusanqian-alt/erdos700-lean),
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000028&version=1),
4 December 2026. The repository's `LICENSE` and `formalization.yaml`
give Apache 2.0 (read 2026-12-20). No file of this source is held.

The project credits Claude Fable 5.2 with writing the Lean proof under
the maintainer's direction. It uses the definition from Formal Conjectures
and adapts
[[factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/theorem|Tresmontant's argument]],
with its own proof of the existence of the triples.

**Read status.** Claims checked against `Solution.lean` and the relevant
declarations in `Erdos700/` on 2026-12-20. The proof was not replayed here.

**Result.**
[[factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/erdos_700_parts_ii|The Lean theorem]].

**Bears on.**
[[../wiki/problems/factorials_binomials/E0700/_index|Problem 700]],
the second question.
