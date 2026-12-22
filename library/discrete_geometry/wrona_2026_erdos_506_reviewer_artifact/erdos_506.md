---
name: discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/erdos_506
title: "Erdos506.erdos_506 on the minimum number of circles"
desc: |
  Wrona gives the minimum for noncollinear, nonconcyclic configurations
  of at least four points and expresses attainment by a least element.
created: 2026-12-22T04:52:36Z
updated: 2026-12-22T05:13:40Z
---

***

**Source.** [[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/_index|Rafal Wrona]],
20 August 2026,
[`Erdos506.erdos_506` in Canonical.lean](https://github.com/rafalwronapl/erdos506-review-package-2026-08-16/blob/f647646e77e48c10cf7928d5203214b520537506/formalization/Erdos506/Canonical.lean#L233-L265).

## Statement

For every integer $n\ge4$, take the set of numbers of distinct circles
through at least three points of an $n$-point set in the real plane,
as the set varies over those neither collinear nor concyclic. Its
least element is $8$, $11$ or $17$ at $n=6,7,8$, respectively, and
$1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ otherwise.

## Proof

For attainment, `V1.exists_v1_extremizer` supplies an admissible
configuration. Wrona passes from its indexed points to a finite set
and identifies the configuration's count with the number of distinct
circles through at least three points of the set. For the reverse
inequality he indexes an arbitrary eligible set by its own points,
applies `V1.circleCount_ge_v1Target` and transfers the count back.

**Scope.** This is the modified form of
[[../wiki/problems/discrete_geometry/E0506/_index|Problem 506]].
The least-element assertion includes existence of a minimizer.
It does not prescribe a configuration. It allows three collinear
points provided the whole set is neither collinear nor concyclic.
Every set of at most three points lies on a line or a circle.
For each $n\ge4$, placing $n-1$ points on a line and one off
it gives an admissible set. Thus the theorem covers every
eligible size.

**Read status.** Proof verified for the minimum and its attainment.
The [[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/replay_receipt|kernel replay]]
and
[[discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover `Erdos506.erdos_506`. The explicit
configurations reported in
[[../wiki/problems/discrete_geometry/E0506/claims/2026_08_20_wrona|Wrona's submission]]
and the manuscript proof fall outside these checks.
