---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope
desc: |
  Second-cycle review and grading of the Problem 1163 claim as a full answer
  to the question as the problem page's Formulation reads it: verdict
  refutation-failed, the question found answered.
created: 2026-12-07T22:30:40Z
updated: 2026-12-07T22:30:40Z
---

# group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/_index|..]]

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/grade|grade]]: Pass for the second-cycle report on the Problem 1163 claim taken as a full
answer: the verdict refutation-failed and the finding that items 1 to 4
answer the question as the Formulation reads it are upheld, one change to
the Covers paragraph is ordered, and five defects of the assignment are
resolved.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/review|review]]: The second-cycle reviewer's report of 2026-12-07 on the Problem 1163 claim
taken as a full answer: verdict refutation-failed, the Lean targets found to
state the property of the Statement as the problem page's Formulation reads
it, and the question so read found answered, with two changes of wording
offered for the Covers paragraph.

***

## What this record is

A second cycle, after the
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/_index|statement-fidelity review]]
of the same seven Lean targets. That review examined the problem page when it
adopted no reading of the question, and found the claim partial against a
Statement so left open. The problem page now gives the Statement with a
Formulation, which reads the question as asking for limit laws for the
factorization of the order of a subgroup drawn uniformly from all the
subgroups of $S_n$, and the claim page records the claim as a full answer in
that reading. This record was commissioned on the pages in that state. It asked
two things: whether the Lean targets state the property of the Statement as the
Formulation reads it, and whether they answer the question so read.

## Subject custody

The retained review inputs under `evidence/assets/full_scope/` are:

- `mathematical_subject.md`, cut without change from two pages as they stood at
  the freeze, 2026-12-07T21:57:32Z: the Statement and the Formulation of the
  Problem 1163 page, and the Claim paragraph, the Submission note and the
  Covers paragraph of the claim page;
- `Challenge.lean`, the external tree's statement file, with the six
  definitions and the seven target statements;
- `assignment.md`, the reviewer's assignment.

The reviewer and the grader also read four files in an extracted, unbuilt copy
of the held [source archive](../../assets/erdos_1163_formalization.tar.gz), the
tree of the `plasma-ai/erdos-1163` repository at revision
`2ab8c143282e1bd8b0487968a7ecc90e951d66dd`:

- [Challenge.lean](https://github.com/plasma-ai/erdos-1163/blob/2ab8c143282e1bd8b0487968a7ecc90e951d66dd/Challenge.lean)
- [Solution.lean](https://github.com/plasma-ai/erdos-1163/blob/2ab8c143282e1bd8b0487968a7ecc90e951d66dd/Solution.lean)
- [Erdos1163/Statement.lean](https://github.com/plasma-ai/erdos-1163/blob/2ab8c143282e1bd8b0487968a7ecc90e951d66dd/Erdos1163/Statement.lean)
- [Erdos1163/PalomarOrderModel.lean](https://github.com/plasma-ai/erdos-1163/blob/2ab8c143282e1bd8b0487968a7ecc90e951d66dd/Erdos1163/PalomarOrderModel.lean)

They read the Mathlib source at `v4.35.0` from a copy supplied beside the
extracted tree; each record lists the files and declarations it relied on.
They read the rule pages at the freeze:
`docs/verification.md` in full, `docs/anatomy.md` "Tiers" and "Problems and
claims", and the two statement-fidelity sections of `docs/lean_authoring.md`.
For its check of the subject the grader also read the two pages in full as they
stood at the freeze, and for its check of the assignment the first cycle's
report. Both found the subject's `Challenge.lean` byte for byte the tree's, and
the grader found every block of the subject to be its page's text unchanged.

The first cycle read the tree of the repository's first commit,
`80c3d80830119affc30399d66dcc2e5b91eec7b9`. The held tree is that of the second
commit; the two differ in `README.md`, `blueprint/proof.md` and
`formalization.yaml` and in no Lean source, as the first record's index page
states, and the card's [replay receipt](../replay_receipt.md) records that the
held tree matched the source repository at the held commit.

## Who reviewed and who graded

- **The reviewer.** Claude Fable 5.2 at high effort, on 2026-12-07, in a fresh
  context given only the assignment and operating instructions that say where
  the files are. It could not compile: the tree was not built. The source's
  `formalization.yaml` names that model, with another, among those that
  "checked the statements against the problem and its sources". The report
  discloses its model. The grader, which read the claim page's standing text
  for its check of the subject, recorded the overlap and ruled that the rule
  asks for a fresh context and isolation, not for a model, and that no item
  of the report depends on a contributor's work.
- **The grader.** Claude Sonnet 5.5 at high effort, on 2026-12-07, in a fresh
  context distinct from the author and the reviewer. Its model is not among
  the systems the source names. Its grade is the one that authorizes anything.

The Formulation and the Covers paragraph under review were written for Plasma
AI with Claude Fable 5.2, the reviewer's model, in a context that neither the
reviewer nor the grader saw. The grade of record was made on a different
model, with its own reading of the targets and its own attacks. The filled
operating instructions and the grader's task name local paths and are kept
outside the repository.

## Verdict and findings

The [report](review.md) gives the verdict "**refutation-failed**". The
[grade](grade.md) is "**Pass**", with "**Verdict accepted:
refutation-failed**".

- **Finding A, the target and the Statement.** The report finds: "The Lean
  definitions state the Statement's property in the reading the claim fixes",
  and "No choice found changes which objects have the property". The grade
  upholds it, adding that item 4 "is a
  total-variation approximation to a moving law and not a limit law; the limit
  laws of the factorization are items 1 to 3".
- **Finding B, the answer.** The report's answer is "**Yes**": "Every part of
  the factorization has its limit law, in both parities". Item 2 gives the set
  of prime divisors, item 3 the exponent of $2$, and item 1 the exponent of
  $3$, which is $0$ for even $n$ and $1$ for odd $n$ with probability tending
  to $1$, and that of every prime $p\ge5$, which is $0$. The grade accepts
  "**yes**": "Nothing of the question as read is left without a statement.
  Items 5 to 7 add nothing to that answer and take nothing from it."
- **What the answer does not contain**, and the question as read does not ask:
  in the grade's words, "rates, a closed-form description of the finite law,
  the other two readings".

The report's strongest attack aimed at the exponent of $3$: the event of item
2 leaves it free, and only item 1, which fixes the odd part of the order,
gives its law. Its program `util/model_check.py` evaluates the finite law of
item 4 up to $n=40001$ by two arithmetic routes and compares it with the
constants of items 1 to 3, with three altered normalizations as controls. The
grader ran it, reproduced its output, and recomputed the model's moments by
another method in `util/grader_moment_check.py`. Both records say that the
computation tests the consistency of the items with one another and is no
evidence for any of the seven theorems.

## Exposures, defects and rulings

The reviewer disclosed one exposure: the repository's general instruction file
for coding agents reached its context when it first opened a file. The grader
ruled it immaterial by the content test of `docs/verification.md`
"Independence and the assignment", and ruled the reviewer independent. The
grade records the grader's own exposures: the first cycle's report, read for
its check of the assignment; the two full pages, read for its check of the
subject, whose standing text it used only for its ruling on the reviewer's
model; two general instruction files; one listing of the top level of the
extracted tree, of which it opened no excluded file; and departures from its
shell instructions that touched no excluded text.

The grade resolves five defects of the assignment, and rules that none leaves
the verdict unsupported:

- **Two clauses of the Covers paragraph quote files the assignment bars.** The
  sentence on what `formalization.yaml` says of item 5 and the clause on what
  the README draws from Dixon's theorem could be checked by neither the
  reviewer nor the grader. The grade rules the reviewer's handling sound and
  leaves both attributions outside what this record covers.
- **The Formulation leans on the page of Problem 1162** for the meaning of
  "statistical theorem", and that page is outside the read set. The report
  judged against the Formulation's own words; the grade rules the handling
  sound.
- **The list of the first cycle's attacks omits one observation of that
  report**, an example of a subgroup of order $18$ which shows that the event
  of item 2 does not fix the order's form, the fact on which this report's
  strongest attack also turns. The grade rules that attack structurally
  different, since it asks a question that only the Formulation poses.
- **The cut kept one clause on standing**, the end of the Covers sentence that
  says the page records the claim as full. The grade rules it not material:
  the assignment states the same decision, and nothing in the report follows
  it.
- **The report does not record, under its premises, the sentence of the
  documentation of `Challenge.lean`** that names what the proofs use. The
  grade rules that it names no corpus claim and is not material.

The grade rules the report's attacks structurally different from the first
cycle's, as `docs/verification.md` "Independent routes and repeated review"
requires. It disagrees with the report on five points, none an error of fact
or of mathematics: among them, that the report's "The Covers paragraph survived
the attacks" holds only apart from the two attributions above, and that the
replacement the report offers for the sentence on item 1 is required, not
optional.

## The assignment and its template

The assignment was written from
`scripts/review/templates/assignment_second_cycle.md` with seven sentences
changed, because the template's words would not have been true of this review:

- its opening says that this review asks two things "which an earlier review
  did not ask of the Statement as the problem page now gives it", where the
  template has "that an earlier review did not ask";
- section 3.2 says that the extracted copy "has not been built", where the
  template has "built";
- section 3.3 places the Mathlib and core sources "in copies supplied beside
  the extracted tree", where the template has "in the tree's package folder",
  and section 4 asks for paths relative "to the supplied source roots";
- section 3.5 says that the reviewer cannot compile Lean, where the template
  offers compilation against a built tree;
- section 7 says that the first cycle "was not asked the two questions of this
  assignment of the Statement as the problem page now gives it", and that
  those questions are surfaces it "did not attack against the Statement as
  the problem page now gives it", where the template says that it was not
  asked whether the targets answer the Statement's question and did not
  attack those surfaces. The first cycle was asked whether the claim was full
  or partial, against a Statement of which the problem page then fixed no
  reading, and the assignment lists that question among its attacks.

The grader's task and the reviewer's operating instructions were changed in the
same way where they speak of a built tree and of compiling.

## Changes made in filing

`scripts/review/file_record.py` put page metadata (a `name`, a `title` taken
from the first heading and a `desc`) before the first heading of `review.md`
and `grade.md`, and the separator `***` after it; the two descriptions were
then wrapped by hand. No other byte of the two records changed, and the two
programs under `util/` are kept as written.

## The claim page since the freeze

Two sentences of the Covers paragraph differ from the reviewed text, each
changed word for word as the records give them:

- The grade's change, on what item 1 gives: "By item 1 the order is, with
  probability tending to $1$, a power of $2$ for even $n$ and $3$ times a
  power of $2$ for odd $n$, so that for odd $n$ the exponent of $3$ is $1$."
  now reads "By item 1 the order is, with probability tending to $1$, a power
  of $2$ for even $n$ and $3$ times a power of $2$ for odd $n$, so that, with
  probability tending to $1$, the exponent of $3$ is $0$ for even $n$ and $1$
  for odd $n$, and no prime $p\ge5$ divides the order." The grade says that
  its verdict holds for the page once this change is made.
- The report's replacement for the sentence that says which items give the
  limit laws, which the grade rules not required and covered by its verdict
  if taken: "The question as read asks for these limit laws; items 1 to 4 give
  them, and this page records the claim as full, so the problem's standing is
  solved in this reading and in no other." now reads "The question as read
  asks for these limit laws; items 1 to 3 give them, item 4 adds the whole law
  of the order up to an error that tends to $0$ in total variation, and this
  page records the claim as full, so the problem's standing is solved in this
  reading and in no other."

Outside the reviewed paragraphs, the claim page's description and Acceptance,
the problem page's Status, Formalization and assessment, and the source card
and its evidence pages say that this record is filed. No other reviewed
sentence has changed.

## What the record does not cover

The record compares statements with the question as the Formulation reads it.
It checks no proof: the card's [replay receipt](../replay_receipt.md) of
2026-12-05 checks the proof terms. It takes as given that each Lean target
states its item of the Claim paragraph, which the first record examined, and
that the supplied files are those of the repository at the named commit, which
the receipt records. In the grade's words it does not cover "whether the
Formulation is the right statement of the problem, or the other two readings",
nor "the standing recorded on the problem page or the claim page and the
decision to record the claim as full, which are the corpus's". Nor does it
cover the theorem of Erdős and Turán, Dixon's theorem, the two attributions to
`formalization.yaml` and the README, any credit the source gives, or whether
the result is new. Nothing was compiled; both records list four points that
only compiling would settle, which belong to the mechanical record. It asserts
no numerical tier.
