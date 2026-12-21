---
name: analysis/chan_2026_erdos_problem_513_lean/exact_value_claim
title: Erdos513.ExactValueClaim
desc: |
  States the maximum-term constant as the reciprocal of the norm at the
  unique point satisfying the three critical equations in the prescribed
  box, with equality for the corresponding He–Tang function.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/chan_2026_erdos_problem_513_lean/_index|Chan Tin Ping's development]],
`Erdos513/Statement.lean` defines `ExactValueClaim` using the series $R$,
the function $f_{q,e(t)}$ and the box of
[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Howe et al., Theorem 1.1]].
There is a unique $(q,t,y)$ in that box satisfying (1.1). Put
$a=\sqrt{R(q,t,1)}$. Then $1.70917142<a<1.70917143$ and
$B=1/a$, where $B$ is the supremum of $\liminf_{r\to\infty}\mu/M$ over
entire functions unequal to every polynomial, as in
[[../wiki/problems/analysis/E0513/_index|Problem 513]].
The series $f_{q,e(t)}$ defines such a function and its liminf equals $B$.

**Proof pointer.** In
`Erdos513/Section12JSP000411ExactAttainedC60RegularGraft.lean`,
`Erdos513.jsp000411_exact_value_c60_regular_graft` asserts this with no
hypotheses by combining the comparison for coincident residues with two
estimates for the remaining ranges. The README describes a two-variable
certificate in place of the paper's §6 comparison in six variables.

**Read status.** Claims checked in the two named extracts. The imported
proofs and certificates were not checked.
