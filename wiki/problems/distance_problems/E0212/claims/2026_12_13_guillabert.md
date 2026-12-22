---
name: problems/distance_problems/E0212/claims/2026_12_13_guillabert
title: Guillabert's Lean formalization using a joint radical bound
desc: |
  Max Guillabert formalizes the negative answer to the Erdős–Ulam
  problem in Lean, adapting Pasten's argument with two arithmetic
  inputs from OpenAI.
authors:
- Max Guillabert
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-13
submitted: 2026-12-16
links:
- url: https://github.com/max-otc/crx-erdos-212/tree/40dddfdda7c8c79aacaaa7ab5bf20b5e92568da3
  kind: formalization
  date: 2026-12-13
- url: https://github.com/TheJustinSunPrize/awards/pull/5824
  kind: discussion
  date: 2026-12-14
- url: https://github.com/max-otc/crx-erdos-212/tree/730fd86d540a676e68fb07e9af8e95a85a53518d
  kind: formalization
  date: 2026-12-14
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49728268990
  kind: record
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000062&version=1
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000062-v1.json
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/evidence/PALOMAR-2026-12-19-000062-v1/91c7ea939709a31b8dd2802f68f0211dcd10c9350ab7a068faf65ef03b7b9fed/mechanical-report.json
  kind: record
  date: 2026-12-19
created: 2026-12-20T02:40:53Z
updated: 2026-12-22T02:30:34Z
---

***

**Claim.** Max Guillabert gives a Lean formalization of the negative
answer to [[problems/distance_problems/E0212/_index|Problem 212]].
No dense subset of $\mathbb C$ has rational distances between every
pair of distinct points.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49728268990)
for submission `3bw2t86fy5zp` began on 16 December 2026 at 05:39 UTC.
Its start gives an upper bound for `submitted`.
Palomar entry PALOMAR-2026-12-19-000062, version 1,
registered on 19 December 2026, names Max Guillabert and identifies the
source as `max-otc/crx-erdos-212`. The mechanical report identifies the
submitter as a maintainer. The entry's abstract reads

> A Lean 4 proof that no dense subset of the plane has all pairwise distances
> rational: the negation of Erdős Problem 212 in its formal-conjectures form
> (`Erdos212.erdos_212`, with the plane as ℂ). The arithmetic inputs are the
> openai/math theorems
> OAI.NumberTheory.Vojta.Unbounded.LinearForms.jointRadicalBound and
> OAI.NumberTheory.Vojta.Unbounded.exists_belyi (commit 0a7d702). The Lean
> here follows Pasten's reduction: the points of a dense rational-distance set
> lie in one quadratic field, and the squared distances to five fixed points
> are products of linear forms in z and its conjugate. A Belyi polynomial and
> the joint radical bound then bound the height of every point off a proper
> algebraic subset, and Northcott's theorem contradicts density.

**Covers.** The map $(x,y)\mapsto x+iy$ preserves Euclidean distances
and takes open balls onto open balls. Thus it preserves density in both
directions. The theorem tests the distance itself for every distinct
pair. Including a point paired with itself adds only the rational
distance zero. This gives the full negative answer.

**Depends on.**
[[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212|Erdos212.not_erdos_212]]
adapts Pasten's reduction. The joint radical bound and the Belyi
polynomial theorem from OpenAI's Lean library are proved in the
development. The theorem has no hypothesis.

**Attribution.** In Justin Sun Prize submission #5824 Guillabert claims
credit for the formalization alone. He credits Codex and Claude with
writing the Lean argument under his direction.
[[problems/distance_problems/E0212/claims/2026_12_12_liu|Peilin Liu's earlier note]]
claims the negative answer by a different argument.

**Dating.** Justin Sun Prize submission #5824 reports a push on
13 December 2026 at 01:36:58 UTC of the version importing all of Mathlib
in both challenge and solution. The README gives 12 December, the local day
of the commit at UTC−5. The prize submission opened on 14 December.
Palomar registered the revision of 14 December on 19 December at
05:01:45 UTC.

**Sources examined.** The search on 20 December 2026 covered the cited
notes, preprints, Lean sources, Palomar and the erdosproblems.ai
discussion. Palomar's report of 16 December 2026 at 05:48:15 UTC for
Lean `v4.35.0-rc2` records a pass for the comparator, acceptance of
101,863 declarations by con-ron and acceptance by nanoda.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline on Lean `v4.35.0-rc2`. Comparator accepted the solution
against `Challenge.lean`. The
[[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 103,968 constants in the proof's
dependency closure from an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The target type matched
the challenge and all 2,298 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full negative answer for the Euclidean plane
(**refutation-failed**). A distinct GPT-6 grader in a fresh context
[[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The review compares the challenge with the problem,
claim and result statements. It leaves the separate Formal Conjectures
file unassessed.
