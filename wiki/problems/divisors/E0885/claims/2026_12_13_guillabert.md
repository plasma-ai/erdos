---
name: problems/divisors/E0885/claims/2026_12_13_guillabert
title: Guillabert's Lean disproof by square differences
desc: |
  Max Guillabert proves in Lean that for some positive $k$ no $k$
  distinct positive integers have $k$ common factor differences.
authors:
- Max Guillabert
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-13
submitted: 2026-12-18
links:
- url: https://github.com/max-otc/crx-erdos-885
  kind: formalization
  date: 2026-12-13
- url: https://github.com/max-otc/crx-erdos-885/tree/ca54c7ea50fbadb27f6ada2d808367d736ee0b03
  kind: formalization
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000014&version=2
  kind: record
  date: 2026-12-18
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-09-000014-v2.json
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:37:39Z
updated: 2026-12-22T02:30:34Z
---

***

**Claim.** Max Guillabert proves in Lean the negative answer to
[[problems/divisors/E0885/_index|Problem 885]]. Some $k\ge1$ admits no set
of $k$ distinct positive integers sharing $k$ or more factor differences.

**Submission note.** Palomar entry PALOMAR-2026-12-09-000014, version 2,
registered on 18 December 2026, names Max Guillabert as author and
maintainer. It identifies the submitter as a maintainer without naming
an account. The abstract reads as follows.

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

**Covers.** Listing the members of the finite set in increasing order
gives the required $N_1<\cdots<N_k$. Integer subtraction before the
absolute value gives the same difference in either order. Since
$k\ge1$, the intersection lies in $D(N_1)\subseteq\{0,\ldots,N_1-1\}$.
It is finite, so `Set.ncard` counts its distinct elements. The theorem
disproves the universal assertion without specifying a failing $k$.

**Depends on.**
[[../library/divisors/guillabert_2026_crx_erdos_885/not_erdos_885|Erdos885.not_erdos_885]]
uses a polynomial obstruction derived from OpenAI's integer Jacobian
bound. The development includes the proof of that bound.

**Attribution.** The README credits Claude and GPT models with writing
the Lean proof for CRX.
[[problems/divisors/E0885/claims/2026_12_12_liu|Peilin Liu's earlier note]]
claims the negative answer by bounding the common differences of triples.

**Dating.** The README prints 12 December 2026, the local date of the
commit at UTC−5. A public GitHub push on 13 December at 01:39 UTC
includes the theorem without a hypothesis. The 9 December registration
of version 1 concerns a conditional result. Palomar registered the
revision of 16 December as version 2 on 18 December. The registry gives
no separate submission time, so the registration date is used here for
submission.

**Sources examined.** The reading covered Liu's note, the Lean
statements and their main reductions, and Guillabert's Palomar record.
Palomar reports a check of version 2 by `con-ron` and `nanoda` on
16 December 2026 using Lean `v4.35.0-rc2`.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
version 2 offline on Lean `v4.35.0-rc2`. Comparator accepted the solution
against `Challenge.lean`. The
[[../library/divisors/guillabert_2026_crx_erdos_885/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 103,788 constants in the proof's
dependency closure from an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The target type matched
the challenge and all 945 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/divisors/guillabert_2026_crx_erdos_885/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full negative answer for positive integers
(**refutation-failed**). A distinct GPT-6 grader in a fresh context
[[../library/divisors/guillabert_2026_crx_erdos_885/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The review covers `Erdos885.factorDifferenceSet` in the
challenge and the negated assertion. It leaves the separate Formal
Conjectures file unassessed.
