---
name: problems/diophantine_problems/E0324/claims/2026_12_12_guillabert
title: Guillabert's Lean proof of existence
desc: |
  Max Guillabert proves that some integer polynomial has distinct sums
  on all pairs $0\le a<b$. The theorem leaves the polynomial unspecified.
authors:
- Max Guillabert
status: accepted
claim: proved
scope: full
evidence:
- formalized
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
updated: 2026-12-22T02:30:34Z
---

***

**Claim.** Max Guillabert proves in Lean that there exists a polynomial
$f\in\mathbb Z[X]$ such that for all nonnegative integers $a<b$ and
$c<d$, the equality $f(a)+f(b)=f(c)+f(d)$ implies $a=c$ and $b=d$.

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

**Covers.** This answers
[[problems/diophantine_problems/E0324/_index|Problem 324]] in full.
The same polynomial works for all pairs, even when the pairs share
an entry. The statement leaves its form and degree unspecified.
Guillabert describes $(X+1)^n$ for one large odd $n$ in the version 2
abstract.

**Versions.** The version 2 abstract conflates two conditional arguments.
Guillabert's
[first README](https://github.com/max-otc/crx-erdos-324/blob/6d9185dc7a847791879035a41fd067ed2115045a/README.md)
of 8 December describes both. The version 1 registry record identifies
`erdos_324_of_nConjecture4`, whose challenge assumes a radical bound
with some exponent for primitive four-term sums without a vanishing
proper subsum.

**Depends on.** Guillabert's
[[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|Erdos324.erdos_324]]
uses `minimal_four_term_exception` from OpenAI's Vojta development.
The registered source includes its proof and imports it in `Solution.lean`.

**Attribution.** Guillabert credits Cornelissen and Poonen with the
height argument. The README credits OpenAI Codex and Anthropic Claude
with writing the Lean proof in a research process run by CRX.

**Dating.** The README gives 12 December 2026 as the publication date.
The first commit with no hypothesis is dated 23:31 UTC that day. Its
push time is unknown. Justin Sun Prize submission 5825 links it on
14 December.

**Sources examined.** The December postings and Palomar entries for
Problem 324 were read for their statements and proof outlines on
2026-12-20. Palomar reports verification of version 2 by `con-ron` and
`nanoda` on Lean `v4.35.0-rc2` on 16 December 2026 at 08:24 UTC.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
version 2 source offline on Lean `v4.35.0-rc2`. Comparator accepted
`Erdos324.erdos_324` against `Challenge.lean`. The
[[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 111,205 constants in the proof's
dependency closure into an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The target type matched
the challenge and all 599 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full existence question (**refutation-failed**). A distinct GPT-6
grader working in a fresh context
[[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The verdict **refuted-as-stated** concerns only whether
the theorem specifies the odd power named in the reviewed Claim.
Acceptance covers existence alone. The review leaves the construction
itself unassessed.
