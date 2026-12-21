---
name: analysis/chan_2026_erdos_problem_513_lean/canonical_exact_attained
title: Erdos513.FC513.jsp000411_canonical_exact_attained_c60_regular_graft
desc: |
  Gives the claimed sharp value and an attaining series for the version
  of the maximum-term problem using transcendence over complex polynomials.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** The second theorem in
`Erdos513/Section12JSP000411ExactAttainedC60RegularGraft.lean` of
[[analysis/chan_2026_erdos_problem_513_lean/_index|Chan Tin Ping's development]]
uses `canonicalMaxTermConstant` from `FC513CanonicalBridge.lean`. Take the
supremum of the liminf in
[[../wiki/problems/analysis/E0513/_index|Problem 513]]
over entire functions transcendental over $\mathbb C[X]$. For some triple
$(q,t,y)$ satisfying (1.1) in the box (1.2) of
[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Theorem 1.1]],
this supremum equals $1/\sqrt{R(q,t,1)}$, and $f_{q,e(t)}$ belongs to the
class and attains the supremum.

**Proof pointer.** The bridge compares the function classes, the maximum
terms at nonnegative radii and the suprema on circles. Its
`canonical_maximum_of_exact` gives the conclusion from
[[analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|ExactValueClaim]].
The final theorem supplies the conclusion without a hypothesis.

**Read status.** Claims checked in the two extracts, without checking the
imported declarations or replaying the proof.
