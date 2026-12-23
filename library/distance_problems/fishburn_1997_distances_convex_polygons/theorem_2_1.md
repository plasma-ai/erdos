---
name: distance_problems/fishburn_1997_distances_convex_polygons/theorem_2_1
title: Theorem 2.1 on the minimum sum of distinct-distance counts
desc: |
  For $3\le n\le8$, summing the number of distinct distances from each
  vertex of a convex $n$-gon gives at least $\binom n2$, and equality is
  attainable.
created: 2026-12-23T03:22:51Z
updated: 2026-12-23T03:22:51Z
---

***

**Source.** Peter Fishburn,
[[distance_problems/fishburn_1997_distances_convex_polygons/_index|Distances in Convex Polygons]],
first edition (1997), conjecture C4 on
[p. 285](https://books.google.com/books?id=NTz8CAAAQBAJ&pg=PA285) and
Theorem 2.1 on [p. 287](https://books.google.com/books?id=NTz8CAAAQBAJ&pg=PA287).

## Statement

For a vertex $x$ of a convex polygon $C$ in the Euclidean plane, let $t(x)$
count the distinct distances from $x$ to the other vertices. Write $T(C)$
for the sum of $t(x)$ over the vertices and $T_n$ for the minimum of $T(C)$
over convex $n$-gons. The part of Theorem 2.1 concerning C4 gives

$$
T_n=\binom n2\qquad (3\le n\le8).
$$

## Proof pointer

The second edition (2013) states the result as Theorem 3 on
[p. 486](https://books.google.com/books?id=onG8BAAAQBAJ&pg=PA486).
Fishburn concludes that $T_8=28$ on
[p. 489](https://books.google.com/books?id=onG8BAAAQBAJ&pg=PA489)
and omits details of the case analysis.

**Read status.** Claims checked. The first-edition reading covers the
definition and statement on pp. 285 and 287. The proof pointer for the
octagon case comes from the second edition alone. The proof has not been
reconstructed here.

## Bears on

- [[../wiki/problems/distance_problems/E0982/_index|Problem 982]] uses only
  the lower bound. Some vertex has at least the average count, hence at
  least $\lceil(n-1)/2\rceil=\lfloor n/2\rfloor$ distinct distances.
