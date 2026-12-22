---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity
desc: |
  Independent statement-fidelity review of the 14 Problem 361 targets,
  with the grade of record and an independent second grade.
created: 2026-12-17T10:32:55Z
updated: 2026-12-21T21:30:23Z
---

# integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/_index|..]]

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/grade|grade]]: The grade of record passes the report and accepts refutation-failed.
The 14 statements cover both questions on the stated reading. No
change to the reviewed pages is required.

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/grade_second|grade_second]]: The independent second grade passes the report and accepts
refutation-failed for all 14 targets. On the stated reading of
irregularity the targets address both questions. No change is required.

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/review|review]]: The statement review of 2026-12-17 on the 14 Problem 361 targets.
Its verdict is refutation-failed for statement fidelity.

***

## What the record is

The independent review of 2026-12-17 compared the 14 statements with
the mathematical readings on the four result pages, the claim and the
two questions of Problem 361. The verdict is refutation-failed for
statement fidelity. The grade of record and the independent second
grade both pass the report and accept that verdict. They find full
coverage for fixed real $c>0$ under the problem page's reading of
irregularity as failure of the normalized maximum to converge.
Neither calls for a change to the reviewed pages. The coverage
determination is the graders' own. The second grade does not decide
whether the table formula without an explicit threshold counts as an
answer. The problem page counts it as one. Neither grade assessed
that decision.

The report makes no finding on the truth of the statements or the
proofs of the formulas inside the tables. Neither grade accepts the
written proof or supplies the separate proof replay receipt.

## The floor in the maximum

The grade of record says that `Nat.floor` gives zero only at nonpositive
arguments. It also gives zero for $0<x<1$, just as the ordinary floor
does. For example, at $c=1/2$ and $n=1$ the upper endpoint is zero and
the interval is empty. Since $cn\ge0$, the two floors agree throughout
the stated domain. This leaves the grade's conclusion unchanged.

## Subject custody

The mathematical subject was frozen at 2026-12-17T09:47:27Z. The three
files under `evidence/assets/statement_fidelity/` are the record of the
commission.

- `mathematical_subject.md` gives the problem's Statement and Formulation,
  the Claim and Covers of Plasma AI's page and the Statements of the four
  result pages. Each extract carries its path.
- `Challenge.lean` is the statement file of `plasma-ai/erdos-361`
  at commit `8b694c97b1548c8f855ced9965060e7a826b15f6`.
- `assignment.md` gives the mapping from the 14 targets to the four
  pages, the allowed sources, the checklist and the report contract.

The extraction used the source archive at that commit. Lean and Mathlib
are at v4.36.0. The source card holds the publication tree at commit
`6c786da6184443faad2d179ae1f33ed7e349e631`. Its `Challenge.lean` is
byte for byte the reviewed file. The two changes in Lean files were
to comments in `Erdos361/Reciprocal/Statement.lean` and
`scripts/StatementCheck.lean`. The other changes were to the README,
metadata, paper, proof guides and `scripts/verify-comparator.sh`. The
reviewer did not read the proof files or certify the paper.

## Independence

An initial reader received publication context before the assignment
and declined without assessing the subject. That reader contributed
nothing to the report or either grade. The reviewer and the two graders
worked in separate fresh contexts of Claude Opus 5.5. The reviewer
received the assignment and operating instructions. Each grader received
a separate commission to assess the same report. The independence
recorded here concerns the contexts. The source credits Claude Opus
5.5 and Claude Fable 5.2 with checking the Challenge statements against
the problem and writing documentation. It also credits Claude Opus 5.5
with planning the formalization, contributing Lean proofs and reviewing
the manuscript. Neither grade assesses this overlap in model use.

## Exposures and rulings

The reviewer saw general rule text outside the requested sections,
folder listings and the documentation of the challenge module. Both
graders found these exposures immaterial. The documentation gave no
independent argument for the result. The reviewer used no outside
commentary. Neither grade found any material exposure or missing
premise.

Both graders saw the full pages, including standing and assessment,
when checking the six extracts against the freeze. They also saw
general rules outside the assigned sections and the package symlink.
The second grader records reading Mathlib's toolchain line and the
module documentation. Neither grader based a finding on excluded
material. The records identify the Lean and Mathlib definitions read.
All three readers report that they could not write scratch files.
Their findings rely on source reading and mathematical arguments.

## Assignment and limits

The charge includes a comparison with `Solution.lean` that the read set
excludes. Both grades leave that comparison to mechanical verification.
The read set did not establish the Mathlib revision independently. The
graders found this immaterial for the statements. Both also addressed
the scope question that the assignment did not explicitly ask. Their
findings of full coverage concern the reading given in the Formulation.

Both graders corrected the strict inequality $c<1/k$ in the first
weakest step of the report. The needed inequality is $c\le1/k$.
The conclusion still follows from $1/k\le2/(k+1)$ for $k\ge1$.
The second grade notes that the list of operations omits `Nat.Prime`,
`Odd` and finite-set constructors. They are arithmetic tests and finite
constructions. Neither observation changes a finding on a target.

## Changes the filing made

The readers returned the three texts between Markdown fences. The
records were filed without those fences or the covering replies.
`scripts/review/file_record.py` added the page metadata and separator
to the report and the grade of record. Its header function supplied
the same additions to the second grade. A later edit clarified the
second grade's metadata description. Its body is unchanged.

## Changes to the reviewed pages since the freeze

The problem Statement and Formulation and the Claim are unchanged.
Covers makes explicit that the lack of a numerical threshold concerns
$0<c<1$. For $c\ge1$ the Claim already gives the count from $n=1$.
The exact counts page distinguishes the reflected upper endpoint
from the complementary parameter. It notes that a reflected row may
use either one or neither. It renames a bound variable in the recurrence.
Item 5 on the table page gives the length $Q+1$, as in Lean.
Covers also names Erdős and Graham (1980, p. 59) in place of “the book”.
Both grades apply to the extracts as frozen. They did not assess the
subsequent wording or the additional explanation of the table rules.
