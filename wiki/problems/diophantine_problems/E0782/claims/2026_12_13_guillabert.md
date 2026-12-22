---
name: problems/diophantine_problems/E0782/claims/2026_12_13_guillabert
title: Guillabert's negative answer on Hilbert cubes
desc: |
  Max Guillabert proves in Lean that the squares cannot contain
  Hilbert cubes with nonzero generators of every dimension.
authors:
- Max Guillabert
status: accepted
claim: disproved
scope: partial
settles:
- ii
evidence:
- formalized
published: 2026-12-13
submitted: 2026-12-16
links:
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49741087274
  kind: record
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000017&version=1
  kind: record
  date: 2026-12-09
- url: https://github.com/max-otc/crx-erdos-782/commit/f8fc105e06b5b17b57fac7f9982a087bdfffb548
  kind: formalization
  date: 2026-12-13
- url: https://github.com/max-otc/crx-erdos-782/tree/79c61ae5e8ebd8569e16489f0112ef675d856b59
  kind: formalization
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000017&version=2
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:40:53Z
updated: 2026-12-22T03:14:29Z
---

***

**Claim.** Max Guillabert proves that Hilbert cubes of integer squares
with nonzero integer generators have bounded dimension. This bounds their
cardinality too, since $d$ generators yield at most $2^d$ vertices.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49741087274)
for the second submission `sczedl6px4rf` began on 16 December 2026 at 07:09 UTC.
Its start gives an upper bound for `submitted`.
Palomar entry PALOMAR-2026-12-09-000017 identifies
the submitter as the maintainer without an account name. Version 2,
registered on 18 December 2026, gives this abstract.

> A Lean 4 proof of the negative answer to part (ii) of Erdős Problem 782 in
> its formal-conjectures form: the squares do not contain Hilbert cubes with
> nonzero generators of every dimension. The Lean proof shows that one nonzero
> polynomial in ten variables over ℚ vanishes on every 5 by 5 grid of rationals
> whose mixed differences are squares. The Combinatorial Nullstellensatz turns
> this into a bound B: for finite sets X, Y of integers with every x + y a
> square, X or Y has at most B elements. The negative answer follows from this
> bound. The arithmetic input is the integer Jacobian bound of the openai/math
> Vojta development (commit 0a7d702), applied through Menu.bound_charge.
> Version 1 of this entry derived the negative answers to parts (i) and (ii)
> from L. Alpöge's released uniform Bombieri-Lang statement, taken as a
> hypothesis; this version has no hypothesis and covers part (ii). K. Kitamura
> proved the negative answer to part (i) first (2026); this entry does not
> claim part (i).

Version 1, registered on 9 December 2026, gives this abstract.

> A Lean 4 proof that a uniform bound for the integral points of the genus-5
> curves y_j² = x + s_j (j = 1, …, 4, for distinct integers s_j) implies
> negative answers to both parts of Erdős Problem 782 in their
> formal-conjectures form: (i) for no C > 0 do the squares contain
> quasi-progressions of diameter C of every length; (ii) the squares do not
> contain Hilbert cubes with nonzero generators of every dimension. The bound
> follows from the Bombieri-Lang conjecture by Caporaso, Harris and Mazur
> (1997); for part (ii) this is the observation of Cilleruelo and Granville
> (2007). Part (i) already has an unconditional negative answer (K. Kitamura,
> 2026), which this proof does not use. The results are conditional on the
> bound.

**Covers.** Part (ii) of
[[problems/diophantine_problems/E0782/_index|Problem 782]], answered no.
The development also states the negation of (i). The author excludes it
from the claim and credits
[[problems/diophantine_problems/E0782/claims/2026_11_18_kitamura|Kitamura]].
Version 1 assumes a uniform bound for four simultaneous square translates.

**Depends on.** The Lean theorem
[[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|not_erdos_782_ii]]
uses a bound for rectangles of square sums derived from OpenAI's
unrefereed Vojta development. The author credits Claude and GPT with
writing the Lean proof.

**Dating.** The README gives 12 December 2026. GitHub's
[public events](https://api.github.com/repos/max-otc/crx-erdos-782/events),
read on 20 December 2026, record the push of the first hypothesis-free
version at 01:38 UTC on 13 December 2026, after
[[problems/diophantine_problems/E0782/claims/2026_12_12_liu|Liu's note]].

**Outside checks.** Palomar reports verification by `con-ron` and
`nanoda` on Lean `v4.35.0-rc2` on 16 December 2026 at 07:17 UTC.
[Papex Labs](https://papex.org/ai-claims/ac1ebe1d/lean-proof-of-a-negative-answer-to-part-ii-of-erdos-problem-782)
[reports](https://github.com/max-otc/crx-erdos-782/issues/1) a replay on
16 December and a statement match against the development's own
`Challenge.lean`. That comparison does not check fidelity to the original
question. The statement and records were read on 2026-12-20.

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt
version 2 offline on Lean `v4.35.0-rc2`. Comparator accepted
`Erdos782.not_erdos_782_ii` against `Challenge.lean`. The
[[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 103,753 constants in the proof's
dependency closure from an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The type matched the
challenge and all 397 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/statement_fidelity/report|the statement faithful]]
to part (ii) (**refutation-failed**). A distinct GPT-6 grader working in
a fresh context
[[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/statement_fidelity/grade|passed the review]]
on 22 December 2026. A cube of dimension at least $D$ restricts to one
of dimension $D$ by setting the other coefficients to zero. Thus one
forbidden dimension bounds all dimensions with nonzero generators.
Deleting zero generators preserves the vertex set, so the cardinality
bound holds without that restriction. The checks cover part (ii) alone.
