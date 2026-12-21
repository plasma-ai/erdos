# Mathematical subject

Frozen 2026-12-20T03:57:58Z.

## wiki/problems/factorials_binomials/E0373/_index.md

**Statement.** Show that the equation

$$
n! = a_1!a_2!\cdots a_k!,
$$

with $n-1>a_1\geq a_2\geq \cdots \geq a_k\geq 2$, has only finitely many
solutions.

## wiki/problems/factorials_binomials/E0373/claims/2026_12_18_hartley.md

**Claim.** Jonathan S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers* (preprint, dated 17
December 2026), states two results on the equation of
[[problems/factorials_binomials/E0373/_index|Problem 373]] with two factorials
on the right.

- Corollary 8.7: $a!\,b!=c!$ has only finitely many solutions with
  $2\le a\le b\le c-2$.
- Corollary E: if $a!\,b!=c!$ with $1\le a\le b\le c-2$ and $c-b\le4$, then
  $(a,b,c)=(6,7,10)$.

Both are recorded from the paper on the library page
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|corollary_8_7]].
The argument for Corollary 8.7 puts $k=c-b$, so that $a!$ is a product of $k$
consecutive integers. Comparing sizes gives $k<a$ and $k\le(a-k)\log_2a$. The
paper's bound for the least spread of a product of distinct integers equal to
a factorial would give $a-k<3\log_2a$ for large $a$. Together these bound
$a$, and then $b$ and $c$. Corollary E is separate: it follows from the
paper's lists of the factorials that are a square less one or a product of two
or three consecutive integers.

**Covers.** The case $k=2$ of the problem, $n!=a_1!\,a_2!$ with
$n-1>a_1\ge a_2\ge2$: finiteness of all its solutions, with no explicit bound
on them, and the one solution with $n-a_1\le4$. It says nothing about three or
more factorials on the right, so it does not settle the problem.

## library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7.md

## Statement

**Corollary 8.7** (p. 16). Only finitely many triples of integers with
$2\le a\le b\le c-2$ satisfy $a!\,b!=c!$. No bound on them is given.

**Corollary E** (p. 3) is a separate statement on the same equation: among
the triples with $1\le a\le b\le c-2$ and $c-b\le4$, the only solution is
$(a,b,c)=(6,7,10)$.

Corollary 8.7 is the case $k=2$ of
[[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]], which asks
for finiteness of $n!=a_1!\cdots a_k!$ with $n-1>a_1\ge\cdots\ge a_k\ge2$ for
every number of factors. The paper says (p. 16) that the problem with three or
more factorials on the right does not reduce to a single window in this way,
and that the corollary gives no usable explicit bound, since its Theorem J(b)
has no threshold. It does not present the result as first: it says that
Prizmic and max-otc have derived all of Problem 373 in Lean from the proof of
the abc conjecture in OpenAI's development, through Luca's deduction.
