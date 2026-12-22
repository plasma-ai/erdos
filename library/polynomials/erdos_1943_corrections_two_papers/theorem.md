---
name: polynomials/erdos_1943_corrections_two_papers/theorem
title: Theorem (p. 647). Absolute divergence at Chebyshev roots
desc: |
  At each fixed $x_0=\cos(\pi p/q)$ for odd $p,q$, some continuous
  function has Chebyshev interpolants whose absolute values at $x_0$
  tend to infinity.
created: 2026-12-22T04:32:44Z
updated: 2026-12-22T04:32:44Z
---

***

**Source.** The unnumbered theorem on p. 647 of P. Erdős,
[[polynomials/erdos_1943_corrections_two_papers/_index|Corrections to two of my papers]]
(1943).

**Statement and scope.** For interpolation at the $n$ roots of $T_n$,
the theorem states the existence of a continuous $f$ such that
$|L_nf(x_0)|\to\infty$ if $x_0=\cos(\pi p/q)$ with $p,q$ odd.
The application fixes $x_0$ first. The independent proof below allows
$f$ to depend on it and makes no assertion about one function working
simultaneously at all these points.

**Printed proof.** The
[[polynomials/erdos_1941_divergence_properties_lagrange_interpolation_parabolas/theorem_1|1941 theorem]]
asserted divergence to $+\infty$. Erdős disavows its proof and requires
distinct nodes in the separation lemma. Indeed $0$ occurs in both the
first and third grids. The correction introduces a choice of sign for
each term of the construction. Its last display bounds $|L_nf(x_0)|$
from above by the magnitude of the current contribution. That comparison
cannot transfer a lower bound to $|L_nf(x_0)|$.

## Independent argument for a fixed point

The following is a sketch of the reviewer's proof, which works for
$\alpha=a/q$ in lowest terms with $q$ odd, $0\le\alpha\le1$, and
$x_0=\cos(\pi\alpha)$. The numbers $|\cos(n\pi\alpha)|$ have a positive
lower bound by periodicity and parity. In the coordinate $t=\arccos x/\pi$
take the primitive nodes $m/(2n)$ with $(m,2n)=1$ and
$0<m-2n\alpha\le\sqrt n$, reversing the side at $\alpha=1$.
For all sufficiently large $n$, each absolute interpolation weight is
at least $c_\alpha/|m-2n\alpha|$, also at the endpoints by the cotangent
formula.

Let $M_n$ be their sum and $k$ the number of prime divisors of $2n$.
In an interval of length $H$ inclusion-exclusion gives a count within
$2^k$ of $H\prod_{p\mid 2n}(1-1/p)$. The product is at least $1/(k+1)$,
and $(k+1)!\le2n$ implies $k=o(\log n)$. Thus for $H\ge n^{1/4}$ the
count is at least $H/(2(k+1))$ eventually. Summing over disjoint bands
of distances $(H,2H]$ with $H$ doubling from $n^{1/4}$ up to
$\sqrt n/2$ gives $M_n\gg_\alpha\log n/(k+1)\to\infty$.

Center linear tents of radius $r_n=1/(64q^2n^4)$ at these nodes.
Each misses every earlier grid by the denominator bound on distances
between distinct rationals. For centers of orders $d\le n\le4q^2d^2$
the distance is at least $1/(2dn)>r_d+r_n$. For $n>4q^2d^2$ the
earlier center is at least $1/(2qd)$ from $\alpha$ and the later one
within $1/(4qd)$. Hence all supports are disjoint.

Give the tents height $M_n^{-1/2}$ times the sign of the corresponding
weight. Choose a common multiplier $+1$ or $-1$ on row $n$ to reinforce
the contribution of earlier tents at that row. Future tents miss its
grid. Disjointness bounds the uniform tail by
$\sup_{n>N}M_n^{-1/2}\to0$, giving a continuous sum. Its interpolants
satisfy $|L_nf(x_0)|\ge\sqrt{M_n}$ at every sufficiently large order.

**Read status.** Claims checked for the printed theorem on p. 647.
The
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
and its
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/grade|grade]]
verify the independent fixed-point deduction. Neither historical proof
was checked in full.

## Bears on

- [[../wiki/problems/polynomials/E1151/_index|Problem 1151]].
  Absolute divergence leaves no finite cluster value, as required for
  the empty set in
  [[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_1_1|Theorem 1.1(b) of the 2026 note]].
