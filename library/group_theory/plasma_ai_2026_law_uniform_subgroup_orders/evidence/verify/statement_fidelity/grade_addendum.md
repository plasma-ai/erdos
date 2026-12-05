---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_addendum
title: "Grade addendum: the reviewer's model (Problem 1163 targets)"
desc: |
  The grader of record's ruling of 2026-12-05 on one fact it was told after
  grading: that the reviewer's model is one of the systems the source names
  as contributors to the Lean formalization. The grade stands, with one
  stated limit.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Grade addendum: the reviewer's model (Problem 1163 targets)

***

Date: 2026-12-05 UTC. Written by the grader of record, in the same context as
the grade in `grade.md`, which this addendum does not change.

## What this rules on

The commissioner has told me one fact that the report does not state. The
reviewer ran on the model GPT-6.2 Astra, at its highest reasoning effort, in a
fresh context given only the assignment and operating instructions. The
external source's metadata names that model among the systems that contributed
to the Lean formalization under review, under human direction, including the
distinct-order bounds. I took this from the commissioner. I did not read the
source's metadata, which is outside my read set. The question is whether this
disqualifies the reviewer or leaves the verdict unsupported, under
"Independence and the assignment" of `docs/verification.md` and the content
test of check 05 of my grade.

## Ruling

**The overlap does not disqualify the reviewer.** The rule bars a reviewer who
is the author, a collaborator who helped construct the subject, or someone whose
purportedly independent context already built on it. It makes independence a
matter of role and context. A model's identity is not a role. The report
records a fresh context, no part in writing the claim, the problem page or the
development, and no exposure to excluded material. The commissioner says that
the reviewer's context had no access to the authors' work or contexts. Nothing
in the record contradicts this. Sharing a model with a contributor is therefore
not a breach, and it was not required to be disclosed ("the model when
disclosed").

**Content test.** I re-read the report for anything that could only have come
from the authors' side. I find none. Every fact it uses comes from the frozen
subject, the four allowed Lean files, Mathlib and Lean core sources, or the
rule pages. The names it uses beyond those (the Dixon and Erdős-Turán theorems,
the comparator selection, the axiom list, the lemma
`orderModelProbability_eq_configuration`) are all in the subject or in an
allowed file. It cites no blueprint, README, credit, working note or other
module.

**Softened attacks.** I find none. The report's strongest attack
succeeds against an implication reading of Covers sentence 3, and the report
says so and proposes an edit. It finds the repository-wide absence claim in
Covers sentence 6 unsupported. It raises the "positive power of two" mismatch,
works the `n = 3` and `n = 4` model values by hand (I recomputed both), and
leaves its compile-only checks marked as not run. It did not turn a hard point
into an easy one: the existential sequence, the installed instance and the
junk values at small degree are each examined, not waved through. The direction
and strength of its attacks follow from the Lean text, as shown in check 05.

## Limit that remains

The content test cannot exclude a correlated blind spot. A reviewer built on the
same model as a contributor could share a misreading that neither would notice,
such as an assumed convention in a definition. The report's agreement with the
authors' statements is therefore weaker evidence than it would be from an
unrelated model. For that reason my grade does not rest on the report's
reading. Its pass and verdict rest on my own reading of `Challenge.lean`, the
three allowed files and the pinned Mathlib and Lean sources, my own hand
computations and my own attacks, all recorded in `grade.md`. I reached the same
findings on every target and on every Covers sentence by that separate reading.
The one point on which a shared blind spot could still hide, the elaboration of
the definitions as read, I resolved from the elaborator and library sources, and
I listed what only a compile would confirm.

## Standing of the grade

The grade stands: **pass**, verdict **refutation-failed**, claim partial, with
the two Covers changes of `grade.md` unchanged. It stands with this limit, which
is the limit above and nothing else.

A reader of the record should take three things from the overlap. The reviewer
is independent in the sense the rules require. The reviewer's model is one the
source names as a contributor, so correlated error cannot be excluded by the
content test alone. That is why the grade's own finding is a second, separate
reading and does not lean on the report's. The record should carry the model
name with the report, since the report does not.
