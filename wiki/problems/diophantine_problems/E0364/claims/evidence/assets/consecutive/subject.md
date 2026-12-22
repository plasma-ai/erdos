# Problem 364 · a consequence of the product theorem

Frozen 2026-12-22 08:14:37 UTC. The review covered the whole written
deduction and its application to the Statement. The materials were
this subject, the first page of An's paper and `docs/verification.md`.
There are no native L-claims.

## wiki/problems/diophantine_problems/E0364/_index.md (lines 25–26)

**Statement.** Are there any triples of consecutive positive integers all of
which are powerful (i.e. if $p\mid n$ then $p^2\mid n$)?

## Exact subject

There is no triple of consecutive positive integers all of whose
members are powerful. Here $p$ ranges over primes.

**Proof.** If $a,a+1,a+2$ are powerful, with $a\ge1$, their product
$B=a(a+1)(a+2)$ is powerful. Indeed any prime $p$ dividing $B$
divides at least one of the three factors. Its square then divides
that factor, hence divides $B$. But Theorem 1 of Xiru An with $k=3$
gives a prime dividing $B$ exactly once. This is a contradiction.

## External input

Xiru An, [*Powerful products of consecutive integers*](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/fa8a96390240e6954f7cbcb3d6704800e3310b6e/Erdos-137.pdf),
15 December 2026, p. 1, Theorem 1. `An-p1.pdf` is a reading copy of
the first page of that edition, not held as a separate library file.
The permanent source locators are
`library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1.md`
and `wiki/problems/diophantine_problems/E0137/claims/2026_12_15_an.md`
for Theorem 1 and its use in Problem 137. The premise at statement depth
is that for every integer $a\ge1$ and every integer $k\ge3$ the product
$\prod_{i=0}^{k-1}(a+i)$ has a prime divisor of multiplicity one.
At $k=3$ An uses the spectral estimate of Theorem 10.2 of OpenAI's
*Absolute spectral height inequalities on the projective line*, and
local estimates and geometry from the paper on powerful progressions,
both unrefereed. The cited edition identifies the dependence on p. 1.
No exclusion of powerful progressions or answer to Problem 364 is a
separate premise.

## Scope

The charge was to refute the deduction, checking the external statement,
its application and the direction of implication. The proof of the
external input was outside the review. Its standing and independence
of the answer to Problem 364 required a separate check at integration.
The review excluded progressions of step two and separate proofs or
formalizations.
