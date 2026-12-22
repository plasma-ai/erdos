# Mathematical subject for Problem 132

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-16-000044-v1, shijc25/erdos-132 at 519fddb2469c379ae39587757c440c29cdd1ee7a, archive member Challenge.lean.
Targets Erdos132.First.erdos132_first, OMA.S_erdos_132.tendsto_minRareCount_atTop, OMA.S_erdos_132.main.

**Statement.** Let $A\subset \mathbb{R}^2$ be a set of $n$ points. Must there be
two distances which occur at least once but between at most $n$ pairs of points?
Must the number of such distances $\to \infty$ as $n\to \infty$?

**Statement (modified).** Let $A\subset \mathbb{R}^2$ be a set of $n\geq 5$
points. Must there be two distances which occur at least once but between at
most $n$ pairs of points? Must the number of such distances $\to \infty$ as
$n\to \infty$?

**Claim.** Jiacheng Shi claims both parts of the modified
Problem 132.
Every planar set of $n\ge5$ points determines a distance below its
diameter occurring between one and $n$ unordered pairs. This gives two
rare distances including the diameter.
For each $k\ge1$ all sufficiently large sets have at least $k$ rare
distances.

# main

**Statement.** For a finite set $A$ in the Euclidean plane, form the
set of distances between distinct points. Keep those for which half the
number of ordered pairs at that distance is between $1$ and $|A|$,
inclusive. Let $r(A)$ count the retained distances and $f(n)$ be the
infimum in $\mathbb N$ of $r(A)$ over sets of cardinality $n$. The
declaration states both

$$
\forall A,\quad |A|\ge5\ \Longrightarrow\ r(A)\ge2,
\qquad
\lim_{n\to\infty} f(n)=+\infty.
$$

# theorem_1_1

**Statement.** Let $X$ be any set of $n\ge5$ points in the Euclidean plane.
Shi claims that some $d$ strictly between zero and the diameter of $X$
occurs as the distance of between one and $n$ unordered pairs of points
of $X$.

# theorem_1_2

**Statement.** For every positive integer $k$, Shi claims there is an
$N(k)$ such that every set $X$ of $n\ge N(k)$ points in the Euclidean
plane determines at least $k$ different positive distances each attained
by at most $n$ unordered pairs. Equivalently, the minimum number of such
distances over all $n$-point sets tends to infinity.
