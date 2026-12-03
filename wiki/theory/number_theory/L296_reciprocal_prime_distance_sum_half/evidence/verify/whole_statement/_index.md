---
name: theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement
title: Whole-claim review and grade of L296
desc: |
  The whole-claim review of 2026-11-25 of L296's statement and proof as they
  stood at 2026-11-25T13:23:02Z, verdict refutation-failed, and its distinct
  grade, PASS, which is the claim's tier-1 acceptance; the premises' proofs
  are not assessed.
tags: []
sources: []
created: 2026-11-25T14:24:59Z
updated: 2026-11-26T01:18:25Z
---

# Whole-claim review and grade of L296

[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/_index|..]]

[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/grade|grade]]: PASS. The report meets the whole contract, its reviewer was independent,
and the grader's own reading of the proof and of both premises at their
sources finds that the proof establishes the statement exactly as stated;
the grade accepts the verdict refutation-failed and asks for no correction.

[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/review|review]]: The reviewer's report of 2026-11-25 on L296's statement and proof as they
stood at 2026-11-25T13:23:02Z: verdict refutation-failed, with the explicit
form C = 4 and n_0 = ceil(e^20), one wording nit on the count of Problem
950's questions, and six limitations, chiefly on the two external premises.

***

This record assesses five pages of the corpus as they stood at
2026-11-25T13:23:02Z, the freeze, each named by its repository-relative path;
the card also changed later that day, so the record gives the time. They are
the claim card
`wiki/theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index.md`
and its proof `_proof.md` in the same folder; the premise pages
`library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1.md`
and
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`;
and the problem page `wiki/problems/primes/E0950/_index.md`. The subject is the
cut of them that `docs/verification.md` "Independence and the assignment",
item 3, prescribes for a claim card: the card's title, description, `id`,
`statement:` and `depends_on` fields and its Statement section; the proof
page's title, description and whole body; each premise page's title,
description, Source paragraph and Statement section, and its Proof pointer and
Dependencies sections where it has them; the premises' standing, the Schoenfeld
page's Read status paragraph and the Lean page's Standing section; and the
problem page's Statement paragraph. The card's status, tier, Significance,
Proof outline, How to verify and Current standing, the premise pages' Bears-on
sections and the problem page's Status, Source, Formalization and Current
assessment were cut. The external versions the review relies on are Axler,
*New estimates for some functions defined over primes*, Integers 18 (2018),
Paper A52, in the corpus's held transcription; Chahal, Elma, Fellini, Vatwani
and Vo, *On the Second Hardy–Littlewood Conjecture*, arXiv:2503.02766v1, in
a transcription of that version; and Büthe, *Estimating π(x) and related
functions under partial RH assumptions*, arXiv:1410.7015v4. The grade also
reads Axler's journal copy and relies on the Lean development and Mathlib at
the commits and the revision it names.

The files filed here:
[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/review|review]],
the reviewer's report, verdict **refutation-failed**: the proof establishes
the statement exactly as stated, in the explicit form
$f(n)>\frac12-4\log\log n/\log n$ for every integer $n\ge e^{20}$, so that
$C=4$ and $n_0=\lceil e^{20}\rceil$ serve, with an explicit verdict on each of
the 29 checklist rows, three weakest steps rederived, four attacks with the
strongest first, a wording nit on the count of Problem 950's questions, three
assignment defects and six limitations; and
[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/verify/whole_statement/grade|grade]],
the distinct grade of that report, dated 2026-11-25: PASS, the reviewer's
independence upheld, the grader's own reading of the proof and of both
premises at their sources agreeing with the report, the first two assignment
defects confirmed as minor and immaterial and the third confirmed, limitation
1 narrowed, limitations 2, 3 and 4 closed, the wording nit needing no change,
attack 3's crossing point corrected to $\log n\approx26.0935$, a detail that
does not touch the verdict, and no correction asked for. The assignment the
review answered, `assignment.md`, and the frozen extraction it read,
`extraction/` (the index `index.txt` and the five files `01_card.txt` to
`05_problem.txt`), are retained under
[`../../assets/whole_statement/`](../../assets/whole_statement/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze, or two pages' text for
`03_premises.txt` and `04_premise_standing.txt`, with every cut marked, and
the grade's line-by-line comparison with the frozen pages found every kept
line unchanged and every cut what its marker says. The reviewer kept no code.

Exposures. The review reports that no excluded material reached it and
discloses four sightings: one read of the checkout's commit time, to fill the
assignment's read commands, which name the freeze commit only by its time; the
heading lines of `docs/anatomy.md`, to find its two permitted sections; the
titles of Büthe's Sections 2 to 6 in the paper's table of contents; and one
listing of the review folder, which showed the name of the grading task, a
file it did not open. The grade rules all four immaterial by the content test
and upholds the reviewer's independence. On the assignment's construction it
rules three minor and immaterial defects: the Lean premise page's Read status
paragraph was cut from the premises' standing; Büthe's Section 7 was supplied
for a counting convention that it writes through a symbol defined in Section
2, outside the read set; and the read commands name the freeze commit by a
placeholder. It finds the tool instructions' absence from the assignment no
defect. The grader's own exposures are recorded as well: it read the five
frozen pages in full with their standing text, the premise pages' Bears-on
rows, which name L297 and L298 by number and result only, the Lean card's
standing and filed statement-fidelity grade, and the grading task; its finding
uses the standing text only for the disclosure check of the report's
limitation 2 and the check of sentences that characterize a verifier's ruling.

Roles. Reviewer: a reviewer in a fresh context, given only its assignment,
charged to refute, with no part in the claim, its proof, the premise pages or
the problem page (model: Claude Opus 5.5). Grader: a distinct grader in a
fresh context, given only its grading task, who wrote none of the pages, the
extraction, the assignment or the report and took no part in the review
(model: Claude Opus 5.5). Preparer: a third fresh-context instance of the same
model, distinct from the author and the reviewer, who built the assignment and
the extraction and wrote none of the pages. Author: Plasma AI, as the card
records. Filing: the integrator of this record (model: Claude Opus 5.5), who
adds paths, dates and page metadata and asserts nothing of its own. Author,
reviewer and grader are three distinct roles.

## What the grade accepts

The grade is PASS and accepts the verdict **refutation-failed**. It accepts
that, with $f(n)$ the sum of $1/(n-p)$ over the primes $p<n$ and natural
logarithms, every integer $n\ge e^{20}$ has
$f(n)>\frac12-4\log\log n/\log n$, so that the card's statement holds with
$C=4$ and $n_0=\lceil e^{20}\rceil$ and $\liminf f(n)\ge\frac12$, and that the
card's sentence that the claim decides neither the question whether
$\liminf f(n)=1$, nor the question on $\limsup f(n)$, nor whether
$f(n)=o(\log\log n)$ is true. This is the card's statement and Statement
section, with the proof, as they stood at 2026-11-25T13:23:02Z. Under
`docs/verification.md` "Independence and the assignment", this PASS grade on a
whole-claim review under a refutation charge, with the verdict
refutation-failed, is the acceptance for tier 1: the card records tier 1,
cites this record and asserts no tier of its own.

The acceptance rests on two external premises at their recorded standing:
Schoenfeld's Corollary 1, under the Riemann hypothesis
$|\pi(x)-\operatorname{li}(x)|<\sqrt x\log x/(8\pi)$ for $x\ge2657$, as Axler
and Chahal et al. restate it, whose paper the review and the grade did not
read and whose consumed inequality is also stated, with $\le$ for $x>2657$,
as Büthe's Theorem 2, read at the statement; and the Lean theorem
`riemannHypothesis`, accepted under the named exception of `docs/anatomy.md`
"Tiers", whose statement implies the classical Riemann hypothesis. The grade
does not cover the proofs of the external premises: Schoenfeld's paper and
corrigendum, Büthe's proof of Theorem 2, and the Lean development's proof,
build, kernel checks and axioms and the public verification records on which
the library accepts it. It gives no answer to Problem 950's questions, none of
which the claim decides, and it does not cover the card's Significance, Proof
outline, How to verify and Current standing text, the premise pages' Bears-on
rows or the problem page's Current assessment, apart from the disclosure check
of the report's limitation 2.

The grade asks for no correction and attaches no condition. The current
statement, Statement section and proof are the reviewed text. At filing, as
the grade's filing notes ask, the card's `depends_on` is `[]`, the Schoenfeld
page's Read status and the Lean page's Standing are the text of the freeze,
and the Lean card accepts `riemannHypothesis` under the named exception.

## Filing edits

The records were written in working storage and are filed under these names:
the report as `review.md` and the grade as `grade.md` in this folder, and the
assignment and the extraction under `../../assets/whole_statement/` as
`assignment.md` and `extraction/`, the five files `01_card.txt` to
`05_problem.txt` byte for byte. The grading task stays in working storage and
is not filed. Each working-storage path in the filed text is replaced by the
repository-relative path of the file or folder as filed here, apart from the
support folder that the assignment names, which was never created, has no
counterpart here and is replaced by words. The replaced paths name where each
file is filed, not where it was written; the reviewer and the grader wrote
nothing in the repository. The assignment and the extraction index name the
corpus commit only by its UTC committer time, 2026-11-25T13:23:02Z. The
edits, file by file:

- `review.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; in section 1, under
  "Frozen subject", the extraction folder.
- `grade.md`: page metadata added at its top and the wiki separator `***`
  after it; under "What was graded", the paths of the report, the assignment
  and the extraction folder, the support folder, replaced by the words "the
  folder `review_support/` beside the report in working storage", and the
  sentence after them, which called them working-storage paths and states
  instead that they are the filed paths. The filing notes at the end are kept
  as the grader wrote them and describe the records as graded, before filing.
- `assignment.md`: in section 3.1, the six extraction files; in section 5,
  the report's path, and the support folder, replaced by the words "the folder
  `review_support/` beside the report in working storage". The assignment
  holds no passage of instructions about tools, so none is removed.
- `extraction/index.txt`: the five extraction files' paths.

No other byte, date, path, scope or verdict changed. The record names no
commit, tree or blob id of this repository and no per-file hash; the commits
of the Lean development and the Mathlib revision that the grade names are the
external versions it relies on.

Edits after filing, file by file:

- `review.md`: in section 1, under "External versions read", the item for
  Chahal et al.'s preprint, which names it as read in a transcription of its
  version arXiv:2503.02766v1; under "Material allowed", the words "the two
  transcriptions"; and under "Material actually read", item 6, which gives
  the preprint's title, sections and reference beside the transcription's
  line numbers. Each is rewrapped.
- `grade.md`: under "External versions relied on", the item for the
  preprint, which names a transcription of its version and an arXiv record
  of it; under "The grader's read set", the item "At the freeze", which keeps
  Axler's held transcription at its lines, and after it a new item for the
  preprint, which names an arXiv record of its version and a transcription of
  it at the assignment's lines, with the preprint's title, sections and
  reference beside the line numbers; and under "The grader's checks", in
  check 4, which gives the same beside the transcription's line numbers. Each
  is rewrapped.
- `../../assets/whole_statement/assignment.md`: in section 3.2, the paragraph
  on Chahal et al.'s preprint, which names a transcription of its version,
  and its list of lines, which places the definition of
  $\operatorname{li}(x)$ in §1; in section 3.3, item 3, which gives the
  command for Axler's held transcription and names the transcription of the
  preprint at the lines of section 3.2, with no command; and in section 3.4,
  the first item, which bars the files of the library cards beyond what
  section 3.3 allows. The paragraph of section 3.2 and the two items are
  rewrapped.
- this page: in the paragraph that names the subject, the external version
  of the preprint, named as read in a transcription of that version; in the
  paragraph on the premises under "What the grade accepts", the words "whose
  paper the review and the grade did not read"; and this list. The paragraph
  on the premises is rewrapped.
- `review.md`, `grade.md` and this page: the `updated:` line of the page
  metadata.

No statement, check, scope, date or verdict changed.

This is the first review record for the claim; there is no earlier filed
record. It confers no review or grade on the card's Significance, Proof
outline, How to verify or Current standing text, on the premise pages'
Bears-on rows or on the premises' proofs.
