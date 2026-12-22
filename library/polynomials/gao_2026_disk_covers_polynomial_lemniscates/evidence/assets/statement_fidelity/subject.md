# Mathematical subject for Problem 509

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-19-000181-v1, Leo66Gao/erdos509-palomar at 54ebacfd169df0bb6e1002b40183d8d706f95416, archive member Challenge.lean.
Targets Erdos509.erdos_509, Erdos509.erdos_509_finite, Erdos509.erdos_509_sharp.

**Statement.** Let $f(z)\in\mathbb{C}[z]$ be a monic non-constant polynomial.
Can the set

$$
\{ z\in \mathbb{C} : \lvert f(z)\rvert \leq 1\}
$$

be covered by a set of circles the sum of whose radii is $\leq 2$?

**Claim.** Leo Gao claims that for every monic complex polynomial $f$ of
degree $n\ge1$, at most $n$ closed disks of positive radii summing to at
most $2$ cover $\{z:|f(z)|\le1\}$. Gao also claims uniform sharpness.

# erdos_509_finite

## Statement

For every monic $f\in\mathbb C[z]$ of degree $n\ge1$,
Gao
claims that there are $k\le n$ centers $c_i\in\mathbb C$ and radii $r_i>0$
with

$$
\{z:|f(z)|\le1\}\subseteq\bigcup_{i=1}^k\{z:|z-c_i|\le r_i\},
\qquad \sum_{i=1}^k r_i\le2.
$$

# erdos_509_sharp

## Statement

For each real $b<2$,
Gao
claims that some nonconstant monic $f\in\mathbb C[z]$ has the following
property. No family of closed disks with positive summable radii of sum
at most $b$ covers $\{z:|f(z)|\le1\}$. The index set can be arbitrary.
