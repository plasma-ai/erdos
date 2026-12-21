---
name: additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1
title: "Theorem 1.1 on the maximum for all orders"
desc: |
  States that the maximum for $n$ consecutive integers is
  $1+\binom n2+\lfloor(n-1)/4\rfloor$ for every $n\ge1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Devin O’Keefe,
[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/_index|Zenodo 25211062, version 1]],
Theorem 1.1, p. 2.

**Statement.** For an integer $n\ge1$ consider families of subsets of
$\{0,\ldots,n-1\}$ in which distinct members meet in a progression
$\{x+id:0\le i<k\}$ for integers $x,d,k$ with $d,k\ge1$. The paper
claims the largest size is

$$
1+\binom n2+\left\lfloor\frac{n-1}4\right\rfloor .
$$

Translation by one preserves the intersection condition.

**Proof pointer.** Section 2 gives Szabó's construction. Section 3, p. 6,
would exclude a family larger by one by first treating small orders,
families met by two points and those with a three-element member. Table 1
allocates the remaining cases by $n$ and minimum member size. The proof
uses counts of triples occurring in just one member and finite certificates
described in Section 12.

**Read status.** Claims checked against the printed statement and definitions.
The proof outline and assembly were read. Neither the full argument nor
the certificates were verified.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0272/_index|Problem 272]] at every
  positive order, by translation of the ground set.
