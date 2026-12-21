---
name: distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_1
title: "Theorem 1: separated distances in five dimensions"
desc: |
  For all sufficiently large $n$, Tripodo claims a separated set of $n$
  points in $\mathbb R^5$ with diameter strictly below $0.85182n^2$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** John Tripodo,
[[distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/_index|Separated Euclidean distances in five dimensions]],
Hexagon 2612.00034v1, Theorem 1, p. 1.

**Statement.** For every sufficiently large integer $n$ the paper claims a
set $A\subset\mathbb R^5$ of size $n$ with

$$
\operatorname{diam} A<0.85182n^2.
$$

Every two distinct points are at distance greater than $1$. The lengths
of any two different unordered pairs of distinct points differ by more
than $1$, even when the pairs meet. The same examples embed isometrically
in every dimension $d\ge5$, giving a negative answer to
[[../wiki/problems/distance_problems/E0670/_index|Problem 670]].

**Proof pointer.** Sections 2–4 use one Singer difference set to mark two
arcs. Chords within the arcs inherit distinct differences. Perturbations
give a second set of labels for lengths between the arcs, in a separate
range. With the parameters in column A of Table 1, Section 4 takes the
first prime at least $n/0.98954$, deletes surplus points and bounds the
limiting upper coefficient by $0.834086/0.98954^2$. Appendix A supplies
the rational estimates.

**Read status.** Claims checked on 20 December 2026. Read Theorem 1 on
the print, the construction outline, the choice of cardinality and the
scope in Section 6. The numerical estimates were not verified. The
companion's grid theorems do not assert this coefficient.
