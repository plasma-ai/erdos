---
name: problems/factorials_binomials/E0373/claims/2026_12_12_guillabert
title: Guillabert's Lean derivation of finiteness from OpenAI's abc theorem
desc: |
  Max Guillabert's Lean repository of 12 December 2026 states, with no
  hypothesis, that $n!=a_1!\cdots a_k!$ has only finitely many nontrivial
  solutions, from the constant form of the Lean proof of abc in OpenAI's
  repository. Its default branch lacks two OpenAI modules the proof imports;
  a second branch holds them, and the Palomar registry lists that branch and
  records a check. Unrefereed, not built here.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: 2026-12-12
links:
- url: https://github.com/max-otc/crx-erdos-373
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
updated: 2026-12-20T03:10:41Z
---

***

**Claim.** Guillabert claims the statement of
[[problems/factorials_binomials/E0373/_index|Problem 373]]. Max Guillabert's
Lean 4 repository *Erdős Problem #373: Lean 4 proof*, in the public
repository `max-otc/crx-erdos-373`, states the theorem `Erdos373.erdos_373`
with no hypothesis: the set of solutions of $n!=a_1!\cdots a_k!$ with
$n-1>a_1\ge\cdots\ge a_k\ge2$ is finite. The statement is recorded from the
Lean source on the library page
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|erdos_373]];
the set and the theorem are those of the formal-conjectures file for the
problem. The proof applies a Lean proof of the implication from the abc
conjecture, in a file that imports only Mathlib, to the theorem
`abc.variants.lt_constant_mul` of the Lean development in OpenAI's
repository, the form of abc with a constant for each exponent. The
conditional proof uses Bertrand's postulate, a count of the powers of $2$
and abc on the consecutive pairs of the interval $(a_1,n]$; its constant is
not explicit, so it gives no bound that can be computed.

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

**Depends on.** The theorem
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|Erdos373.erdos_373]]
of the repository, which rests on the constant form of the theorem
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|abc]]
of OpenAI's Lean development. That development is not refereed, and no check
of it was made here.

**Standing.** Claimed. The repository is unrefereed software, and no independent
human review of its mathematics was found. Its metadata says that the proofs and
the Lean development "were written by AI systems", Claude models with a port by
Codex, in a research process run by CRX, and its README says that "No human
mathematician has checked the proof." One outside party reports a check,
recorded here as its statement and not as acceptance. The Palomar entry
records the theorem, at the first commit of the repository's second branch
and on Lean `v4.35.0-rc2`, as verified on 12 December 2026 (23:08 UTC) with
the kernels `con-ron` and `nanoda`, with `propext`, `Quot.sound` and
`Classical.choice` as the permitted axioms. Its automated review of 13
December (02:47 UTC) has the outcome "neutral" and one warning: that the
label "agent-reviewed" suggests a separate review where the notes record only
a build and an axiom check. The entry was read from the registry on
2026-12-19, and its check was not replayed here. The statement was read here
in the Lean source and the proofs for their structure; that reading is not an
acceptance.

*Other claims of the same statement.* The records below were read on
2026-12-18.
[[problems/factorials_binomials/E0373/claims/2026_12_12_prizmic|Prizmic's record and repository]]
are about an hour earlier the same day and state the same theorem from the
other form of abc in the same OpenAI release, by a different Lean proof of
the implication. A later commit of this repository cites Prizmic's
conditional proof in the Palomar registry as the same statement with abc as
a hypothesis; neither work mentions the other's unconditional theorem. The
implication from abc is
[[problems/factorials_binomials/E0373/claims/2007_11_01_luca|Luca's refereed theorem]]
of 2007, which the README credits.
[[problems/factorials_binomials/E0373/claims/2026_12_18_hartley|Hartley's preprint]]
of 18 December credits both works and claims the case of two factorials by a
route that does not pass through abc.

**Formalization.** The repository's README and metadata report that the
theorem depends only on `propext`, `Classical.choice` and `Quot.sound`. On the
default branch the metadata says that the build behind that report was of the
same derivation inside a larger development, from which this package was cut.
As published, that branch cannot be built: its copy of OpenAI's files lacks
two modules that OpenAI's `ABC/Main.lean`, which the proof imports
directly, needs through its own imports, and its checksum list lacks
them too. The repository's second branch, whose commits are dated 12
and 13 December 2026, holds both modules, on a later version of Lean,
with four OpenAI files changed for names that changed in Mathlib; the
registry's entry is of that branch, and records a build of it and a check
by two kernels, as the Standing paragraph says. A text search of the
Lean files on both branches found `sorry` only in the challenge file and no
declared axiom or `native_decide`. Nothing was built or replayed here, so the
development is not `formalized` evidence here. The library card
[[../library/factorials_binomials/guillabert_2026_crx_erdos_373/_index|guillabert_2026_crx_erdos_373]]
records the commits, the pins and the comparison with OpenAI's files.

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
