---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_1
title: "Theorem 1.1 on a rare distance below the diameter"
desc: |
  Shi claims that every $n$-point planar set with $n\ge5$ determines a
  distance below its diameter attained by at most $n$ pairs.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/_index|Jiacheng Shi]],
[version 1.0.0](https://github.com/shijc25/erdos-132/blob/v1.0.0/paper/main.pdf),
p. 2, Theorem 1.1.

**Statement.** Let $X$ be any set of $n\ge5$ points in the Euclidean plane.
Shi claims that some $d$ strictly between zero and the diameter of $X$
occurs as the distance of between one and $n$ unordered pairs of points
of $X$. The diameter itself also occurs at most $n$ times by
Hopf–Pannwitz, so at least two distances are rare.

**Proof.** Sections 2–9 and Appendices A–D concern the finite assertion.
Assuming only the diameter is rare, the author first excludes cycles from
the graph of diameter pairs. In the forest case the argument counts pairs
at the two next largest lengths together. For the three largest distances
$D>s>t$ the split is at $D+t=2s$. The final configurations to exclude
involve a path of four diameter edges or three disjoint diameters with
three endpoints on a common circle.

**Read status.** Claims checked on p. 2 and against the finite assertion
in the
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/main|Lean theorem]].
The outline in Section 1.2 was read. The case analysis was not verified.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks this for $n\ge5$ in the modified
  first question.
