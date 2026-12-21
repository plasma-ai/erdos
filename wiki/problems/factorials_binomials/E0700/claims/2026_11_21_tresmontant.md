---
name: problems/factorials_binomials/E0700/claims/2026_11_21_tresmontant
title: Tresmontant's elementary argument for the square-root question
desc: |
  Adam Tresmontant claims infinitely many products of three primes with
  minimum gcd above the square root, using Lucas's theorem and Chebyshev's
  prime estimates.
authors:
- Adam Tresmontant
status: claimed
claim: proved
scope: partial
published: 2026-11-21
submitted: null
links:
- url: https://erdosproblemaday.com/submission/yzwb6a
  kind: discussion
  date: 2026-11-21
- url: https://erdosproblemaday.com/day/700-tresmontant-elementary-proof-of-b-checked
  kind: record
  date: 2026-11-22
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Adam Tresmontant claims that primes $p<q<r$ with $q-p<r-q$
and $2(r-p)^2<p$ give $f(pqr)>\sqrt{pqr}$ and that infinitely many such
triples exist.

**Covers.** The second question of
[[problems/factorials_binomials/E0700/_index|Problem 700]] only. Neither
the full classification nor the general upper bound follows.

**Depends on.**
[[../library/factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/theorem|Tresmontant's theorem]]
uses Lucas's theorem to force two prime divisors of each binomial
coefficient. Chebyshev's bound and a comparison of gaps supply the triples.

**Dating.** The *Erdős Problem a Day* submission page is dated 21 November
2026, the day the review says the proof was sent. It was public by the
22 November write-up. The precise time it first became visible is unknown.

**Standing.** Claimed. Tresmontant discloses using Claude to check the
steps. Patrick White and Claude report a review and computations on
22 November 2026. The claim is unrefereed. The later
[[problems/factorials_binomials/E0700/claims/2026_12_04_ukniusanqian_alt|Lean development]]
credits this argument.
