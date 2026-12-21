---
name: distance_problems/radoff_2026_two_rare_distances_among_eleven_points_plane/theorem
title: Radoff's theorem on eleven points
desc: |
  The note claims that at least two distinct distances occur between one
  and eleven times each in every eleven-point planar set.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/radoff_2026_two_rare_distances_among_eleven_points_plane/_index|Jon Radoff]],
[version 1.0.0](https://doi.org/10.5281/zenodo.24697475),
`note/erdos132-n11.md`, Section 1, Theorem.

**Statement.** For every set $A\subset\mathbb R^2$ with $|A|=11$, at
least two distinct positive real numbers $d$ satisfy

$$
1\le |\{\{x,y\}:x,y\in A,\ |x-y|=d\}|\le11.
$$

**Proof.** Sections 2–7 distinguish the smallest size of a vertex cover
among the five distance graphs of a putative counterexample. A cover of
size two or three leaves nine or eight points with four distances.
The note uses
[[distance_problems/erdos_fishburn_1996_maximum_planar_sets_that_determine_k_distances/theorem_1|Erdős and Fishburn's classification]]
for nine points and reports a computation for eight points. It then
examines their extensions. When every cover has size at least four, the
remaining analysis uses the diameter graph and Gröbner bases. The proof
does not assume Wei's eleven-point classification.

**Read status.** Claims checked against Section 1. The reduction and case
structure were read, without verification of the computer calculations.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks this in its first question at $n=11$.
