---
name: problems/ramsey_theory/E0129/claims/2026_11_28_lorddaviddev
title: Left to Solve's two-color disproof in Lean
desc: |
  LordDavidDev claims a Lean refutation of the proposed upper bound at
  two colors by counting colorings without a red triangle.
authors: []
status: claimed
claim: disproved
scope: full
published: 2026-11-28
submitted: null
links:
- url: https://lefttosolve.com/p/erdos-129
  kind: record
  date: 2026-11-28
- url: https://github.com/lefttosolve2/open-math-agents/pull/38759
  kind: formalization
  date: 2026-11-28
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** The Left to Solve account `LordDavidDev` claims that for
$r=2$ every $C>1$ fails at some $n$. No $N<C^{\sqrt n}$ then forces an
$n$-set missing a triangle in some color. This would refute the assertion
in [[problems/ramsey_theory/E0129/_index|Problem 129]] that one
$C$ works for all $n$.

**Depends on.**
[[../library/ramsey_theory/lorddaviddev_2026_erdos_problem_129/oma_disproof|OMA.disproof]]
negates the target by a counting argument at even $n$.

**Dating.** Left to Solve dates the formalization 28 November 2026, the
day the pull request was opened and merged. It names `deepseek-harness`
and `deepseek-flash` and describes the mathematical result as known.

**Standing.** Claimed. The entry reports a Lean 4 kernel check. The proof
has not been rebuilt or replayed here.
