---
name: diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria
title: Erdős problem 931 — Reduction to marked fibres and differential criteria
desc: |
  An claims finiteness for disjoint blocks of lengths $k\ge\ell\ge3$ with
  the same prime divisors. The paper and Lean proof use Liu's strategy and
  finite data with a different reduction to rational functions.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Erdős problem 931 — Reduction to marked fibres and differential criteria

[[diophantine_problems/_index|..]]

[[diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/erdos_931|erdos_931]]: The Lean theorem claims finiteness for every fixed pair of lengths
$k_1\ge k_2\ge3$, permitting adjacent blocks.

[[diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/theorem_d_5_1|theorem_d_5_1]]: An claims that equality of prime factors for disjoint blocks of prescribed
lengths $k\ge\ell\ge3$ can occur only finitely often.

***

Xiru An,
[Erdős problem 931 — Reduction to marked fibres and differential criteria](https://github.com/dawncx0825/jsp-000773-erdos-931-paper/blob/17fa50623258952901dfb6aaa0197731ce052c3d/Erdos-931.pdf)
and
[Lean development](https://github.com/dawncx0825/jsp-000773-erdos-931-lean/tree/ca6f672c0cc866417ea855b7bd82f9da4e2d4237),
15 December 2026. An credits Claude and OpenAI Codex with assistance on
the mathematics, exposition, formalization and certificate checks.

**Holding terms.** Neither repository showed a general license at its
root on 2026-12-20. The Lean repository's notice identifies the statement
excerpt from formal-conjectures as Apache 2.0. No file of this source is
held.

**Digest.** An's
[[diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/theorem_d_5_1|Theorem D.5.1]]
and
[[diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/erdos_931|Lean theorem]]
claim finiteness in
[[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]].
An credits
[[number_theory/liu_2026_number_theory_notes/erdos_931|Peilin Liu]]
with the strategy and finite data. Section 2 gives a different reduction
to marked pairs of rational functions. The paper also details projection
and rank arguments in the unequal-length case.

**Read status.** Claims checked. The authorship and statement, selected
proof passages in the manuscript source, the Lean entry declarations and
the author's verification report were read on 2026-12-20. The proofs were
not verified.
