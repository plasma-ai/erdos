---
name: problems/factorials_binomials/E0373/claims/2026_12_12_guillabert
title: Guillabert's Lean derivation of finiteness from OpenAI's abc theorem
desc: |
  Max Guillabert proves in Lean that $n!=a_1!\cdots a_k!$ has only
  finitely many nontrivial solutions across all lengths $k$, using the
  constant form of OpenAI's Lean proof of abc.
authors:
- Max Guillabert
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: 2026-12-12
links:
- url: https://github.com/max-otc/crx-erdos-373
  kind: formalization
  date: 2026-12-12
- url: https://github.com/max-otc/crx-erdos-373/tree/1116a2d9f6534135f84ab15e071672bff5fffb90
  kind: formalization
  date: 2026-12-12
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49037565826
  kind: record
  date: 2026-12-12
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000036&version=1
  kind: record
  date: 2026-12-15
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-15-000036-v1.json
  kind: record
  date: 2026-12-15
created: 2026-12-19T00:24:50Z
updated: 2026-12-22T02:46:57Z
---

***

**Claim.** Max Guillabert proves in Lean that the set of solutions of
$n!=a_1!\cdots a_k!$ with $n-1>a_1\ge\cdots\ge a_k\ge2$ is finite.
This is the full statement of
[[problems/factorials_binomials/E0373/_index|Problem 373]].

**Submission note.** Palomar registered `PALOMAR-2026-12-15-000036`,
version 1, on 15 December 2026. It identifies the submitter as a
maintainer and gives no account name. The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49037565826)
for submission `i1ktwjmx1lpz` started on 12 December. The registry
gives this abstract.

> A Lean 4 proof of Erdős Problem 373 in its formal-conjectures form: the
> equation n! = a₁! ⋯ aₖ! with n − 1 > a₁ ≥ ⋯ ≥ aₖ ≥ 2 has only finitely
> many solutions. F. Luca (2007) proved that the abc conjecture implies
> this. The Lean proof bounds n − a₁ by 4 (log a₁)² with a 2-adic count,
> then applies abc to the consecutive pairs in (a₁, n] to bound a₁. The abc
> input is the abc theorem of openai/math (commit 0a7d702, 12 December
> 2026), in its constant form.

**Covers.** The set includes all tuple lengths together. The order allows
repeated factors, and each entry is at least two. The strict inequality
excludes $a_1=n-1$. The proof gives neither an explicit bound on $n$ nor
a list of solutions.

**Depends on.** Guillabert's theorem
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|Erdos373.erdos_373]]
applies `AbcCond.Erdos373.erdos_373_of_abc` to the constant form of
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|abc]]
in OpenAI's Lean development. The implication uses Bertrand's postulate,
a count of the powers of $2$ and abc on consecutive pairs in $(a_1,n]$.
The registered tree includes the proof of
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`, so the final
theorem has no abc hypothesis.

**Attribution.** The registered `formalization.yaml` names Max Guillabert
as author and maintainer. It credits Claude models with the proofs and
Lean development in a research process run by CRX, Codex with the port
to Lean `v4.34.1` and Claude with the port to Lean `v4.35.0-rc2`.

**Related results.** The records below were read on 2026-12-18.
[[problems/factorials_binomials/E0373/claims/2026_12_12_prizmic|Prizmic's record and repository]]
state the same theorem from the finite-set form of abc in the same
OpenAI release, by a different Lean proof of the implication. Prizmic's
Zenodo record was created at 19:51 UTC on 12 December, before Guillabert's
repository appeared at 21:05 UTC. Guillabert's README of 13 December cites
Prizmic's conditional proof in the Palomar registry. Neither work mentions
the other's unconditional theorem. The implication from abc is
[[problems/factorials_binomials/E0373/claims/2007_11_01_luca|Luca's refereed theorem]]
of 2007, which the README credits.
[[problems/factorials_binomials/E0373/claims/2026_12_18_hartley|Hartley's preprint]]
of 18 December credits both works and claims the case of two factorials by a
route that does not pass through abc.

**Formalization.** The default branch lacks two OpenAI modules required
by `ABC/Main.lean`. The
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/_index|registered revision]]
on the second branch includes both. It adapts four OpenAI files to
changes in Mathlib. Palomar reports verification of that revision with
`con-ron` and `nanoda` on Lean `v4.35.0-rc2`. Its automated review was
neutral and questioned the label "agent-reviewed" because the notes
describe a build and an axiom check.

**Dating.** The first commit is dated 12 December 2026 (21:02 UTC), and
GitHub's record, read on 2026-12-18, gives the repository's creation as 21:05
UTC that day. The merge of OpenAI's abc development that the proof uses is
dated 17:28 UTC the same day. GitHub's
[public events](https://api.github.com/repos/max-otc/crx-erdos-373/events)
include creation of the main branch at 21:05 UTC on 12 December. The
[activity log](https://api.github.com/repos/max-otc/crx-erdos-373/activity)
identifies the commit as `27617c22b`. The registry records a
verification of the entry's commit on 12 December 2026 (23:08 UTC) and its
automated review on 13 December 2026 (02:47 UTC).
The `submitted` date uses the start of the submission workflow on 12 December
2026 (23:00:22 UTC) as an upper bound. The entry gives no separate submission
time. Palomar registered it on 15 December (12:34 UTC).
The erdosproblems.com page of the problem, as read on
2026-12-18, does not cite this repository, and its list of proof claims was
empty. No submission to erdosproblems.ai is known, and erdosproblems.ai listed
no claim on the problem when read on 2026-12-18.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline on Lean `v4.35.0-rc2`. Comparator accepted
`Erdos373.erdos_373` against `Challenge.lean`. The
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 101,322 constants in the proof's
dependency closure from an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The type matched the
challenge and all 307 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full problem (**refutation-failed**). A distinct GPT-6 grader
working in a fresh context
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The replay includes the dependencies from OpenAI's proof
as ported in this tree. The statement review covers only the finiteness
theorem.
