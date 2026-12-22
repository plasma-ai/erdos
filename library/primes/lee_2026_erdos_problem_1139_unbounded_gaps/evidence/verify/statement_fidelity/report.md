---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/statement_fidelity/report
title: "Problem 1139 — Statement fidelity of the normalized gap limsup"
desc: |
  Review for Problem 1139. The proof gives the unconditional infinite upper
  limit with prime factors counted with multiplicity.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T02:48:27Z
---

# Problem 1139 — Statement fidelity of the normalized gap limsup

***

## Subject and independence

**Verdict — refutation-failed on statement fidelity.** The type of
`Erdos1139Proof.erdos_1139` gives the full affirmative answer, with the
same multiplicity convention as the problem and no extra hypotheses.
The index shift agrees exactly with the supplied one-based formulation.

The independent statement reviewer (GPT-6) examined the frozen extraction
in a fresh context, separate from authorship and prior work on the result.
The freeze was at 02:38:58 UTC and the examination at 02:40:37 UTC on
2026-12-22. The allowed and actual reading was `verification.md`,
`subject.md` and `Challenge.lean` for each of Problems 654, 1033 and 1139.
Only the unchanged Problem 1139 inputs listed below bear on this verdict.
There was no outside search or exposure to authors' deliberations, proofs
or other verdicts.

- `wiki/problems/primes/E1139/_index.md`, lines 24–29 and 31–33, and
  `wiki/problems/primes/E1139/claims/2026_11_24_lee.md`, lines 33–38.
- `library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139.md`,
  lines 14–25.
- Registry `PALOMAR-2026-11-24-000011-v1`, archive member
  `palomar/erdos1139/Challenge.lean` supplied as `Challenge.lean`,
  declaration `Erdos1139Proof.erdos_1139`.

## Restatement

Enumerate in strictly increasing order, from index zero, all positive
integers whose prime factorizations have at most two prime factors counted
with multiplicity. Write $v(k)$ for the term of index $k$. For every real
$B$ and every natural cutoff $K$ there is a $k\ge\max(K,1)$ for which

$$
v(k+1)-v(k)>B\log(k+1).
$$

This is the tail interpretation of the asserted extended-real limit
superior $+\infty$. It does not require all sufficiently late gaps to
exceed a given threshold.

## Weakest links and strongest attack

**Enumeration.** The local binding fixes `Nat.nth` of the predicate
$0<n\land\Omega(n)\le2$. It introduces no free sequence, assumption or
choice of a sparse subsequence. The scoped capital omega counts prime
factors with multiplicity. Thus $1$ qualifies by the empty factorization,
$4$ and $6$ qualify, and $8$ and $12$ fail even though they each have
at most two distinct prime divisors. The positivity conjunct excludes
zero regardless of its omega convention. Every prime qualifies, and
a prime divisor of one plus the product of any finite list of primes
escapes that list. The predicate therefore has infinitely many hits.
The zero-based increasing enumeration starts at $1$ and never encounters
a missing-index default. Adjacent indices select consecutive hits.

**Index and units.** Write $u_j$ for the problem's term of rank $j\ge1$.
Since $u_{k+1}=v(k)$, the problem's quotient at $j=k+1\ge2$ is exactly

$$
\frac{u_{j+1}-u_j}{\log j}
=\frac{v(k+1)-v(k)}{\log(k+1)}.
$$

The cast of $k$ inside the logarithm makes its argument the real number
$k+1$. The two terms in the numerator are cast to reals before subtraction.
The file uses a logarithm of the rank, with no logarithm of a sequence
value or extra division by a gap length. No asymptotic replacement of the
denominator is needed.

**Strongest attack — could division by zero alone force the result?**
At $k=0$ the denominator is $\log 1=0$. An infinite value there could
invalidate an argument based only on an unrestricted supremum. For every
$k\ge1$ the logarithm is finite and strictly positive, and the numerator
is finite and positive. Division on this tail agrees with the ordinary
real quotient embedded in the extended reals. The limit superior along
`atTop` is the infimum of the suprema over tails. That infimum is top
exactly when every tail has supremum top. Discarding the first term leaves
a cofinal family of tails, so no convention for the first quotient can
settle the assertion. Each remaining tail must exceed every finite
threshold somewhere. Multiplication by its positive denominator gives
the restatement above.

## Checklist

- **Quantifiers and scope — matched.** The target is closed. Arbitrarily
  late exceedances of every finite bound give precisely the requested
  limsup, with no assertion about the liminf.
- **Circularity — absent in the transfer.** Infinitude of the indexing
  set follows independently of any assertion about its gaps. No
  termination hypothesis enters.
- **Model and conventions — matched.** Positive integers, multiplicity,
  prime squares, consecutive terms and the natural logarithm agree.
- **Finite and statistical overreach — absent.** The small examples
  distinguish conventions. The predicate and index identity apply to
  every term, without density or sampling assumptions.
- **Uniformity — matched.** The threshold and cutoff may both be chosen
  before the index. No uniform lower bound on every later gap is needed.
- **Extremal conclusions — matched.** The tail suprema are taken in the
  extended reals. No finite quotient must attain infinity.
- **Consequences and composition — matched.** Reindexing maps tails
  in both directions. The result page and selected claim both give the
  full question with the stated factor convention.
- **Computation — inapplicable.** No numerical search or approximation
  supports the comparison.
- **Reproduction — inapplicable.** There is no computational run or
  cached evidence to reproduce.
- **Source and verdict fidelity — matched within the extracts.** The
  problem's formulation determines the meaning of prime factors. No
  prior ruling is used.

## Premises and limits

The review uses the usual semantics of `Nat.nth`, the scoped `Ω`,
`Real.log`, `EReal` and the natural-number tail filter. There is no
local claim dependency or external gap theorem assumed. The result page
was read at statement depth. Its reference to `Erdos1139/Proof.lean`
locates a declaration outside the supplied material. Only the challenge
type with its placeholder body was examined. No proof, imported source,
toolchain, elaboration or kernel replay was inspected.
