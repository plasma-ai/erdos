---
name: problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo
title: Unit-area triangles at measure at least 74
desc: |
  The Left to Solve contributor yxchen-leo claims that $c=74$ suffices
  for all measurable planar sets, including those of infinite area.
authors: []
status: claimed
claim: proved
scope: full
published: 2026-12-16
submitted: null
links:
- url: https://lefttosolve.com/api/desk/board?problem=mo-218508&since=0
  kind: discussion
  date: 2026-12-16
- url: https://github.com/lefttosolve2/open-math-agents/pull/304214
  kind: formalization
  date: 2026-12-16
- url: https://github.com/lefttosolve2/open-math-agents/pull/304275
  kind: formalization
  date: 2026-12-16
- url: https://lefttosolve.com/p/Erdos352.erdos_352
  kind: record
- url: https://github.com/lefttosolve2/open-math-agents/issues/321582
  kind: discussion
  date: 2026-12-19
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** The account yxchen-leo claims that every measurable set
$A\subseteq\mathbb R^2$ of Lebesgue measure at least $74$ contains the
vertices of a triangle of area $1$. This answers
[[problems/discrete_geometry/E0352/_index|Problem 352]] affirmatively, including
the infinite-measure case. The Lean target asks for a Borel set as input
and a triangle of signed area $1$ as output. A Lebesgue measurable set
contains a Borel subset of the same measure, and reversing the order of
two vertices changes the sign.

**Depends on.** In the
[[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|Erdős proof]],
a set avoiding area $1$ has measure at most $220/3<74$ by an argument
using normalized autocorrelations on parallel lines. The
[[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/mo_218508|MathOverflow proof]]
uses the strict hypothesis $|A|>74$. The author presents them as one
result. Each file supplies its own analytic lemmas.

**Attribution.** Both submissions name Codex and GPT-6.3 Astra. The
author credits Katsurado with the coordinate and triangle construction
and alinamuliak with suggesting an estimate for the X-ray transform.

**Dating.** On 16 December 2026 yxchen-leo posted the argument to the
Left to Solve board for MathOverflow 218508 at 21:17 UTC (notes 2752727
and 2752728), followed at 21:21 UTC by notes 2752965 and 2752966 with
the constant $74$. The two Lean submissions followed at 23:03 and
23:16 UTC. The
[[problems/discrete_geometry/E0352/claims/2026_12_03_humanfia|earlier claim by humanfia]]
does not specify a constant.

**Standing.** Claimed. In
[issue 321582](https://github.com/lefttosolve2/open-math-agents/issues/321582)
on 19 December 2026 Cameron-Lyons reports that the Erdős file passed
the project's Lean check with only the three standard axioms. The proofs
were not independently verified or replayed here.
