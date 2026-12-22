# Mathematical subject for Problem 213

Frozen 2026-12-22T03:12:16Z. The verification guide is
`docs/verification.md`.

Source repository peilinliu66-dev/jsp-000197-lean at
`648c2def6664861711fe209fd20dc7be0a4e8ea0`.
The selected statements in `JSP197/Plane.lean` are

- `Erdos213.rational_bound` (lines 61–64)
- `Erdos213.eventually_impossible` (line 104)
- `Erdos213.erdos_213` (line 111)

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge imports Mathlib and uses placeholders for the proofs.

Source wiki/problems/distance_problems/E0213/_index.md lines 24–40

**Statement.** Let $n\geq 4$. Are there $n$ points in $\mathbb{R}^2$, no three
on a line and no four on a circle, such that all pairwise distances are
integers?

**Formulation.** The statement fixes $n\ge4$ and asks for $n$ points. The page
reads it as asking whether such a set exists for every $n\ge4$, the reading of
Erdős's 1983 lecture (Math. Chronicle 12 (1983), 35–54, p. 43, carded as
[[../library/distance_problems/erdos_1983_combinatorial_problems_geometry/_index|erdos_1983_combinatorial_problems_geometry]]),
which asks for $n$ points in general position and records that the case $n=5$
was settled and the general case, even $n=6$, was open, and the reading of the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/213.lean),
which quantifies over all $n\ge4$. Under this reading a construction answers
single instances yes, and a uniform bound on the size of such sets would
answer no. The property passes to subsets: a subset of a set with no three
points on a line, no four on a circle and all distances integers keeps all
three properties, so a construction for $n$ points answers every smaller
$n\ge4$ as well.

Source wiki/problems/distance_problems/E0213/claims/2026_12_12_liu.md lines 34–38

**Claim.** Peilin Liu claims that one constant bounds the size of every
planar set with integral pairwise distances, no three points collinear
and no four concyclic. Thus the answer to
[[problems/distance_problems/E0213/_index|Problem 213]] would be no
for all sufficiently large $n$. No value of the constant is given.

Source library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound.md lines 19–24

## Statement

Liu states that some $N\in\mathbb N$ satisfies $|S|<N$ for every finite
$S\subseteq\mathbb R^2$ with rational distances between distinct points,
no collinear triple of distinct points and no four-element subset on a
circle.

Source library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213.md lines 19–25

## Statement

Let $P(n)$ say there is a finite subset of the real Euclidean plane
of cardinality $n$ with no three distinct points collinear, no four
concyclic and integral distances between every pair of distinct points.
The theorem states $\neg(\forall n\in\mathbb N,\ n\ge4\Rightarrow P(n))$
without any hypothesis.
