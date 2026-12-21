---
name: problems/distance_problems/E0100
title: Problem 100
desc: |
  Asks whether $n$ points in the plane whose pairwise distances are at least
  $1$, and whose distinct distances differ by at least $1$, must have diameter
  $\gg n$.
tags:
- Geometry
- Distances
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 100

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0100/claims/_index|claims/]]: The 1 claim page of Problem 100. The problem's standing derives from it.

***

**Statement.** Let $A$ be a set of $n$ points in $\mathbb{R}^2$ such that all
pairwise distances are at least $1$ and if two distinct distances differ then
they differ by at least $1$. Is the diameter of $A$ $\gg n$?

**Status.** Liam Kruer and Jensen Kohlmeyer, under the handle
[[problems/distance_problems/E0100/claims/2026_12_10_jenw1n|JenW1N]],
claim a linear lower bound for all sets satisfying the two conditions.

**Source.** [erdosproblems.com/100](https://www.erdosproblems.com/100), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #100,
https://www.erdosproblems.com/100.

**References.**

- [GuKa15] Guth, Larry and Katz, Nets Hawk, On the Erdős distinct distances
  problem in the plane. Ann. of Math. (2) (2015), 155-190.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/100.lean).
[[../library/distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/target|JenW1N's Lean submission]]
claims the main statement. Left to Solve records formalizations of the
[Kanold](https://lefttosolve.com/p/Erdos100.erdos_100.variants.kanold)
and [Guth–Katz](https://lefttosolve.com/p/Erdos100.erdos_100.variants.guth_katz)
bounds.

## Current assessment

The separation assumptions imply that the diameter is at least the number
of distinct positive distances. The general distinct-distance bound gives
$\gg n/\log n$ this way. JenW1N claims to remove the logarithmic loss by
choosing a subset maximizing cardinality divided by the larger of one and
its diameter. The visible argument reduces the question to a uniform
bound on that ratio. A linear bound would have the right order, since
$n$ consecutive integer points on the $x$-axis have diameter $n-1$.

The search of 20 December 2026 covered the cited sources, Palomar and the
erdosproblems.ai discussion. The Conjectures.io statement and opening
reductions were read, and the special cases below were read in abstracts.
No new proof was checked in full or replayed here.

## Known Results

[[../library/distance_problems/erdos_1985_problems_results_combinatorial_geometry/_index|Erdős's 1985 survey]]
(Section VI, no. 5, p. 9) credits Kanold with the lower bound
$\gg n^{3/4}$. The stronger bound $\gg n/\log n$ follows from
[[../library/distance_problems/guth_2015_erdos_distinct_distance_problem_plane/theorem_1_1|Guth and Katz, Theorem 1.1]].

[Seiichi Iwama](https://doi.org/10.5281/zenodo.24687738) claims linear
bounds for sets of positive density in a Cartesian product and for sets
containing a pair at distance one. Iwama also reports an improvement
on Altman's $n/2$ bound in strictly convex position. For $m$ distinct
horizontal and $k$ distinct vertical coordinates,
[Yi Yu](https://doi.org/10.5281/zenodo.24714187) claims a diameter of at
least $\delta n-2\sqrt{\delta n}$ with $\delta=n/(mk)$, and gives a
[strip version](https://doi.org/10.5281/zenodo.24729420) for fixed width
below $1/2$. Yu also claims the stronger bound
[$n-1$ for nearly concyclic sets](https://doi.org/10.5281/zenodo.24729679)
when $n\ge1024$ and at least $8n/9$ points lie on a circle.

## Route analysis

The [[research/distance_multiplicity_interfaces/counts|Distance counts,
multiplicities and pinned occupancy]] account records the following scope. If
$D$ is the number of distinct positive distance values and consecutive values
are separated by at least one, the diameter is at least $D$. The held general
bound gives only order $n/\log n$ through this argument.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/guth_2015_erdos_distinct_distance_problem_plane/_index|guth_2015_erdos_distinct_distance_problem_plane]]
- [[../library/distance_problems/guth_2015_erdos_distinct_distance_problem_plane/theorem_1_1|guth_2015_erdos_distinct_distance_problem_plane / theorem_1_1]]
- [[../library/distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/_index|jenw1n_2026_lean_proof_erdos_problem_100]]
- [[../library/distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/target|jenw1n_2026_lean_proof_erdos_problem_100 / target]]

<!-- END problem library links -->
