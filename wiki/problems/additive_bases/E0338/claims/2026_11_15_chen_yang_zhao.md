---
name: problems/additive_bases/E0338/claims/2026_11_15_chen_yang_zhao
title: An existence criterion from subset sums modulo every integer
desc: |
  Chen, Yang and Zhao claim that a basis has a restricted order exactly
  when its subset sums meet every class modulo every positive integer.
authors:
- Shi-Qiang Chen
- Quan-Hui Yang
- Lilu Zhao
status: claimed
claim: answered
scope: partial
settles:
- existence
published: 2026-11-15
submitted: null
links:
- url: https://arxiv.org/abs/2611.33191v1
  kind: preprint
  date: 2026-11-15
- url: https://github.com/DanDaDaDanDan/lean/tree/34d1fa992deaf7efe86dd5c69c2b79bf75eb9630/Erdos338
  kind: formalization
  date: 2026-11-27
- url: https://github.com/TheJustinSunPrize/awards/pull/5646
  kind: discussion
  date: 2026-11-27
- url: https://arxiv.org/abs/2611.33191v2
  kind: preprint
  date: 2026-12-14
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For every asymptotic basis $A$ of finite ordinary order, the
restricted order is finite if and only if for every positive integer $q$
the sums of finite subsets of $A$ cover all residues modulo $q$. Chen,
Yang and Zhao also claim that the condition holds whenever every finite
deletion leaves a basis, even if its order varies with the deletion.

**Covers.** This answers the existence question of
[[problems/additive_bases/E0338/_index|Problem 338]]. The bound may depend
on $A$. The authors give no characterization of equality of the orders.

**Depends on.** The
[[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|local criterion]]
combines a common bound for the residue representatives with an arithmetic
progression that survives bounded deletions. Their
[[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_1|finite-deletion theorem]]
deduces the residue hypothesis from the ordinary order of each tail.

**Formalization.** Daniel Vogel's `Erdos338.erdos_338` in
`Erdos338/Main.lean` uses `IsLocallyComplete` as the criterion.
`erdos_338_basis_after_finite_removal` states the finite-deletion result.
The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5646)
dates the formalization to 27 November 2026.

**Dating.** Both statements occur in arXiv v1, submitted 15 November 2026.
The second version is dated 14 December.

**Standing.** The paper and Lean statements were read without independent
proof verification or Lean replay.
