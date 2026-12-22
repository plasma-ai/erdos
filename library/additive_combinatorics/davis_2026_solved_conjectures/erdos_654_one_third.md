---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third
title: A positive gap above one third for pinned distances
desc: |
  Codex proves that if no four points of a sufficiently large planar set
  lie on a circle, the mean number of distinct positive distances from a
  point exceeds one third of the size of the set by a fixed proportion.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** Codex, in the WadeDavis research session, in
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[A positive gap for pinned distances with arbitrary collinearities](https://github.com/1337isnot1337/solved-conjectures/blob/a686a1a98daca0a9de3dc8072aae5848d7dd1aa1/results/erdos-general-position-pinned-distances/ARBITRARY-COLLINEARITIES.md),
opening theorem, merged by Wade Davis in
[pull request 968](https://github.com/1337isnot1337/solved-conjectures/pull/968)
on 27 November 2026 UTC. The
[2 December text](https://github.com/1337isnot1337/solved-conjectures/blob/3456562bf6997ea7fb9ecf439e1670c872ece665/results/erdos-general-position-pinned-distances/ARBITRARY-COLLINEARITIES.md)
gives the descent used in
[`ErdosPinnedDistances.erdos_654_one_third`](https://github.com/1337isnot1337/solved-conjectures/blob/3456562bf6997ea7fb9ecf439e1670c872ece665/lean/Conjectures/ErdosPinnedDistanceTheorem.lean).
The repository's `LICENSE` gives the MIT license. The statement comparison
credits Formal Conjectures under Apache-2.0.

**Statement.** For some absolute $c>0$ and $N$, let $P$ be any set of
$n\ge N$ points in the Euclidean plane with at most three points on each
circle, whatever its center. Write $d(x)$ for the number of distinct values
of $|x-y|$ as $y$ ranges over $P\setminus\{x\}$. Then

$$
\sum_{x\in P} d(x)>(1/3+c)n^2,\qquad
\max_{x\in P}d(x)>(1/3+c)n.
$$

There is no restriction on collinearities. The second inequality answers
the one-third question of
[[../wiki/problems/distance_problems/E0654/_index|Problem 654]].

**Proof pointer.** If the sum approaches $n^2/3$, all but $o(n^2)$ ordered
pairs must belong to classes of three sites at equal distance from the
first point. Bounds on incidences with perpendicular bisectors and a
sampling argument force many vertices on the convex hull of a random
sample. This gives a chain of positive mass in the limiting projection
ranks. In “Descent inside rank intervals” repeated rescaling shrinks
the rank intervals until the chain carries at least $1-1/10000$ of the
resulting mass, contradicting Appendix C. Averaging gives the bound at
a single point with the same constants.

**Scope of the proof.** The finite estimate in Appendix B bounds the
number of target lines $q$ and requires a nonempty family of source
lines. With $p=0$ source lines, the lower bound on the number of
reflected pairs and the upper bound on parallel source pairs would
both allow arbitrary $q$. In Appendix C each family carries at least
$un$ sites for a fixed $u>0$. By Appendix A the largest line population
on the sequence in question is $s_n=o(n)$. Hence each family has at
least $un/s_n$ lines, and both line counts tend to infinity.

**Read status.** Proof verified for the written argument of 2 December
2026. The
[[../wiki/problems/distance_problems/E0654/evidence/verify/one_third/report|independent review]]
and
[[../wiki/problems/distance_problems/E0654/evidence/verify/one_third/grade|grade]]
of 22 December 2026 cover the mean and the deduction for one point.
The size comparison in Appendix C uses only the constant weight and
the weight depending on the pin and the common radius. Both take the
same value for all three bases and change by a bounded factor when the
pin and a base exchange roles.

**Formalization.** The Lean definitions, concluding proof and
[comparison with Formal Conjectures](https://github.com/1337isnot1337/solved-conjectures/blob/7ab4f7d8784064866316540d42d7ca482fd7b85b/results/erdos-general-position-pinned-distances/verification/complete/MissionMatch.lean)
were read without a build or replay. The Lean argument uses
`noFour_meanGap` for the sum and `large_pin_of_mean` for the point.
