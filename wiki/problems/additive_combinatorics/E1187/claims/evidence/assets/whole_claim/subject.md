# Mathematical subject for Problem 1187

Frozen 2026-12-22 00:30 UTC.

# wiki/problems/additive_combinatorics/E1187/_index.md

**Statement.** Let $k\geq 3$. Is it true that, in any finite colouring of the
integers, there are monochromatic arithmetic progressions of primes of length
$k$?

Are there monochromatic arithmetic progressions of length $k$ whose common
difference is a prime?

**Formulation.** The second question is read, as the erdosproblems.com
commentary and the formal-conjectures statement read it, with the first
question's quantifier: whether, for $k\ge3$, every finite coloring of the
integers has a monochromatic $k$-term progression whose common difference is a
prime. Read as asking about some coloring, it would be trivially yes (one
color).

# wiki/problems/additive_combinatorics/E1187/claims/2026_04_08_bloom.md

**Claim.** The second question of
[[problems/additive_combinatorics/E1187/_index|Problem 1187]] is answered
no: there is a coloring of the integers with finitely many colors in which
no monochromatic $k$-term arithmetic progression, $k\ge3$, has a prime
common difference. Color each integer by its residue modulo $4$: two
integers of one color differ by a multiple of $4$, which is never prime, so
no color class even holds a pair with prime difference. With two colors,
give the residues $0,1$ one color and $2,3$ the other: a $3$-term
progression $a,a+p,a+2p$ with $p$ prime has $p$ odd, since a difference of
$2$ joins the two classes, and then $a+2p\equiv a+2\pmod 4$ lies in the
other class, so no monochromatic progression of three or more terms has a
prime common difference. Both colorings are erdosproblems.com's, restated here
in the words of this compilation.
