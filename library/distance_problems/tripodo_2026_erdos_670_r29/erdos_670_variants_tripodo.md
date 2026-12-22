---
name: distance_problems/tripodo_2026_erdos_670_r29/erdos_670_variants_tripodo
title: Erdos670.erdos_670.variants.tripodo
desc: |
  For arbitrarily large $n$, a set of $n$ points in $\mathbb R^{29}$
  has separated distances and diameter strictly below $(499/500)n^2$.
created: 2026-12-22T02:47:05Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[distance_problems/tripodo_2026_erdos_670_r29/_index|John Tripodo]],
`Solution.lean`, `Erdos670.erdos_670.variants.tripodo`, registered
version 1.

**Statement.** For every natural number $N$, some integer $n\ge N$
admits a set $A\subseteq\mathbb R^{29}$ of exactly $n$ points with
$\operatorname{diam} A<(499/500)n^2$. The lengths of any two different
unordered pairs of distinct points of $A$ differ by at least $1$, even
when the pairs share an endpoint.

**Relation to Theorem 1.4.** Take the cutoff $\max\{N,600\}$. The Lean
statement omits the explicit lower bound of $1$ on the minimum distance.
It follows for $n\ge3$ by choosing a third point $z$ for any two distinct
points $x,y$ and applying the reverse triangle inequality,

$$
1\le |d(x,z)-d(y,z)|\le d(x,y).
$$

**Proof pointer.** In `PrimeFirst.lean`, Tripodo chooses a large prime
$p$ and sets $k=\lfloor(p-1)/6\rfloor$. The six clusters in
`PointFamily.lean` have $k$ points each. In `FiniteAssembly.lean`,
`metric_properties` treats lengths within a cluster and lengths between
clusters separately, then checks the gap between the two ranges.
In `R29Endpoint.lean`, `r29_unbounded_counterexamples` gives an injective
family of $6k$ points and bounds the diameter by taking the largest
pair distance. In `Solution.lean`, `r29_sets_600` passes to the image
of that family, preserving its size.

**Read status.** Claims checked. The statement and the indicated steps
were read. The
[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/replay_receipt|kernel replay]]
and
[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the bound for arbitrarily large $n$.
The theorem does not assert that every sufficiently large $n$ works.

**Bears on.** These sets give the
[[distance_problems/tripodo_2026_erdos_670_r29/erdos_670|counterexample]]
to [[../wiki/problems/distance_problems/E0670/_index|Problem 670]] in a
single fixed dimension.
