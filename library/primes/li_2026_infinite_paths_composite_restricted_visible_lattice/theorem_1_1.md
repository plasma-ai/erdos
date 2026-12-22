---
name: primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1
title: Theorem 1.1 on the limiting directions of infinite paths
desc: |
  For almost every $\alpha\in(4/3,5/3)$ a simple ray with
  $x_t/y_t\to\alpha$ stays among visible points with coordinates
  greater than one and at least one composite coordinate.
created: 2026-12-22T05:08:11Z
updated: 2026-12-22T05:08:11Z
---

***

**Source.** Alex Chengyu Li, [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/_index|Infinite paths in the composite-restricted visible lattice]],
6 September 2026. Theorem 1.1 is on p. 1, TeX lines 68–75.
Its proof on pp. 6–7, lines 440–505, uses §§2–6 on pp. 2–6.

**Statement.** A site $(x,y)\in\mathbb N^2$ is safe when $x,y>1$,
$\gcd(x,y)=1$ and at least one coordinate is composite. Join safe
sites at Euclidean distance one. For Lebesgue-almost every
$\alpha\in(4/3,5/3)$ this graph contains an infinite simple path
$(x_t,y_t)_{t\ge0}$ with $x_t/y_t\to\alpha$. The path and its
starting point may depend on $\alpha$.

**Excluding the obstructions.** If a rectangle lacks a safe
horizontal crossing, Lemma 2.1 supplies a vertical crossing of
unsafe sites allowing diagonal steps. The converse holds, and the
two orientations can be exchanged. In $[N/2,4N]^2$ a vertical
obstruction spanning at least $N^{9/10}$ rows, or a horizontal one
spanning that many columns, contains a polynomial zero by
[[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/proposition_5_2|Proposition 5.2]].

Put $N=2^j$, $L=\log\log N$, $d=\lceil4000L\rceil$,
$\mathcal H_N=\lceil\exp(L^6)\rceil$ and
$\rho_N=\exp(-\log N/(20000L))$. For every nonzero univariate
integer polynomial of degree at most $d$ and height at most
$\mathcal H_N$, take the intervals of radius $4\rho_N$ around
the real parts of all its roots. The total length is at most

$$
8\rho_N d(2\mathcal H_N+1)^{d+1}.
$$

Its logarithm is bounded above by
$-\log N/(20000L)+O(L^7)$, so the lengths are summable over $j$.
Almost every $\alpha$ avoids all these intervals at every
sufficiently large scale.

Suppose a polynomial $F$ from Proposition 5.2 vanishes at a site
with $|x/y-\alpha|\le\rho_N$ in the square. Evaluate its highest
degree homogeneous part at $(T,1)$ to obtain a nonzero polynomial
$f(T)$. At $w=x/y$ the lower-degree terms force $|f(w)|\le N^{-1/2}$.
But every root lies at distance at least $3\rho_N$ from $w$ and
the leading coefficient is a nonzero integer. Hence
$|f(w)|\ge\rho_N^d\ge N^{-1/4}$, also when $f$ is constant.
This excludes the obstruction even when the choice of $F$ depends
on $\alpha$ (Lemma 6.1 and Corollary 6.2).

**Joining the crossings.** At scale $N$ use squares centered at
$(\lfloor\alpha t\rfloor,t)$ for heights from $N$ to $2N$, with
half-side $h_j=\lfloor N\rho_N/100\rfloor$ and successive heights
at most $h_j/10$ apart. Horizontal safe crossings in these squares
are joined by vertical safe crossings in overlapping rectangles.
At height $2N$ the two successive scales have a common center.
The joining rectangle has the horizontal interval of the smaller
square and vertical interval of the larger. Its width in sites
$2h_j+1$ exceeds $(2N)^{9/10}$ at the larger scale. The intersection
argument uses subpaths between boundary visits and allows returns.

The union is connected and unbounded. Simple finite paths in this
union from a fixed vertex form a finitely branching tree of unbounded
depth, giving a ray. Every finite collection of early scales contains
only finitely many vertices. The ray eventually avoids all of them,
and the remaining ratio errors tend uniformly to zero.

**Bears on.** The direction interval has positive measure, so at
least one such path exists. Distinct vertices imply escape from
every bounded region. This answers
[[../wiki/problems/primes/E1212/_index|Problem 1212]].
[[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/corollary_7_1|Corollary 7.1]]
also gives two infinite components after any finite vertex deletion.

**Read status.** Proof verified in the
[[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/grade|independent grade]].
The assessment assumes the prime number theorem, Mertens' product
theorem and the uniform Jacobsthal bound (3) for arbitrary sets of
primes at statement depth. In §3 it uses (7) only for $h>0$ and the
lower endpoint $t\ge N/2>2z$. Neither monotonicity nor bounded
straight runs follow from this construction.
