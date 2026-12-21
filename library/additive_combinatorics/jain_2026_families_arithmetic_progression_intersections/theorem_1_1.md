---
name: additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/theorem_1_1
title: "Theorem 1.1 on the maximum for every positive integer"
desc: |
  Claims that the maximum is $\binom n2+\lceil n/4\rceil$ at every
  order $n\ge1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Samyak Jain,
[[additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/_index|version 3.7.2]],
Theorem 1.1 and (1), p. 1.

**Statement.** For a positive integer $n$ take families of distinct subsets
of $\{1,\ldots,n\}$ in which any two different members intersect in a
nonempty arithmetic progression. Singletons and pairs are progressions.
Jain states that the largest family has size

$$
\binom n2+\left\lceil\frac n4\right\rceil.
$$

**Proof pointer.** Section 2 gives the construction. Proposition 3.1 covers
$n\le20$ and $n\ge300$ in Lean. Proposition 4.1 uses a separate clique
certificate at $n=21$. For $22\le n\le299$ the argument chooses two points
whose smallest avoiding members are as large as possible, counts triples
belonging to only one member, and reduces the upper bound to the finite
comparisons of Proposition 9.1. The bibliography credits Yang for the
common-point bound and related counting methods.

**Read status.** Claims checked against the printed statement and definitions.
The outline on pp. 1–2 and the description of the formal split in Section 3
were read. Neither the proof nor the calculations were verified.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0272/_index|Problem 272]] with
  distinct
  sets for all $n\ge1$.
