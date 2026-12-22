# Problem 538 — fixed-cap order

Frozen 2026-12-22 05:25:53 UTC. The two formulations and claim below
are the supplied mathematical extracts of 2026-12-22 04:57:20 UTC.
The proof to examine is `derivation.md` in this packet, proposed for
`wiki/problems/integer_sequences/E0538/claims/evidence/assets/whole_claim/derivation.md`.
The full contract is `verification.md`, the supplied copy of
`docs/verification.md`.

## wiki/problems/integer_sequences/E0538/_index.md

**Statement.** Let $r\geq 2$ and suppose that $A\subseteq\{1,\ldots,N\}$ is such
that, for any $m$, there are at most $r$ solutions to $m=pa$ where $p$ is prime
and $a\in A$. Give the best possible upper bound for

$$
\sum_{n\in A}\frac{1}{n}.
$$

**Statement (modified).** Let $r\geq 2$ and suppose that
$A\subseteq\{1,\ldots,N\}$ is such that, for any $m$, there are at most $r$
solutions to $m=pa$ where $p$ is prime and $a\in A$. Give the best possible
upper bound, for fixed $r$ and up to a constant factor depending only on $r$,
for

$$
\sum_{n\in A}\frac{1}{n}.
$$

## wiki/problems/integer_sequences/E0538/claims/2026_07_15_snyder.md

**Claim.** Fix $r\ge2$ and call $A\subseteq\{1,\ldots,N\}$ admissible when
every integer $m$ has at most $r$ representations $m=pa$ with $p$ prime and
$a\in A$. Then the largest value of $\sum_{a\in A}1/a$ over admissible sets
is $\Theta_r(\log N/\log\log N)$: Erdős's upper bound of this order, from
the double count of the products $pa$ (display (4.5) of 1973, recorded on
[[problems/integer_sequences/E0538/_index|Problem 538]]), is matched by an
admissible set whose reciprocal sum is $\gg_r\log N/\log\log N$. The
claimant presents this as the best possible bound the problem asks for; the
contribution claimed is the construction, the upper bound being known.

## Scope

Independently try to refute the complete written derivation and its
application to the modified statement and the claim above. Check
both finite inequalities for every indicated parameter, every
intermediate assertion and the resulting asymptotic order. Treat
primes as positive. Representations count distinct pairs. The
quantifier on products runs over all integers. No leading constant,
exact extremal function or matching dependence on a varying cap is
assigned. Assess the supplied mathematics independently of its
attribution. The external outline, any formal source, and questions
of priority, publication or acceptance are outside the review.

## Premises

The proof consumes no native L-claims or non-elementary external
theorems. The background conventions include unique factorization
for positive integers, the division algorithm for polynomials over
a field, elementary finite-dimensional linear algebra, finite counting
and probability, the binomial theorem, and elementary real logarithms
and integration. All estimates on primes and the required field
construction are part of the proposed proof and open to attack.

The historical upper bound is P. Erdős, *Problems and results on
combinatorial number theory* (1973), (4.5), p. 124, of order at
most $r\log N/\log\log N$ up to an absolute factor for large $N$.
The mathematical source for the proposed lower construction is
Colin Snyder's claim of 15 July 2026 and the Star Fleet Math report
identified in the derivation. These source statements carry no
presumption of correctness. No proof step is supplied by reference
to those sources. There is no computation to execute.

## Reading boundary

Use only this subject, `derivation.md` and `verification.md`. Links
and paths are inert identifiers. Do not consult other materials or
execute outside code. Give a full whole-claim report under the
contract including the independence facts, reading set and explicit
checklist findings. Retain the independent mathematical checks and any
witnesses in `report.md`.
