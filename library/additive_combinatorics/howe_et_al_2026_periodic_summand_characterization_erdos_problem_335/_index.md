---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335
desc: |
  Proposes a criterion for all positive-density pairs in Problem 335
  using a modular infimum and three alternatives.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T15:17:49Z
---

# additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/_index|evidence/]]: Two graded written examinations of the characterization for
Problem 335 and its intermediate-scale premise.

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1|theorem_1_1]]: Proposed criterion for equality of ordinary sumset densities using
modular supports, parallel circle intervals and two tests on
exceptional sums.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[*A periodic-summand characterization for Erdős problem 335*](https://hexagonmath.org/abs/2611.00773v1),
Hexagon 2611.00773v1, 21 November 2026. The
[Lean project and proof notes](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689)
are the version submitted in
[PR 5574](https://github.com/TheJustinSunPrize/awards/pull/5574)
on 12 November. The authors credit OpenAI Codex with assistance in the
mathematics, Lean proofs and writing.

The Hexagon record gives CC BY 4.0 for the overview (read 2026-12-20).
The repository has no top-level license in this version. Its attribution
file identifies separate licenses for imported code. No file from
the overview or repository is held.

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1|Theorem 1.1]]
compares the target density with an infimum over modular supports. In the
strict-gap case two of the three alternatives retain density tests on
exceptional sums. The authors propose this criterion for
[[../wiki/problems/additive_combinatorics/E0335/_index|Problem 335]].

**Read status.** Proof partially verified. The two packing tests and
sufficiency were checked on 22 December 2026. Necessity in the strict-gap
case still relies on Theorems 9.9 and 1.4 of Ackelsberg and Richter.
The [whole-claim review and grade](evidence/verify/whole_claim/_index.md)
use the external theorems at statement depth. For Ackelsberg and
Richter, Theorem 8.7, the
[supplementary review and grade](evidence/verify/scale_theorem/_index.md)
supply an independent proof in place of the faulty scale construction
in (8.14). The Lean conclusion was read without replay.
