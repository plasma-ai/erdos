---
name: problems/diophantine_problems/E0324/claims/2026_12_12_guillabert
title: Guillabert's large odd power of a shifted variable
desc: |
  Max Guillabert's Lean theorem states an affirmative answer with no
  hypothesis, using the four-term bound from OpenAI's Vojta development.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: 2026-12-16
links:
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49751197337
  kind: record
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000013&version=1
  kind: record
  date: 2026-12-09
- url: https://github.com/max-otc/crx-erdos-324/tree/bf9a696b866d351b9cdb9da296cb63d89e500ef6
  kind: formalization
  date: 2026-12-12
- url: https://github.com/max-otc/crx-erdos-324/tree/a148f3fc5e2266efb9165090f3c212a829d59a43
  kind: formalization
  date: 2026-12-14
- url: https://github.com/TheJustinSunPrize/awards/pull/5825
  kind: discussion
  date: 2026-12-14
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000013&version=2
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T03:21:58Z
---

***

**Claim.** Max Guillabert claims that $(X+1)^n$ for a sufficiently large
odd integer $n$ gives distinct sums on the pairs $0\le a<b$, answering
[[problems/diophantine_problems/E0324/_index|Problem 324]] affirmatively.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49751197337)
for the second submission `0j0ca9zpzmq7` began on 16 December 2026 at 08:14 UTC.
Its start gives an upper bound for `submitted`.
Palomar entry PALOMAR-2026-12-09-000013 identifies
the submitter as the maintainer without an account name. Version 2,
registered on 18 December 2026, gives this abstract.

> A Lean 4 proof of Erdős Problem 324 in its formal-conjectures form: there is
> a polynomial f ∈ ℤ[x] such that the sums f(a) + f(b) with a < b nonnegative
> integers are pairwise distinct. The witness is f = (x + 1)^n for one large
> odd n. A collision a' ^ n + b' ^ n = c' ^ n + d' ^ n of shifted values is a
> solution Y of a four-term equation with no cancelling pair. The four-term
> theorem of openai/math (commit 0a7d702) and the product formula give n·h(Y) ≤
> 4c·h(Y) + C with c and C independent of n, while h(Y) ≥ log 2; one odd n with
> (n − 4c)·log 2 > C rules out every collision. Version 1 of this entry proved
> the same statement from L. Alpöge's released four-term equation statement,
> taken as a hypothesis; this version has no hypothesis.

Version 1, registered on 9 December 2026, gives this abstract.

> A Lean 4 proof that the n-conjecture of Browkin and Brzeziński for four
> terms, in a weak form with some exponent κ, implies Erdős Problem 324 in its
> formal-conjectures form: there is a polynomial f ∈ ℤ[x] such that the sums
> f(a) + f(b) with a < b nonnegative integers are pairwise distinct. The
> witness is f = x^N with 4 | N and N large: Fermat for exponent 4 removes a
> zero entry, and a collision gives a coprime relation (y₀^N, y₁^N, -y₂^N,
> -y₃^N) with no vanishing subsum, for which the conjecture gives M^N ≤
> C·M^(4⌈κ⌉) with M ≥ 2, a contradiction. The result is conditional on the
> n-conjecture.

**Versions.** The version 2 abstract conflates two conditional arguments.
Guillabert's
[first README](https://github.com/max-otc/crx-erdos-324/blob/6d9185dc7a847791879035a41fd067ed2115045a/README.md)
of 8 December describes both. The version 1 registry record identifies
`erdos_324_of_nConjecture4`, whose challenge assumes a radical bound
with some exponent for primitive four-term sums without a vanishing
proper subsum.

**Depends on.** Guillabert's
[[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|Erdos324.erdos_324]]
imports `minimal_four_term_exception` from OpenAI's unrefereed Vojta
development. The README credits Codex and Claude with the Lean proof.

**Dating.** The README gives 12 December 2026 as the publication date.
The first commit with no hypothesis is dated 23:31 UTC that day. Its
push time is unknown. Justin Sun Prize submission 5825 links it on
14 December.

**Standing.** Claimed. Palomar reports verification by `con-ron` and
`nanoda` on 16 December 2026 at 08:24 UTC for version 2. The statements
and records were checked on 2026-12-20. The development has not been
rebuilt or replayed here.
