---
name: distance_problems/fishburn_1997_distances_convex_polygons
title: Distances in Convex Polygons
desc: |
  Fishburn shows that for $3\le n\le8$ the minimum sum of the numbers of
  distinct distances from the vertices of a convex $n$-gon is $\binom n2$.
license: reserved
created: 2026-12-23T03:22:51Z
updated: 2026-12-23T03:22:51Z
---

# Distances in Convex Polygons

[[distance_problems/_index|..]]

[[distance_problems/fishburn_1997_distances_convex_polygons/theorem_2_1|theorem_2_1]]: For $3\le n\le8$, summing the number of distinct distances from each
vertex of a convex $n$-gon gives at least $\binom n2$, and equality is
attainable.

***

Peter Fishburn, *Distances in Convex Polygons*, in R. L. Graham and
J. Nešetřil (eds.), *The Mathematics of Paul Erdös II*, Algorithms and
Combinatorics 14, Springer (1997), pp. 284–293,
[first edition](https://doi.org/10.1007/978-3-642-60406-5_25).
The chapter appears in volume I of the
[second edition](https://doi.org/10.1007/978-1-4614-7258-2_30),
*The Mathematics of Paul Erdős I*, edited by R. Graham, J. Nešetřil and
S. Butler, Springer (2013), pp. 483–492.

Fishburn counts distinct distances separately at each vertex and adds the
counts. Conjecture C4 gives the minimum of this sum for each $n$. The
chapter also asks which polygons attain the minimum.
[[distance_problems/fishburn_1997_distances_convex_polygons/theorem_2_1|Theorem 2.1]]
gives C4 through $n=8$. The same result is Theorem 3 in the second edition.

**Bears on.** For [[../wiki/problems/distance_problems/E0982/_index|Problem 982]],
the lower bound on the sum gives a lower bound on the largest count at a
single vertex. In particular, some vertex of every convex octagon sees at
least four distinct distances.

**Read status.** Claims checked for C4 and its range on the printed pages
linked from the result page. The second edition omits details of the
octagon case analysis.

**Rights.** The Springer records for the
[first edition](https://link.springer.com/chapter/10.1007/978-3-642-60406-5_25)
and the
[second edition](https://link.springer.com/chapter/10.1007/978-1-4614-7258-2_30),
read 2026-12-23, give copyright notices for both editions and no open
license. No file of this source is held.
