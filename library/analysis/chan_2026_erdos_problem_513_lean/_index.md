---
name: analysis/chan_2026_erdos_problem_513_lean
desc: |
  Chan Tin Ping's Lean development states the exact value and attainment
  of the maximum-term constant, both with the paper's definitions and
  with the formal-conjectures optimization quantity.
license: unstated
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/chan_2026_erdos_problem_513_lean

[[analysis/_index|..]]

[[analysis/chan_2026_erdos_problem_513_lean/canonical_exact_attained|canonical_exact_attained]]: Gives the claimed sharp value and an attaining series for the version
of the maximum-term problem using transcendence over complex polynomials.

[[analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|exact_value_claim]]: States the maximum-term constant as the reciprocal of the norm at the
unique point satisfying the three critical equations in the prescribed
box, with equality for the corresponding He–Tang function.

***

Chan Tin Ping, *Erdős Problem #513 in Lean*,
[repository extracts](https://github.com/ChanTinPing/Erdos_513_Lean/tree/8e1cd10237c99ef3b5afeda306f8eeff10f44761),
submitted in
[Justin Sun Prize #5640](https://github.com/TheJustinSunPrize/awards/pull/5640)
on 26 November 2026. The README names Chan Tin Ping as maintainer and
discloses AI assistance. The
[release](https://github.com/ChanTinPing/Erdos_513_Lean/releases/tag/jsp-000411-verified)
contains the full proof according to the README.

**License.** No general license for the extracts was found in the README
or the top-level file listing on 2026-12-20. `Statement.lean` credits
Tejasvi Singh Tomar's Apache-2.0 definitions. No file of this source is
held.

**Digest.** The development formalizes
[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Howe et al., Theorem 1.1]]
for [[../wiki/problems/analysis/E0513/_index|Problem 513]] as
[[analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|ExactValueClaim]].
It also states the
[[analysis/chan_2026_erdos_problem_513_lean/canonical_exact_attained|value and attainment]]
using algebraic transcendence in the formal-conjectures formulation.

**Read status.** Claims checked in the statement, the two final declarations
and the definitions used to pass between formulations. The release archive
was not read or built here.
