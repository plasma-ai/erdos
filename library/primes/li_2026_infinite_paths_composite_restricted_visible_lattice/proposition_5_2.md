---
name: primes/li_2026_infinite_paths_composite_restricted_visible_lattice/proposition_5_2
title: Proposition 5.2 on polynomial zeros along unsafe crossings
desc: |
  Every sufficiently tall vertical crossing of unsafe sites,
  allowing diagonal steps, hits a zero of an integer polynomial
  of bounded degree and height, with the same result for wide
  horizontal crossings.
created: 2026-12-22T05:08:11Z
updated: 2026-12-22T05:08:11Z
---

***

**Source.** Alex Chengyu Li, [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/_index|Infinite paths in the composite-restricted visible lattice]],
6 September 2026, Proposition 5.2 on p. 5, TeX lines 335–366.
The proof uses the estimates and parameters on p. 2 and Lemmas
3.1–3.2, 4.1–4.2 and 5.1 on pp. 3–5.

**Statement.** For sufficiently large $N$ set
$\ell=\log N$, $L=\log\ell$, $u=1000L$, $z=N^{1/u}$,
$d=\lceil4u\rceil$ and $\mathcal H_N=\lceil\exp(L^6)\rceil$.
Call a site unsafe if its coordinates have a common prime divisor
or are both prime. In a lattice rectangle $I\times J$ inside
$[N/2,4N]^2$, suppose $|J|\ge N^{9/10}$, counting rows. A path of
unsafe sites in the rectangle joining bottom to top by horizontal,
vertical or diagonal unit lattice steps contains a point $(x_0,y_0)$
with

$$
F(x_0,y_0)=0,\qquad 0\ne F\in\mathbb Z[X,Y],\qquad
\deg F\le d,\qquad \operatorname{ht}(F)\le\mathcal H_N.
$$

Degree is total degree, and height is the largest absolute
coefficient. The same holds for a left-to-right crossing when
$|I|\ge N^{9/10}$.

**Rows and columns.** The sieve in §3 gives at least
$|J|/(100(\log z)^2)$ composite row indices with no prime divisor
at most $z$. One block of $B=\lceil10^4\ell^2\rceil$ rows contains
at least $50u^2$ such indices, enough to choose
$r=\binom{d+2}{2}-1$ of them. They are pairwise coprime because a
shared prime would divide a positive difference less than $B<z$.

Collect the $k=O(\ell^3)$ distinct prime divisors of all rows in the
block. For a prime $q$ outside this set among the first $k+1$ primes,
choose columns $qa$ with $a>1$ coprime to all the collected primes.
The gap estimate below, scaled by $q$, costs
$O(\ell^9(\log\ell)^5)=o(\ell^{11})$. Thus safe columns across the
whole block occur within $D=\lceil\ell^{11}\rceil$ on both sides
of any given horizontal position in $[N/2,4N]$. Take the last visit
to the bottom row before the first visit to the top row of this
block. The intervening path cannot skip either safe column flanking
its starting point or leave the block. At a site in each chosen row
a distinct prime $q_i>z$ divides both coordinates, since the row
index is composite.

**Interpolation.** Measure offsets from the initial site $(x_0,y_0)$
of this path segment. They have absolute coordinates at most
$R=2D+B$. Evaluating all $r+1$ monomials of degree at most $d$ at
the $r$ offsets gives an integer matrix. Adjoin one column to a
nonsingular minor of maximal rank. Its signed deletion minors give
a nonzero kernel vector after extension by zeros, even if the rank
is below $r$. The resulting polynomial $H$ vanishes at all offsets
and has height at most $r!R^{dr}$.

Each offset equals $(-x_0,-y_0)$ modulo its $q_i$. Thus
$\prod_i q_i$ divides $H(-x_0,-y_0)$. Its logarithm exceeds
$(r/u)\ell\ge2d\ell$, whereas a nonzero evaluation would have
logarithmic size at most $d\ell+O(L^4)$. Hence the evaluation
vanishes. Taking $F(X,Y)=H(-X,-Y)$ preserves the height, whose
logarithm is $O(L^4)<L^6$ eventually.

**External estimates.** The prime number theorem and Mertens'
product theorem give the inputs to (2) and $p_k=O(k\log(k+1))$.
Li cites [Rosser and Schoenfeld](https://doi.org/10.1215/ijm/1255631807).
For (3) he cites [Vaughan](https://doi.org/10.1017/S0013091500026560),
p. 329. For an absolute $C$, every interval of at least
$\lceil C(k+1)^2\log^4(k+2)\rceil$ consecutive integers must contain
an integer coprime to the product of any specified $k$ primes.
The proof needs this for an arbitrary set, including the entire
collection of block primes.

**Bears on.** This controls the obstructions to the safe crossings
used in [[primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1|Theorem 1.1]]
for [[../wiki/problems/primes/E1212/_index|Problem 1212]].

**Read status.** Proof verified in the
[[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/report|written review]]
with a passing [[../wiki/problems/primes/E1212/claims/evidence/verify/whole_claim/grade|independent grade]].
The three external inputs were assumed at statement depth. The
report derives the remaining estimates and checks their uniformity.
It restricts (7) to $h>0$, as used, and replaces the strict lower
endpoint in the proof of Lemma 3.1 by $t\ge N/2>2z$. The cited
journal articles were outside the reading set.
