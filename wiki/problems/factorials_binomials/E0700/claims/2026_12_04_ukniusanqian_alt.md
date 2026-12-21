---
name: problems/factorials_binomials/E0700/claims/2026_12_04_ukniusanqian_alt
title: A Lean adaptation of Tresmontant's three-prime argument
desc: |
  The Lean development by ukniusanqian-alt claims that infinitely many
  composite $n$ have $f(n)^2>n$.
authors: []
status: claimed
claim: proved
scope: partial
published: 2026-12-04
submitted: 2026-12-04
links:
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000028&version=1
  kind: record
  date: 2026-12-04
- url: https://github.com/ukniusanqian-alt/erdos700-lean
  kind: formalization
  date: 2026-12-04
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** The account `ukniusanqian-alt` claims a Lean proof of the
infinitude of composite $n$ with $f(n)^2>n$ for the minimum in
[[problems/factorials_binomials/E0700/_index|Problem 700]].

**Submission note.** Palomar registry, `ukniusanqian-alt`, entry
PALOMAR-2026-12-04-000028, version 1, 4 December 2026. The abstract reads:

> Lean 4 / Mathlib proof that the second question of Erdős Problem 700
> (Erdős–Szekeres) has a positive answer. Let f(n) be the minimum of
> gcd(n, C(n, k)) over 1 < k ≤ n/2. For primes p < q < r with q - p < r - q
> and 2(r - p)² < p, and n = pqr, Lucas's theorem shows that at least two of
> p, q, r divide C(n, k) for every 0 < k ≤ n/2, so f(n) ≥ pq > sqrt(n).
> Such triples exist with p arbitrarily large, by a Chebyshev-type bound,
> the pigeonhole principle and a halving argument on the gaps. Hence
> infinitely many composite n satisfy f(n)² > n.

**Covers.** The second question only. The Lean argument bounds $f(pqr)$
below by $pq$ without asserting equality. It gives neither the requested
classification nor the bound for every composite integer.

**Depends on.**
[[../library/factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/erdos_700_parts_ii|The Lean theorem]]
adapts
[[../library/factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/theorem|Tresmontant's argument]]
and supplies its own proof of existence of the prime triples.

**Dating.** Palomar published version 1 at 07:56:20 UTC on 4 December 2026.

**Standing.** Claimed. The project credits Claude Fable 5.2 with the Lean
code and reports only `propext`, `Classical.choice` and `Quot.sound` in
its axiom check. The development was not built here.
