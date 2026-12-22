---
name: problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/grade
title: "Problem 1052 — grade of the written proof review"
desc: |
  Grade for the review of Zhou’s Theorem 1. The five
  examples work, but the proof leaves finiteness unresolved.
created: 2026-12-22T05:21:07Z
updated: 2026-12-22T05:21:07Z
---

# Problem 1052 — grade of the written proof review

***

**PASS** for the review of Theorem 1 and its application to finiteness.
The report's verdict for each is **proof defective; statement unresolved**.
The five memberships hold. The argument establishes neither exhaustion nor
finiteness, and the report gives no counterexample to either statement.

## Subject and independence

I graded the accompanying `report.md` on 2026-12-22 at 05:05:56 UTC.
The subject frozen on 2026-12-22 at 04:57:24 UTC comprises the Statement in
`wiki/problems/arithmetic_functions/E1052/_index.md` and the Claim in
`wiki/problems/arithmetic_functions/E1052/claims/2026_01_27_zhou.md`,
with Theorem 1 of `Erdos_1052_Paper_English.md`, 27 January 2026,
[Zenodo 18385521](https://doi.org/10.5281/zenodo.18385521), §§1–7.3,
Appendix A.2, Appendices B and C and references.

I am the independent grader (GPT-6), distinct from the author and the
independent reviewer (GPT-6). I had no part in the proof or report and
worked in a fresh, isolated context. My allowed and actual reading comprised
`subject.md`, `zhou.md`, `verification.md` and `report.md`. The reviewer's
record describes separate fresh work on the first three inputs alone.
The extraction contains the statement, proof and premise qualifications.
I found no excluded guidance, prior verdict, or evidence of contamination.

## Contract

The report identifies the frozen sections, examination time, permitted and
actual reading, exclusions and scope. It preserves the quantifier over positive integers,
the proper unitary divisor convention, the exact five values and the
consequence, including the reversed polarity of the paper's question.
It addresses all ten audit items and the named failure modes, including
reasons for inapplicability. It independently derives the three weakest
steps, preserves a concrete attack in the claimed exclusion range, and
separates proof defects from disproof of the conclusion.

I found no consumed native claim in the statement, proof or consequence.
The report identifies the external statements, hypotheses, applications
and reading limits. Granting the supplied qualified statements still
leaves the gaps below. No original publication cited in Appendix A.2 was
needed to establish those gaps. The review relies on written mathematics
and exact arithmetic, with no executable or cached evidence to reproduce.

## Independent checks

Including the divisor $n$ adds exactly $n$ to the proper sum. Whole prime
powers split independently between complementary unitary divisors. The
empty proper sum excludes 1, and for odd $n>1$ the valuation at 2 allows
only one prime power, whose successor is too small. For $n=2^b m$ with
$m$ odd, put $N=2^b+1$. Coprimality of $N$ and $2^{b+1}$ makes the exact
test $m=Nk$ and $\sigma^*(m)=2^{b+1}k$. Checking only odd prime support
and the valuation at 2 loses odd multiplicities.

* **High layers.** At $b=19$ I get the odd factors of $174763+1$,
  $43691+1$, $331+1$ and $83+1$ as $43691$, $3\cdot11\cdot331$, $83$
  and $3\cdot7$. The two large primes pass the order and small-divisor
  tests in the report. The complete $p+1$ closure contributes
  $6\cdot2+3=15$, exceeding Remark 6.2's bound of 6. Replacing 11 by
  $11^2$ and adjoining 61 and 31 changes 15 to $15-2+1+1+5=20$.
  The odd part of the resulting divisor sum is $9k/11$. This satisfies
  Theorem 3.5(A)–(C) and fails the exact test. It defeats the proposed
  valuation obstruction. Step G uses the theorem being proved, Step H
  supplies only a necessary congruence, and §6 adds no general exclusion.
  The report's small-$k$ arguments and its bound for the restricted
  descending tree leave this many-prime case open.
* **Shared factors and layer 18.** At a shared prime the separate
  numerator factors exceed the merged one by $p^u+p^v$. At $b=18$ a
  coprime supplement would leave $109\parallel m$, forcing $5\mid k$
  via 110, which contradicts coprimality. The displayed fifth example
  has $5^3\parallel k$. This refutes the unrestricted transfer and
  supplies no example above layer 18. In §5 the forced chains use
  $p+1$ without proving odd exponents. For the report's $5^3$ example
  I obtain valuation 19 at 2 and 2 at 5 in $\sigma^*(m)$. Relative to
  $k$, its odd part has one extra 7 and lacks two copies of 3, giving
  $7/9$. The example defeats the proposed valuation contradiction only.
* **Other layers.** I checked the exact maxima $P_j$, the unattained
  infimum 1 for fixed $j>0$, and the alternative exclusions in
  layers 1–3. The paper reverses the maximum bound. The remaining cases
  use unsupported restrictions on exponents, prime support or shared
  factors. For instance 47 supplies four valuation units by itself in
  layer 7. A primitive divisor of $q^{2a}-1$ may cancel against $m$,
  as 313 does for $5^4+1$ in the fifth solution. Also
  $3641=11\cdot331$ invalidates the calculations using it as a prime,
  and an order $2^h$ with $1\le h\le16$ gives least exponent
  $2^{h-1}\le32768$ for $-1$, reversing the layer 16 bound.
* **Membership and consequence.** The first four full sums are
  $12,120,180,174720$. For the fifth, removing $N=262145$ from the odd
  part leaves $K=2129838508875$. The successor product has odd part
  $K$ and valuation 19. Thus $2^{18}NK=146361946186458562560000$ has
  full sum twice that value despite the errors in §5.7 and Appendix C.
  With $b$ fixed there are at most $b+1$ odd prime powers. For $\ell$
  left and residual target $T>1$, the smallest remaining power $u$
  satisfies $T\le(1+1/u)^\ell$. This gives finite branching and finite
  depth for that layer. The proof supplies no bound on the occupied
  layers, so this separate observation does not establish finiteness.

The grade concerns only the frozen written argument and accompanying
report. I did not compare the extracts with the hosted edition, inspect
other versions or original external proofs, or verify subsequent filing.
