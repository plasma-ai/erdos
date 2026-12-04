---
name: theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement
title: Whole-claim review and grade of L298
desc: |
  The whole-claim review of 2026-11-25 of L298's statement and proof as they
  stood at 2026-11-25T13:23:02Z, verdict refutation-failed, its distinct
  grade, PASS, which is the claim's tier-1 acceptance, with one optional
  correction to the proof's description, and the reviewer's sanity script.
tags: []
sources: []
created: 2026-11-25T14:24:59Z
updated: 2026-12-04T04:48:48Z
---

# Whole-claim review and grade of L298

[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/_index|..]]

[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/grade|grade]]: PASS. The report meets the whole contract, its reviewer was independent,
and the grader's own reading finds that the proof establishes the
statement; the grade accepts the verdict refutation-failed, rules on
findings F1 to F5, and gives one optional correction to the proof's
description.

[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/review|review]]: The reviewer's report of 2026-11-25 on L298's statement and proof as they
stood at 2026-11-25T13:23:02Z: verdict refutation-failed, with findings F1
to F5, none of which changes the verdict, a sanity script kept under util/,
and its limitations on the two external premises.

***

This record assesses six pages of the corpus as they stood at
2026-11-25T13:23:02Z, the freeze, each named by its repository-relative path;
the card and the proof page also changed later that day, so the record gives
the time. They are the claim card
`wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index.md`
and its proof `_proof.md` in the same folder; the premise pages
`library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md`
and
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`;
and the problem pages `wiki/problems/primes/E1184/_index.md` and
`wiki/problems/factorials_binomials/E0685/_index.md`. The subject is the cut
of them that `docs/verification.md` "Independence and the assignment", item 3,
prescribes for a claim card: the card's title, description, `id`,
`statement:` and `depends_on` fields and its Statement section; the proof
page's title, description and whole body; each premise page's title,
description, Source paragraph and Statement section with its discharge
sentences, and its Proof pointer and Dependencies sections where it has them;
the premises' standing, the Schoenfeld page's Read status paragraph and the
Lean page's Standing section; and each problem page's Statement paragraph.
The card's status, tier, Significance, Proof outline, How to verify and
Current standing, the premise pages' Bears-on sections, and the problem pages'
front matter, Status, Source, References, Formalization and Current assessment
were cut. The external versions the review relies on are C. Axler, *New
estimates for some functions defined over primes*, Integers 18 (2018), Paper
A52, in the corpus's held transcription; B. Chahal, E. Elma, N. Fellini, A.
Vatwani and D. N. T. Vo, *On the second Hardy–Littlewood conjecture*,
arXiv:2503.02766v1, at its §1, display (1.8), with the definition of
$\operatorname{li}$ there and its reference [19]; and J. Büthe, *Estimating
π(x) and related functions under partial RH assumptions*, arXiv:1410.7015v4,
at its Sections 1 and 7. The grade also reads Axler's held PDF, Chahal et al.'s
preprint in the PDF of arXiv:2503.02766v1, Büthe's Section 2, and the Lean
card's filed statement-fidelity record.

The files filed here:
[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/review|review]],
the reviewer's report, verdict **refutation-failed**: the proof establishes
the statement exactly as stated, the displayed estimate with $C(\delta)=2$
and $x_0(\delta)=(8/\delta)^{8/\delta}$, or $C(\delta)=\frac94$ under Büthe's
reading of Schoenfeld's bound, part (a) and part (b), with an explicit verdict
on each of the 29 checklist rows, three weakest steps rederived, the strongest
attack on the external interface pressed on five points, seven further
attacks, the findings F1 to F5, none of which changes the verdict, and its
limitations;
[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/grade|grade]],
the distinct grade of that report, dated 2026-11-25: PASS, the reviewer's
independence upheld, and the grader's own reading finding that the proof
establishes the statement exactly as frozen from its two external premises at
their recorded standing; and, under `util/`, outside the wiki's pages, the
reviewer's sanity script `l298_sanity.py`. The assignment the review
answered, `assignment.md`, and the frozen extraction it read, `extraction/`
(the index `index.txt` and the six files `01_card.txt` to `06_problem.txt`),
are retained under
[`../../assets/whole_statement/`](../../assets/whole_statement/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze, or two pages' text for
`03_premises.txt` and `04_premise_standing.txt`, with every cut marked, and
the grade's comparison with the frozen pages found every kept block verbatim
and in order and every cut the text its marker names. Within the kept text,
the current card, proof, Lean page and problem pages differ from it only in
the proof's description, which takes the grade's optional correction (see
below). The Schoenfeld premise page differs from it in its description,
Statement, Source, Read status, Proof pointer and Dependencies, which record
a reading of the print (p. 339) where the kept text took the corollary from
Axler's and Chahal et al.'s restatements; it states the same inequality, as
display (6.18), with the same hypothesis and range, and adds (6.19), which
the proof does not use.

The grade's rulings on the report's findings and limits. F1, that the proof's
description says the sum over the cofactors gives $k\log(\log x/\log k)$
while it does so only up to $O(k/\log x)$, is confirmed as a wording nit that
is loose, not false; the grade requires no correction and gives an optional
one. F2, that the proof's constant $C(\delta)=2$ holds under the restatements'
reading of Schoenfeld's bound and $\frac94$ under Büthe's, is confirmed with
no effect, since the statement leaves $C(\delta)$ free. F3, that part (b)
survives Büthe's reading with the margin exactly 3 and the inequality strict,
is confirmed. F4, that in (b) the range of $\epsilon$ above $\frac16$ is
vacuous, is confirmed as vacuous, not false; narrowing it would change the
`statement:` field and make a new frozen subject, so no change is asked for.
F5, that the report could not confirm the proof's sentence giving a prime at
$x$ the weight $\frac12$ in Büthe's count, is resolved: Büthe's Section 2
defines the count so, and the sentence is true. The report's finding of no
material assignment defect is upheld. Its limits are upheld: the claim is
unconditional only through `riemannHypothesis`, whose proof the library
accepts on the public verification records under the named exception and
which neither the review nor the grade checks; Schoenfeld's paper is unread,
with the consumed clause checked at two restatements, Axler's against the
held PDF, and as a theorem of Büthe's refereed paper in a form the proof also
handles; and the reviewer's numerical runs lie far below $x_0(\delta)$.
The report's explicit assumption that Mathlib's `riemannZeta` is the
classical $\zeta$ off $1$ is closed by the Lean card's filed record. The grade
finds no disagreement with the report on the verdict, the restatement, any
checklist row, weakest step, attack or finding. At the freeze no sentence of
the card, the proof or the premise pages characterizes a verifier's ruling on
L298. Outside the grade, it flags that the card has no Roadmap section, which
`docs/anatomy.md` "Claims" requires, and that the Axler source card's
consumed-statement list and read status do not record display (3.4) on
printed page 8, on which the Schoenfeld result page relies.

Exposures. The review reports that no excluded material reached it and
discloses the allowed sentence of `docs/anatomy.md` "Tiers" on the Lean proof
of the Riemann hypothesis, the heading list and an automatic preview of the
first 2 KB of that page, the saving of the two whole transcriptions to its
scratch storage while opening only the listed ranges (the library does not hold
the transcription of Chahal et al.'s preprint), and background knowledge
of Schoenfeld's Corollary 1 and of Mathlib's definitions. The grade rules each
immaterial by the content test and upholds the reviewer's independence. It
records that the Lean source card's cut Authorship paragraph quotes the
development's author as having found the proof "working with Claude", which
the reviewer did not see, and rules it immaterial, since the Lean development
is an external premise accepted on public records and not part of what this
review assessed. The grader's own disclosures are recorded as well: it read
the full frozen pages with their cut text, the two problems' claim pages, the
source cards of Schoenfeld's paper and of the Lean development and the Lean
card's evidence records; one command on the corpus named no path and printed
only the freeze commit's id and time, which the grading task already gave;
it read Axler's held PDF from the local store without a download, and Chahal et
al.'s preprint in the PDF of arXiv:2503.02766v1; and its context held background
knowledge of the same kind as the reviewer's and general working instructions
that carry nothing about the subject.

Roles. Reviewer: a reviewer in a fresh context, given only its assignment,
charged to refute, with no part in the claim, its proof, the premise pages or
the problem pages (model: Claude Opus 5.5). Grader: a distinct grader in a
fresh context, given only its grading task, who wrote none of the claim's
pages, the assignment, the extraction or the report and took no part in the
review (model: Claude Opus 5.5). Preparer: a preparer distinct from the
reviewer, who built the extraction and the assignment. Author: Plasma AI, as
the card records. Filing: the integrator of this record (model: Claude Opus
5.5), who adds paths, dates and page metadata, applies the grade's optional
correction to the proof's description and asserts nothing of its own.
Author, reviewer and grader are three distinct roles.

## What the grade accepts

The grade is PASS and accepts the verdict **refutation-failed**. Under
`docs/verification.md`, this PASS on a whole-claim review under a refutation
charge, with the verdict refutation-failed, is the tier-1 acceptance of L298:
the card records tier 1, cites this record and asserts no tier of its own. It
accepts that the proof, as it stood at 2026-11-25T13:23:02Z, establishes the
statement of the card's `statement:` field and Statement section at that time,
exactly as stated: the displayed estimate, for every $\delta\in(0,\frac16)$,
every real $x\ge x_0(\delta)$ and every integer $k$ with
$x^{2/3+\delta}\le k\le x^{1-\delta}$, with $x_0(\delta)=(8/\delta)^{8/\delta}$
and $C(\delta)=2$, or $\frac94$ if Schoenfeld's bound is read in Büthe's form;
part (a), for every fixed $\alpha\in(1,\frac32)$, and that it is the assertion
of Problem 1184 for these $\alpha$; and part (b), for every fixed
$\epsilon\in(0,\frac13)$, uniformly in $k$, and that it is the asymptotic of
Problem 685 for $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$; together with the
card's and the proof's titles and descriptions, subject to F1.

The acceptance rests on two external premises at their recorded standing:
Schoenfeld's Corollary 1 (Math. Comp. 30 (1976), 337–360), unread at the
source and checked at Axler's display (3.4), Chahal et al.'s display (1.8) and
Büthe's Theorem 2; and the Lean theorem `riemannHypothesis`, accepted by the
library under the named exception of `docs/anatomy.md` "Tiers", whose
statement has a graded fidelity review. If the library withdrew its acceptance
of `riemannHypothesis`, the record would not warrant the unconditional
statement; the reviewed argument would then show it only under the Riemann
hypothesis, which is a different statement. The grade does not cover the
proofs of either premise; the card's Significance, Proof outline, How to
verify and Current standing text; the premise pages' Bears-on rows; the
problem pages' status and assessment text and the two claim pages; Problem
1184 for $\alpha\ge\frac32$; or Problem 685 for $n^\epsilon<k<n^{2/3+\epsilon}$
or its second question. The numerical runs are not part of the warrant.

The grade requires no correction and gives one optional correction outside
the `statement:` field: in the proof's `desc`, the line
`  cofactors gives k log(log x / log k).` becomes
`  cofactors gives k log(log x / log k) + O(k / log x).`. Made exactly so and
disclosed on the card as the place where the current text differs from the
reviewed text, the grade says, it leaves the grade and the acceptance in
force. The integrator made it exactly so, and the card's standing discloses
it. Apart from that line, the current statement, Statement section and proof
are the reviewed text. Any change to the `statement:` field, including the
narrowing of F4, would make a new frozen subject for which this record
warrants no tier.

## Rerunning the reviewer's script

From this folder, run `python3 -I util/l298_sanity.py`, or from the
repository root

```sh
python3 -I wiki/theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/evidence/verify/whole_statement/util/l298_sanity.py
```

The script uses the standard library only and reads no file. Part 1 checks,
in exact rational arithmetic, the numerical inequalities on which the proof's
constants rest; Part 2 counts the integers in $(x,x+k]$ with a prime factor
above $k$ by sieving, a route that does not use the proof's cofactor
representation, and prints the normalized error at seven points with
$10^6\le x\le3\cdot10^9$; and Part 3 checks the counting step of part (b) at
$n=10^7$ by Legendre's formula. It exits nonzero if a Part 1 inequality fails,
a Part 2 normalized error reaches 2 in absolute value, or a Part 3 count
differs. The report records every check passing, normalized errors from 0.57
to 0.79 and equal Part 3 counts; the grader's rerun gave the same output, with
all 23 Part 1 checks passing and normalized errors from 0.5716 to 0.7906; and
the integrator reran the command above from this filed path on 2026-11-25
with Python 3.14.7, with the same output and exit 0, in about four seconds.
Parts 2 and 3 run far below $x_0(\delta)$, so they are sanity checks, not part
of the warrant.

## Filing edits

The records were written in working storage and are filed under these names:
the report as `review.md` and the grade as `grade.md` in this folder, the
reviewer's support folder `review_support/` as `util/`, its script byte for
byte, and the assignment and the extraction under
`../../assets/whole_statement/` as `assignment.md` and `extraction/`, the six
files `01_card.txt` to `06_problem.txt` byte for byte. The grading task stays
in working storage and is not filed. Each working-storage path in the filed
text is replaced by the repository-relative path of the file or folder as
filed here, apart from the batch's working-storage folder that the assignment
names, which has no counterpart here and is replaced by words; the
machine-local path of the corpus checkout is replaced by `.`, the repository
root. The replaced paths name where each file is filed, not where it was
written; the reviewer and the grader wrote nothing in the repository. The
commit of this repository that the assignment named is replaced by
"the commit of 2026-11-25T13:23:02Z", its UTC date and time. The edits, file
by file:

- `review.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; in section 1, under
  "Frozen subject", the extraction folder; under "Code kept", the script's
  path and both rerun commands: the one run from the report's folder becomes
  `python3 -I util/l298_sanity.py`, and the other takes the script's
  repository path, with the words "or with the absolute path" that introduced
  it replaced by "or from the repository root with its repository path". In
  section 4, under W3, a blank line is added before the items "From
  $\log x$ to $\log n$" and "Small primes", which follow an indented
  paragraph, so that the wiki tool reads each as a new item of its list.
- `grade.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; under "What was graded",
  the paths of the report, the script, the assignment and the extraction
  folder; under "Checks run", in the rerun command of check 5, the script's
  path, which the grade wrote as the report's folder followed by
  `review_support/l298_sanity.py`. The filing notes at the end are kept as the
  grader wrote them and describe the records as graded, before filing.
- `assignment.md`: in section 3.1, the corpus commit, replaced by "the commit
  of 2026-11-25T13:23:02Z", and the corpus checkout, replaced by `.`, the
  repository root, with the sentence rewrapped, and the seven extraction
  files; in section 3.3, in each of its four commands, the corpus checkout,
  replaced by `.`, and the corpus commit, replaced by
  `<the commit of 2026-11-25T13:23:02Z>`; in section 3.4, the batch's
  working-storage folder, replaced by the words "the batch's folder there";
  in section 5, the report's path and the support folder, `util/` as filed.
  The assignment holds no passage of instructions about tools, so none is
  removed.
- `extraction/index.txt`: the six extraction files' paths.

No other byte, date, path, scope or verdict changed. The record names no
commit, tree or blob id of this repository and no per-file hash.

Edits after filing, file by file:

- `review.md`: in section 1, under "External versions read", item 2, which
  names Chahal et al.'s preprint as read in a transcription and gives the
  preprint's sections beside the transcription's line numbers; and under
  "Allowed material", the commands by which the two transcriptions were read,
  which are "the commands the assignment gives". Both are rewrapped.
- `grade.md`: in section 1, under "External versions relied on", the item for
  the preprint, which gives its §1, display (1.8) and the definition of
  $\operatorname{li}$ there; under "Read set", the preprint's entry, which
  becomes a sentence of its own after the list and names its PDF and a
  transcription of it at the passages of check 6; under "Grader's disclosures",
  the item on Git LFS, which names Axler's held PDF and gives the preprint's PDF
  by its arXiv version; under "Checks run", in check 6, which gives the
  preprint's section, display and reference beside the transcription's line
  numbers and names the passages read in the preprint's PDF; and in section 4,
  under "Exposures, ruled immaterial by the content test", the item on saving
  the transcriptions, where the preprint's passages, named by section and
  display, are put beside its line ranges. Each is rewrapped.
- `../../assets/whole_statement/assignment.md`: in section 3.2, item 2, which
  names the preprint as read in a transcription and gives the preprint's
  sections beside the line numbers, with its opening and its line on display
  (1.8) rewrapped; and in section 3.3, item 3, which keeps the command for
  Axler's transcription and names the preprint by its arXiv version and the
  passages of section 3.2, so that section 3.3 lists three commands. The
  sentence of section 3.4 on the commands the reviewer may run, which names
  four, is kept as filed.
- this page: in the paragraph that names the subject, the external version of
  the preprint, named by its section, display and reference, and the sentence on
  what the grade also reads, which names Axler's held PDF and gives the
  preprint's PDF by its arXiv version; in the paragraph on the extraction, the
  sentence on how the current pages differ from the kept text, which names the
  card, the proof, the Lean page and the problem pages and adds the differences
  of the Schoenfeld premise page; in the paragraph on exposures, the grader's
  reading, which names Axler's held PDF, read from the local store, and gives
  the preprint's PDF by its arXiv version; and this list. The three paragraphs
  are rewrapped.
- `review.md`, `grade.md` and this page: the `updated:` line of the page
  metadata.

In `review.md`, item 2 under "External versions read", and in `grade.md`, the
sentence on the preprint under "Read set" and check 6 under "Checks run" say
that the library does not hold the transcription of Chahal et al.'s preprint;
item 2 and check 6 name the passages read in it by section, display and
reference. Each is rewrapped.

In `review.md`, the paragraph "Allowed material" and the item on the two
transcriptions under "Material actually read", and in `grade.md`, the item on
saving the transcriptions under "Exposures, ruled immaterial by the content
test", also say that the library does not hold the transcription of Chahal et
al.'s preprint; the grade's item names the passages read in it by section and
display.

No statement, check, scope, date or verdict changed.

This is the first review record for the claim; there is no earlier filed
record. It confers no review or grade on the card's Significance, Proof
outline, How to verify or Current standing text, on the premise pages'
Bears-on rows, on the problem pages' status and assessment text or on the
premises' proofs.

The two problems' claim pages that the grade reads,
`wiki/problems/primes/E1184/claims/2026_11_25_plasma_ai.md` and
`wiki/problems/factorials_binomials/E0685/claims/2026_11_25_plasma_ai.md`, are
not held.
