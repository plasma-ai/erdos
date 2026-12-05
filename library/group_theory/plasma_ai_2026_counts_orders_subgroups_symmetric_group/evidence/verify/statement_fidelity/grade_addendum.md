---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade_addendum
title: "Grade addendum: the reviewer's model (Problem 1162 targets)"
desc: |
  The grader of record's ruling of 2026-12-05 on one fact it was told after
  grading: that the reviewer's model is one of the systems the source names
  as contributors to the Lean formalization. The grade stands, with one
  stated limit.
created: 2026-12-05T06:41:47Z
updated: 2026-12-05T06:41:47Z
---

# Grade addendum: the reviewer's model (Problem 1162 targets)

***

**Date.** 2026-12-05 UTC. Written by the grader of record, in the same context
as the grade in `grade.md` beside it. The grade and the report are unchanged.

**What this rules on.** The commissioner has told me one fact I did not have
when I wrote the grade: the reviewer ran on the model GPT-6.2 Astra, at its
highest reasoning effort, in a fresh context given only the assignment and
operating instructions. The external source's own metadata names that model
among the systems that contributed to the Lean formalization under review. My
grade said the reviewer's model "is not disclosed"; that was true of what I was
given, and this addendum supplies it. The question is whether the overlap
disqualifies the reviewer or leaves its verdict unsupported.

**The rule.** "Independence and the assignment" bars a reviewer who is the
author, a collaborator who helped construct the subject, or someone whose
purportedly independent review context already built on it. It places
independence in the context: a distinct, isolated assignment that is not a
step in the author's own loop. It also says that changing or splitting models
inside the author's working context creates no independence. Read together,
the rule tests whether the reviewer's context touched the authors' work, not
which model ran in it. A model that appears among a source's contributors, but
runs in a fresh context that holds none of that work, is not a collaborator in
the sense of the rule. On the facts given (fresh context, only the assignment
and operating instructions, nothing outside the assignment's section 3.3), the
reviewer is not disqualified.

**The content test, applied to the report.** I asked whether anything in the
report could only have come from the authors' side, and whether any attack was
softened.

- Nothing in the report requires knowledge outside the allowed material. Every
  fact it uses is in the frozen subject, the allowed tree files, the pinned
  sources or the rule pages. I found no use of the source's metadata, README,
  blueprint or proof notes, and no claim that I could not trace to the allowed
  files.
- The direction of its attacks is the direction the assignment's section 1 and
  six questions set. I found no attack that the authors' side could have
  steered it away from, and the report names no result of the formalization
  that the allowed files do not show.
- One place leans toward the authors. The report judges Covers sentences 2 and
  5 correct "collectively", where I find them imprecise as written, and its
  first proposed replacement says the limit "gives the requested asymptotic
  formula" without the reading under which that holds. That is a lenient
  reading of the page's own wording, not knowledge from the authors' side, and
  the grade already corrects it with its own replacements. I found no other
  softening. The report's attacks on the Lean statements are no weaker than the
  assignment required, and all of its findings that I could check I confirmed.

**The limit.** One risk is specific to the overlap and the content test cannot
exclude it: a reviewer of the same model family as a formalizer may share a
systematic habit of reading, so that an error in a statement could look right
to both. This is a correlated-error risk, not a breach of isolation. The
verdict does not rest on the reviewer's reading alone. I read `Challenge.lean`,
the statement module and the Mathlib definitions myself, with a different
model, and made attacks the report did not make (truncating division, name
capture by the extra `open`, the dummy value of `subst`, vacuity of the
hypotheses); each failed. The residual check that only compiling could settle,
named in the grade, applies equally to both of us.

**Ruling.** The overlap does not disqualify the reviewer and does not leave
its verdict unsupported. The grade stands: **pass**, with the verdict
**refutation-failed**, the scope finding (full, under the stated readings) and
the three Covers replacements all unchanged. It stands with one stated limit,
the correlated-error risk above, which my independent reading bounds.

**What a reader of the record should take from it.** The report is an
independent review by the rule's test, and its model is on record. A reader
should not count the report and the formalization as two unrelated minds that
happen to agree, since the reviewer's model is one the source names as a
contributor. The weight of the finding comes from the isolated context, the
checks I repeated, and my separate reading of the targets.
