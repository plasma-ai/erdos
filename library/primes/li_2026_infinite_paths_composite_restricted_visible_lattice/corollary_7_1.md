---
name: primes/li_2026_infinite_paths_composite_restricted_visible_lattice/corollary_7_1
title: Corollary 7.1 on infinite components after finite deletions
desc: |
  Removing finitely many vertices from the composite-restricted
  visible lattice leaves an infinite component on each side of
  the diagonal.
created: 2026-12-22T05:08:11Z
updated: 2026-12-22T05:08:11Z
---

***

**Source.** Alex Chengyu Li, [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/_index|Infinite paths in the composite-restricted visible lattice]],
6 September 2026, Corollary 7.1, p. 7, TeX lines 507–518.

**Statement.** Join coprime pairs $(x,y)$ of integers greater than
one at Euclidean distance one, retaining only pairs with at least
one composite coordinate. This graph has an infinite component in
$x>y$ and one in $x<y$. Both regions still contain an infinite
component after removing any finite set of vertices.

**Proof.** Take a ray from
[[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1|Theorem 1.1]].
Its limiting coordinate ratio exceeds one, so a tail lies in $x>y$.
Transposing the coordinates gives a ray in $x<y$. Each edge changes
$x-y$ by one in absolute value, and no diagonal point is allowed.
Thus the two rays lie in different components. Since their vertices
do not repeat, each has a tail disjoint from the deleted set.

**Bears on.** For [[../wiki/problems/primes/E1212/_index|Problem 1212]]
the conclusion gives at least two infinite components, with no
assertion of uniqueness on either side.

**Read status.** Proof verified in the
[[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/grade|independent grade]].
This deduction uses Theorem 1.1 with its stated prime estimates and
requires no further external premise.
