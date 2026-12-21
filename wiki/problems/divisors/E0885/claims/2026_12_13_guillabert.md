---
name: problems/divisors/E0885/claims/2026_12_13_guillabert
title: Guillabert's Lean disproof by square differences
desc: |
  Max Guillabert claims that a polynomial constraint on rational grids
  bounds the size of a set of integers with as many common differences.
authors:
- Max Guillabert
status: claimed
claim: disproved
scope: full
published: 2026-12-13
submitted: 2026-12-18
links:
- url: https://github.com/max-otc/crx-erdos-885
  kind: formalization
  date: 2026-12-13
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000014&version=2
  kind: record
  date: 2026-12-18
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-09-000014-v2.json
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Max Guillabert claims a negative answer to
[[problems/divisors/E0885/_index|Problem 885]]. Some $k\ge1$ admits no set
of $k$ distinct positive integers sharing $k$ or more factor differences.

**Submission note.** Palomar entry PALOMAR-2026-12-09-000014, version 2,
registered on 18 December 2026, identifies the submitter as the maintainer
without naming an account. The abstract reads as follows.

> A Lean 4 proof of the negative answer to Erdős Problem 885 in its
> formal-conjectures form: with D(N) = {|a - b| : N = ab}, it is not true that
> for every k ≥ 1 there are k positive integers N whose sets D(N) have at least
> k common elements. If d ∈ D(N), then d² + 4N is a square, so k such integers
> N with k common elements d give a k by k grid of rationals -4N, d² whose
> mixed differences are squares. The Lean proof shows that one nonzero
> polynomial in ten variables over ℚ vanishes on every 5 by 5 grid of this
> kind; the Combinatorial Nullstellensatz then bounds k. The arithmetic input
> is the integer Jacobian bound of the openai/math Vojta development (commit
> 0a7d702), applied through Menu.bound_charge. Version 1 of this entry derived
> the negative answer from L. Alpöge's released uniform Bombieri-Lang
> statement, taken as a hypothesis; this version has no hypothesis.

**Depends on.**
[[../library/divisors/guillabert_2026_crx_erdos_885/not_erdos_885|Erdos885.not_erdos_885]]
uses a polynomial obstruction from OpenAI's unrefereed Jacobian estimate.
The README credits Claude and GPT models with the Lean proof.

**Dating.** The README prints 12 December 2026. A public GitHub push
on 13 December at 01:39 UTC includes the theorem without a hypothesis.
The 9 December registration of version 1 concerns a conditional result.

**Standing.** Palomar reports a check of version 2 by `con-ron` and
`nanoda` on 16 December 2026. The statement was checked here. The proof
was neither built nor independently verified here.
