---
name: problems/distance_problems/E0212/claims/2026_12_13_guillabert
title: Guillabert's Lean formalization using a joint radical bound
desc: |
  Max Guillabert claims a Lean proof that a dense subset of the complex
  plane cannot have all distances rational, adapting Pasten's argument
  with two arithmetic inputs from OpenAI.
authors:
- Max Guillabert
status: claimed
claim: disproved
scope: full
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
updated: 2026-12-20T03:21:58Z
---

***

**Claim.** Max Guillabert claims a Lean formalization of the negative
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

**Depends on.**
[[../library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212|Erdos212.not_erdos_212]]
adapts Pasten's reduction, using the two cited results from OpenAI's
unrefereed Lean library. The theorem has no hypothesis. Guillabert
claims credit for the formalization alone and credits Codex and Claude
with writing the Lean argument.

**Dating.** Justin Sun Prize submission #5824 reports a push on
13 December 2026 at 01:36:58 UTC of the version importing all of Mathlib
in both challenge and solution. The README gives 12 December, the local day
of the commit at UTC−5. The prize submission opened on 14 December.
Palomar registered the version of 14 December at 05:01:45 UTC on
19 December.

**Standing.** Claimed. Palomar's report of 16 December 2026 at
05:48:15 UTC records a pass for the comparator, acceptance of 101863
declarations by con-ron and acceptance by nanoda. The statements were
compared here. The proof was not built or replayed here.
