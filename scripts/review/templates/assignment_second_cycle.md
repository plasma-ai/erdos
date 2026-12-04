# Assignment: second-cycle review of a claim recorded as a full answer, against its Lean targets (Problem {{NUM}})

This assignment is complete in itself. Read all of it before you read anything
else.

## The question

{{QUESTION}}

This review asks two things that an earlier review did not ask.

1. **Is the target the Statement's property?** Do the Lean definitions, in the
   reading the claim fixes, state the property that the problem's Statement
   states, as the problem page gives the Statement and its notes?
2. **Does the claim answer the question as the Statement poses it?** The claim
   is recorded as a claim of the whole problem. Decide whether what the Lean
   targets prove answers the Statement's question, and answer in one of three
   words: **yes**, **no**, or **in part**, with your reasons.

It is a review under `docs/verification.md` and `docs/lean_authoring.md`, run
with the whole report contract and a charge to refute. It does not ask whether
the proofs are correct: a separate mechanical record covers the build and the
kernel. It does not ask who proved the result first or whether it is new.

It is a second cycle. An earlier review examined the same Lean targets against
the same Claim paragraph, when the claim was recorded as a partial one. Section
7 lists the attacks that review made and requires yours to be structurally
different.

## Who reviews

This assignment is for a reviewer in a fresh context, given only this
assignment, who took no part in writing the claim, the problem page, the Lean
development or the earlier review, and who has not seen the context in which
they were written. If that is not true of you, write so in the report file named
in section 5 and stop. A grader distinct from you and from the authors grades
your report; you do not grade it.

Sections 1 to 7 follow the order of the list in `docs/verification.md`, section
"Independence and the assignment".

## 1. Refutation charge

Your charge is to refute. Try to show that the claim, recorded as a full answer,
says more than its Lean targets give. In particular, try to show any of these:

- that the property the Lean definitions state is not the property of the
  Statement: that the reading the claim fixes departs from the Statement or from
  the notes the problem page gives with it, in a way that changes which objects
  have the property, or that the claim's description of its reading leaves out a
  choice the Lean makes;
- that the targets do not answer the Statement's question: that what they prove
  is a restatement of the property and not an answer to it, or decides nothing
  that the property's definition does not already decide, or leaves open cases
  the question plainly covers, or answers a narrower or a different question;
- that the targets answer the question only in part, and exactly which part they
  leave;
- that a sentence of the Covers paragraph is false of the targets, or claims
  more than they give, or less than it should say to be accurate;
- or that the subject fails an item of the audit checklist in section 4.

Agreement is not the goal. A finding that the claim stands as a full answer
needs a report that exhibits serious attempts to break it. A finding of "no" or
"in part" is as welcome as "yes" if it is the one the material supports.

## 2. Claim statement, conventions and consumed ledger rows

**The claim.** The claim is the text of the Claim and Covers paragraphs
reproduced in `mathematical_subject.md`, read against the problem's Statement
and the paragraphs of the problem page reproduced with it in the same file. The
paragraphs themselves are the claim; this table only says which Lean target
carries which part:

{{CLAIM_ROWS}}

Give these findings, each with its reasons:

- **Finding A, the target and the Statement.** Whether the Lean definitions
  state the Statement's property in the reading the claim fixes. List every
  choice the reading makes that the Statement leaves open or decides otherwise,
  and say for each whether it changes which objects have the property.
- **Finding B, the answer.** **Yes**, **no** or **in part**: whether the targets
  answer the question as the Statement poses it. If "in part", say exactly what
  is answered and what is not.
- A finding on each sentence of the Covers paragraph that asserts something.
- One verdict on the claim as a whole, as section 4.6 defines the words here.

Where a sentence of the claim is wrong or imprecise, give the exact sentence and
an exact replacement; the grader rules on what follows for the page.

**What is not the claim.** {{NOT_CLAIM}}

**Conventions.** The Lean files fix their own conventions in their module
documentation and definitions. This assignment adds no convention.

**Explicit assumptions.** This review takes two things as given, and they are
not under review here: that the supplied Lean files are the files of the
external repository named in section 3.2 at its named commit, which a separate
mechanical record compares; and that each Lean target states the item of the
Claim paragraph that the table pairs it with, which the earlier review examined.
You may still report a mismatch if you meet one. Record both under the report's
Premises part.

**Consumed ledger rows: none.** This list was derived from the frozen bytes of
the mathematical subject. The Claim and Covers paragraphs name no native corpus
claim (no L-number). If you find that the subject consumes a corpus claim,
disclose the omission in the report as an assignment defect; the grader resolves
it.

## 3. Exact subject

### 3.1 The corpus subject

The subject is frozen under `{{ASSETS}}` of the corpus repository, as of
{{FROZEN}}:

- `{{ASSETS}}mathematical_subject.md`: the problem's Statement{{SUBJECT_EXTRA}}
  and the claim's Claim and Covers paragraphs, cut from the corpus pages at the
  commit of {{FROZEN}} to a reviewer's subject under `docs/verification.md`
  "Independence and the assignment", item 3. It is the pages' text unchanged;
  each section heading names the page it was cut from.
- `{{ASSETS}}Challenge.lean`: the external repository's statement file, with the
  definitions and all the target statements.

These are the only pages you read from the corpus about the subject.

### 3.2 The external source

The Lean development is the public repository `{{REPO}}` at commit `{{COMMIT}}`,
on Lean and Mathlib `{{TOOLCHAIN}}`. The corpus holds that tree as an archive.
You are given an extracted, built copy of it to read; your operating
instructions say where it is. `Challenge.lean` there is the same file as the one
in section 3.1.

### 3.3 What you may read

1. This assignment.

2. The two files of section 3.1, in full.

3. In the extracted copy of the external tree, these files and no others:
   {{LEAN_FILES}}. Read the statements and definitions. Proof text that is
   visible in them is not under review and is not audited.

4. The source of Mathlib, and of Lean's core library, at the revisions the tree
   pins, in the tree's package folder, for the definitions that the target
   statements reach. Record in the report each file and declaration you relied
   on.

5. These rule pages of the corpus, at its commit of {{FROZEN}}, by
   `git show <that commit>:<path>`:

   - `docs/verification.md`, in full;
   - `docs/anatomy.md`, for its sections "Tiers" and "Problems and claims";
   - `docs/lean_authoring.md`, for its sections "Statement fidelity and data
     discipline" and "Statement fidelity and validation".

   Each command prints the whole page. The pages' other sections hold general
   rules and no text about this subject.

The mathematical subject keeps the links that its pages carry. Do not follow
them.

### 3.4 What you may not read

- Any other text of the corpus. In particular: the problem page and the claim
  page themselves, in any checkout or at any commit, since the mathematical
  subject is your only copy; the source card, its result pages and its
  mechanical record; the earlier review, its report, its grade, its assignment
  and its support files, in any copy, of which section 7 gives you all you may
  know; any other page, research note, evidence folder or review record; and the
  corpus's history. Run no git command on the corpus except the
  `git show <commit>:<path>` commands of section 3.3. Never run `git show` on a
  commit without a path, and run no `git log`, `git blame`, `git branch`,
  `git grep` or other search of the repository. Do not list or search the
  working tree.
- Anything else in the external tree: its README, its `formalization.yaml`, its
  `blueprint/` and any paper, its `scripts/`, its vendored libraries, and every
  Lean module other than those section 3.3 lists.
- The corpus repository's pull requests, issues and their comments.
- Anything in the working storage that holds this assignment other than this
  assignment, the files section 3 names and the files you write yourself.
- Anything about the problem or the result from outside: erdosproblems.com and
  erdosproblems.ai, the external repository's page on its host, web pages, forum
  or chat threads, papers and preprints, the papers the problem page cites among
  them. Make no web search on the subject.

### 3.5 How you work

- You read, and you may compute. You may write small Lean files of your own and
  compile them against the built tree; keep them as section 5 says. Do not
  rebuild the tree, and install nothing.
- You contact no one. Send no message, post nothing, and open no issue or
  comment. If something in this assignment blocks you, record it in the report
  as an assignment defect and go as far as the assignment allows.
- You write only the report and the support files named in section 5. You run no
  git command that writes, in any repository.
- If excluded material reaches you, stop reading it. Disclose in the report's
  independence record exactly what you received and how. The grader rules on
  whether it matters.

## 4. Audit checklist and report contract

The complete report contract and audit checklist of `docs/verification.md` at
the corpus commit are copied below without change: the shared report contract
(4.1), the shared audit checklist (4.2), and the Erdos-specific whole-claim
report (4.3) and audit checklist (4.4), which govern the report's part names and
its checklist here. Section 4.5 copies the statement-fidelity rule of
`docs/lean_authoring.md`, and section 4.6 the verdict words the rules allow.

This review seeks no numerical tier: the Lean development is outside the
corpus's own Lean closure. It is nevertheless run under the whole contract. For
the claim, the report gives an explicit verdict on every item of the Erdos audit
checklist (4.4), with a reason for each item that does not apply, and marks each
shared canonical failure mode and each named pattern of the shared checklist
(4.2).

The report has one Subject and independence part, the mathematical parts
(Restatement, Checklist, Weakest steps, Strongest attack, Premises, and the
verdict and its limitations) for the one claim, a part that gives Finding A,
Finding B and your finding on each asserting sentence of the Covers paragraph,
and a part that explains how your attacks differ from the first cycle's, as
section 7 asks. In the Restatement, state the Statement's property and the
Lean's property side by side in ordinary mathematical words before you compare
them. Under "Verdict and grading", give your verdict and limitations only; the
grading is the grader's.

In the report:

- Identify yourself by role and by the independence facts that qualify you
  (fresh context, isolation, and your model if you disclose it), never by the
  name of a person, agent, session or tool harness.
- Name the corpus subject by the repository-relative paths of section 3.1 and
  its freeze time, {{FROZEN}}.
- Name the external source as section 3.2 gives it; it is the external version
  this review relies on. Name no corpus commit, tree or blob id and no per-file
  hash.
- Give the UTC date of your examination, and list the material you were allowed
  and the material you actually read, the Lean and Mathlib files among it by
  their paths relative to the tree or its package folder.

### 4.1 Report contract

Copied from `docs/verification.md`, section "Report contract — void if any part
is missing":

{{CONTRACT}}

### 4.2 Audit checklist

Copied from `docs/verification.md`, section "Audit checklist — the canonical
failure modes":

{{CHECKLIST}}

### 4.3 Erdos-specific whole-claim report

Copied from `docs/verification.md`, section "Erdos-specific", subsection
"Whole-claim report":

{{ERDOS_REPORT}}

### 4.4 Erdos-specific audit checklist

Copied from `docs/verification.md`, section "Erdos-specific", subsection "Audit
checklist":

{{ERDOS_CHECKLIST}}

### 4.5 Statement fidelity

Copied from `docs/lean_authoring.md`, section "Erdos-specific", subsection
"Statement fidelity and validation", its first paragraph:

{{FIDELITY}}

### 4.6 Verdict words

The rules allow only these verdict words. Copied from `docs/verification.md`,
section "Grading and claim standing":

{{VERDICT_ONE}}

{{VERDICT_TWO}}

Copied from `docs/verification.md`, section "Erdos-specific", subsection
"Durable reports and current standing":

{{VERDICT_THREE}}

Give one verdict for the claim, written in full. Here the words mean this. Use
**refutation-failed** when Finding A is that the target is the Statement's
property in the reading, Finding B is "yes", and the Covers paragraph survives
your attacks. Use **refuted-as-stated** when you show that the target is not the
Statement's property, or that the targets do not answer the question, or answer
it only in part, or that a sentence of the claim is false of the targets; say
exactly which and why. Use **proof defective; statement unresolved** when the
supplied material does not let you decide, and say what is missing. Findings A
and B are given in their own words whatever the verdict.

## 5. Report location and durable home

Write the report to `{{VERIFY}}review.md`.

Keep your independent reasoning in the report itself. Cite each Lean declaration
you rely on by its file and name. If you write Lean files or other code, put
them in `{{VERIFY}}util/`, and give in the report each file's path, what it
does, the exact command that compiles or runs it and what it printed. Keep
temporary work in your own scratch directory, outside the working tree.

The record's durable home in the corpus is the card's verification folder,
`{{CARD}}evidence/verify/`, where the record is filed after grading. You write
nowhere else in the corpus.

## 6. Dependency standing at verdict filing

No corpus claim is consumed (section 2), so there is no dependency standing to
check, and you do not read the claim ledger. Under the report's Premises part,
record that no corpus claim is consumed; record the Lean and Mathlib
declarations your verdict rests on, with your reading depth for each; and record
the two explicit assumptions of section 2.

## 7. Batch reproduction leg and second cycle

`docs/verification.md`, section "Independent routes and repeated review",
requires a structurally disjoint reproduction leg for a batch whose verification
relies on computation. This is not a batch.

This is a second cycle, so the second-cycle requirement of that section applies:
"A second independent cycle is a fresh adversarial review, not a countersign of
the first. Its assignment identifies the first cycle's attacks from the frozen
report and requires structurally different ones: another attack surface,
reproduction primitive, or refutation strategy. The second report explains the
disjointness."

The first cycle was a statement-fidelity review of the same Lean targets against
the same Claim paragraph, commissioned when the claim was recorded as a partial
one. {{FIRST_CYCLE_SUBJECT}} It was not asked whether the targets answer the
Statement's question. This assignment gives you its attacks and none of its
findings or verdicts. Its attacks, identified from its report, were these:

{{FIRST_CYCLE_ATTACKS}}

Your attacks must be structurally different from these: another attack surface
or another refutation strategy, not the same checks made again. The two
questions of this assignment, whether the target is the Statement's property and
whether the targets answer the Statement's question, are surfaces the first
cycle did not attack. You will still need to unfold the definitions to state the
Lean's property; give that in the Restatement, and do not count it as an attack.
In the report, name your attacks and explain, for each, why it is not one of
those above. If you conclude that no structurally different attack is possible
on some part of the claim, say so and say why; the grader rules on it.
