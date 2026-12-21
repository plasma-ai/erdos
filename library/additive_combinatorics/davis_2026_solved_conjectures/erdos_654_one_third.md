---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third
title: A positive gap above one third for pinned distances
desc: |
  Codex claims that if no four points of a sufficiently large planar set
  lie on a circle, the mean number of distinct positive distances from a
  point exceeds one third of the size of the set by a fixed proportion.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Codex, in the WadeDavis research session, in
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[A positive gap for pinned distances with arbitrary collinearities](https://github.com/1337isnot1337/solved-conjectures/blob/a686a1a98daca0a9de3dc8072aae5848d7dd1aa1/results/erdos-general-position-pinned-distances/ARBITRARY-COLLINEARITIES.md),
opening theorem, posted by Wade Davis in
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
of $|x-y|$ as $y$ ranges over $P\setminus\{x\}$. The claimed bounds are

$$
\sum_{x\in P} d(x)>(1/3+c)n^2,\qquad
\max_{x\in P}d(x)>(1/3+c)n.
$$

There is no restriction on collinearities. The second inequality answers
the one-third question of
[[../wiki/problems/distance_problems/E0654/_index|Problem 654]].

**Proof pointer.** If the sum approaches $n^2/3$, all but $o(n^2)$ ordered
pairs must belong to classes of three sites at equal distance from the
first point. The argument bounds incidences with perpendicular bisectors
and samples farthest points to obtain many vertices of a convex hull. The
section “Descent inside rank intervals” uses this to force intervals whose
width decreases geometrically despite a fixed positive lower bound.
`noFour_meanGap` gives the contradiction and `large_pin_of_mean` passes
from the sum to a point.

**Read status.** Claims checked on 20 December 2026. Read the two theorem
statements, parts of the incidence and sampling arguments, the Lean
definitions and concluding proof, and the
[comparison with Formal Conjectures](https://github.com/1337isnot1337/solved-conjectures/blob/7ab4f7d8784064866316540d42d7ca482fd7b85b/results/erdos-general-position-pinned-distances/verification/complete/MissionMatch.lean).
The proof was not verified or replayed here.
