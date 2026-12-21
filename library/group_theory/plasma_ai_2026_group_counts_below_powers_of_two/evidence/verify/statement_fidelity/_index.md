---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity
desc: Independent statement-fidelity review of the 41 Problem 1160 targets, with its grade of record and a second grade.
created: 2026-12-17T09:06:22Z
updated: 2026-12-20T01:13:04Z
---

# group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/_index|..]]

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/grade|grade]]: The grade of record passes the report and accepts refutation-failed for
all 41 Problem 1160 targets, with partial formal coverage. No change to
the reviewed statements is required.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/grade_second|grade_second]]: An independent second grade passes the report and accepts
refutation-failed. It finds partial formal coverage and requires
no change to the reviewed statements.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/review|review]]: The report of 2026-12-17 on the 41 Problem 1160 targets and the separate
four-input implication. Verdict refutation-failed for statement fidelity,
with partial formal coverage.

***

## What the record is

The review of 2026-12-17 asks whether the 41 target statements agree
with the mathematical readings on the four result pages. It also asks
what the additional theorem in `Solution.lean` gives under its four
hypotheses. The verdict is refutation-failed for statement fidelity.
Both the grade of record and the independent second grade pass the
report and accept that verdict. Neither calls for a change to the
reviewed statements.

The formal scope is partial. In particular, a comparison for all orders
from exponent 35740 assumes two facts about nonabelian simple groups.
The four-input implication, outside the 41, does not discharge its
hypotheses. The claim for all orders rests on the written argument.
This record neither accepts that argument nor certifies any proof term.

## Subject custody

The subject was frozen at 2026-12-17T08:52:43Z. Three files under
`evidence/assets/statement_fidelity/` belong to the review.

- `mathematical_subject.md` contains the Statement of the problem,
  the Claim and Covers paragraphs, the four mathematical Statements
  and the description of the four-input implication. The page paths
  head the extracts.
- `Challenge.lean` is the statement file of `plasma-ai/erdos-1160`
  at commit `7d70e8c1820f4476b94b33ae8c1841dbd9a4d4db`.
- `assignment.md` maps each target to its item. It names the external
  files the reviewer could consult and supplies the report contract
  and the audit checklist.

The review used the archive of that commit. The public tree held on
the card differs from it in `README.md`, `formalization.yaml`, the paper
with its TeX source and six Lean files under `Erdos1160/`. The six give
new proofs of five theorems outside the 41 targets and add four
auxiliary theorems. The review read none of the changed files.
`Challenge.lean`, `Solution.lean`, `comparator.json`, the other Lean
files and the build inputs are identical.
Lean and Mathlib are at v4.35.0. The report and the grades give the files
and declarations used in the source reading. Nothing was compiled.

## Independence and exposure

The author of the pages under review, the reviewer and both graders
each worked in a separate GPT-6 context. The reviewer received only
the assignment and operating instructions. Each grader
received a separate task. Both graders accepted the reviewer's
independence. Using the same model leaves open the possibility of a
shared error.

The reviewer reported no excluded exposure. To check the extracts,
both graders saw the standing and assessment on the full pages.
The second grader also saw metadata, read status, other claims and
source notes. Both graders used that material only to check the
extraction.

## Assignment and limits

Neither grade finds an unresolved defect. Both graders checked all
seven extracts at the freeze and the two copies of `Challenge.lean`.
They could not attest to the separate operating instructions from
the dated assignment alone. The instructions are outside this record.
The second grade distinguishes the commission from the evidence.
The frozen mathematical assignment is filed here as prescribed by
`docs/workflow.md` under “Running a graded review”.

The review names `IntervalOrder` and checks its role in the four
hypotheses. It does not enumerate the orders that survive its filters.
Both graders find this sufficient for the description on the page.
The second grade also notes that the general instructions for retaining
code do not affect a source reading. The five bounds from exponent 331
imply the combined bound. The combined bound alone would not suffice
for the five hypotheses.

## Changes the filing made

`scripts/review/file_record.py` added the page metadata and the
separator after the first heading of `review.md` and `grade.md`. The
same header function supplied those additions to `grade_second.md`.
No other change was made to the returned text.

## Changes to the reviewed pages since the freeze

The problem Statement, Claim and Covers, the four mathematical
Statements and the description of the four-input implication are
unchanged. The problem page distinguishes the strict and weak questions
and records the search for earlier claims. The claim page records those
claims, the reading date, the review roles and the written proof's
dependencies. Both the claim and the source card link the subsequent
verification report. These additions fall outside the frozen statements.
The Standing and Read status paragraphs link this record.
