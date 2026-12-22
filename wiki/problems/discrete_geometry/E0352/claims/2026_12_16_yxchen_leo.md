---
name: problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo
title: Unit-area triangles at measure at least 74
desc: |
  The Left to Solve contributor yxchen-leo proves that $c=74$ suffices
  for all measurable planar sets, including those of infinite area.
authors: []
status: accepted
claim: proved
scope: full
evidence:
- reviewed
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
updated: 2026-12-22T02:19:32Z
---

***

**Claim.** The account yxchen-leo proves that every measurable set
$A\subseteq\mathbb R^2$ of Lebesgue measure at least $74$ contains the
vertices of a triangle of area $1$. This answers
[[problems/discrete_geometry/E0352/_index|Problem 352]] affirmatively, including
the infinite-measure case.

**Depends on.** The
[[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|written argument]]
in notes 2752965 and 2752966 on the
[Left to Solve board](https://lefttosolve.com/api/desk/board?problem=mo-218508&since=2752964)
gives a weighted triangle count $I$ for bounded Borel sets of area $M$.
The Fourier estimate gives $|M^2-I|\le CM$ with a constant $C<74$.
Intersect the given set with increasing squares until the intersection
has measure greater than $C$. Inner regularity gives a compact subset
of measure $M>C$. Now $I\ge M(M-C)>0$ gives a triangle of area $1$.

**Acceptance.** Plasma AI accepted the written proof on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) checked both
notes and reported **refutation-failed** in the
[[problems/discrete_geometry/E0352/claims/evidence/verify/whole_claim/report|review]].
A separate mathematical grader (GPT-6) gave the report a
[[problems/discrete_geometry/E0352/claims/evidence/verify/whole_claim/grade|passing grade]].
Both worked in fresh contexts that day. The review covers the weighted
estimate and its consequence for every Lebesgue measurable set of
measure at least $74$. It excludes sharpness, the earlier dyadic
argument, the bound $220/3$ and both Lean developments.

**Dating.** On 16 December 2026 yxchen-leo posted a dyadic argument to the
Left to Solve board for MathOverflow 218508 at 21:17 UTC (notes 2752727
and 2752728), followed at 21:21 UTC by notes 2752965 and 2752966 with
the constant $74$. The two Lean submissions followed at 23:03 and
23:16 UTC. The
[[problems/discrete_geometry/E0352/claims/2026_12_03_humanfia|earlier claim by humanfia]]
does not specify a constant.

**Formalization.** The
[[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|Erdős submission]]
claims that avoiding area $1$ forces measure at most $220/3$. Its final
target takes $c=74$ for Borel sets and asks for signed area $1$. Every
Lebesgue measurable set contains a Borel subset of the same measure,
and swapping two vertices changes the sign. The
[[../library/discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/mo_218508|MathOverflow submission]]
uses the strict hypothesis $|A|>74$. The author presents them as one
result. Each file supplies its own analytic lemmas. In
[issue 321582](https://github.com/lefttosolve2/open-math-agents/issues/321582)
on 19 December 2026 Cameron-Lyons reported that the Erdős file passed
the project's Lean check with only the three standard axioms. Neither
Lean development was built or replayed here.

**Attribution.** Both submissions name Codex and GPT-6.3 Astra. The
author credits Katsurado with the coordinate and triangle construction
and alinamuliak with suggesting an estimate for the X-ray transform.
