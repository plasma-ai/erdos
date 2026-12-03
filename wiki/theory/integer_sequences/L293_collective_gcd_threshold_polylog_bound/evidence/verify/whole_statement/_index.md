---
name: theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement
title: Whole-claim review and grade of L293
desc: |
  The whole-claim review of 2026-11-25 of L293's statement and proof as they
  stood at 2026-11-25T19:22:28Z, verdict refutation-failed, its distinct
  grade, PASS, which is the claim's tier-1 acceptance, and the reviewer's
  sampled exact check; the paper's theorem is read at proof partially
  verified, and the two Lean theorems' proofs are not assessed.
tags: []
sources: []
created: 2026-11-25T22:08:38Z
updated: 2026-11-26T22:17:38Z
---

# Whole-claim review and grade of L293

[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/_index|..]]

[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/grade|grade]]: PASS. The report meets the whole contract, its reviewer was independent,
and the grader's own reading of the proof, the paper and the Lean and
Mathlib sources finds that the proof establishes the statement exactly as
stated, given the two Lean theorems at their library standing; the grade
accepts the verdict refutation-failed and asks for no correction.

[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/review|review]]: The reviewer's report of 2026-11-25 on L293's statement and proof as they
stood at 2026-11-25T19:22:28Z: verdict refutation-failed, with four minor
findings, none of which affects the statement or the proof, a sampled
exact check kept under util/, and five limitations.

***

This record assesses six pages of the corpus as they stood at
2026-11-25T19:22:28Z, the freeze, each named by its repository-relative path;
the card, the problem page and two of the premise pages also changed later
that day, so the record gives the time. They are the claim card
`wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index.md`
and its proof `_proof.md` in the same folder; the premise pages
`library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1.md`,
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
and
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`;
and the problem page `wiki/problems/integer_sequences/E0770/_index.md`. The
subject is the cut of them that `docs/verification.md` "Independence and the
assignment", item 3, prescribes for a claim card: the card's title,
description, `id`, `statement:` and `depends_on` fields and its Statement
section; the proof page's title, description and whole body; each premise
page's title, description, Source paragraph and Statement section with its
sentences on the discharge of the hypotheses, and its Proof pointer and
Dependencies sections where it has them; the premises' standing, each
premise page's Read status paragraph and the two Lean pages' Standing
sections; and the problem page's Statement, Statement (modified), Notes and
Formulation paragraphs. The card's status, tier, Significance, Proof
outline, How to verify and Current standing, the premise pages' Bears-on
sections and the problem page's front matter, Status, Source, Formalization
and Current assessment were cut. The external versions the review and the
grade rely on are Y. Lamzouri, X. Li and K. Soundararajan, "Conditional
bounds for the least quadratic non-residue and related problems",
arXiv:1309.3595v1 and v3, whose journal version (Math. Comp. 84 (2015)) and
corrigendum (Math. Comp. 86 (2017)) were not read, since the publisher's
pages refused the grader's requests; the Lean development
<https://github.com/leanprover-community/riemann-hypothesis> at the archive
commit `40e56bab026552e089d7afcfeff08d2defb9c005` and the cleanup commit
`fcb6eac7534875d32d68030967e2deae6d686151`; and Mathlib at the revisions
those commits pin, `0df444a360eaa60ab8c11dca51a86af692955474` and
`31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. The grade also reads the two
public verification records that the Lean source card names, on 2026-11-25
at 20:02 UTC and only to check the sentences that characterize their
rulings: the verification page <https://math.mit.edu/~drew/grh/>, called
"Sutherland's page" on the premise pages, and the joint statement of the
Lean FRO and the Mathlib Initiative at
<https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>.

The files filed here:
[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/review|review]],
the reviewer's report, verdict **refutation-failed**: the proof establishes
the statement exactly as stated, with an explicit verdict on each of the 29
checklist rows, three weakest steps rederived (the input from the paper's
Theorem 1.1(2), the discharge of its generalized Riemann hypothesis and
Riemann hypothesis by the two Lean theorems, and the count in which $A>4$
enters), the strongest attack, on the exact calibration of $A>4$ against the
constant $1$ of the paper's bound, pressed at six points, four minor findings
and five limitations;
[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/grade|grade]],
the distinct grade of that report, dated 2026-11-25: PASS, the reviewer's
independence upheld, and the grader's own reading of the proof, the paper and
the Lean and Mathlib sources finding that the proof establishes the statement
exactly as stated, given the two Lean theorems at the standing the library
gives them; and, under `util/`, outside the wiki's pages, the reviewer's
sampled exact check `sampled_checks.py`. The assignment the review answered,
`assignment.md`, and the frozen extraction it read, `extraction/` (the index
`index.txt` and the five files `01_card.txt` to `05_problem.txt`), are
retained under
[`../../assets/whole_statement/`](../../assets/whole_statement/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze, or three pages' text for
`03_premises.txt` and `04_premise_standing.txt`, with every cut marked, and
the grade's comparison of each file with its frozen page found every kept
line the page's text at the freeze, all 39 markers where `index.txt` says and
every range right. At filing, every kept line of the extraction is also the
text of its page as it stands, and the card's `statement:`, `title`, `desc`,
`id` and `depends_on` fields, its Statement section, the proof page, each
premise page's text above its Bears-on section and the problem page's
Statement, Statement (modified), Notes and Formulation paragraphs are as at
the freeze. Within those parts only the `updated:` stamp of the second
premise page differs, which the extraction cuts and which is not a change of
text. The later changes to these pages touch the card's Significance and
Current standing, the problem page's Status, Current assessment and generated
rows, and the premise pages' Bears-on rows, all outside the reviewed text.

The grade's rulings on the report's findings and limits. The four minor
findings are confirmed and need no correction: the title, read as a bound on
$h(n)$ alone, is false, since $h(p-1)=p$ for every prime $p$, but it is a
name, and the description and the statement give the bound exactly; the
description's last clause takes "all large $n$" from the sentence's opening;
conditions (C2) to (C4) of the proof's Section 5 are undefined when $M\le1$,
but such $n$ fail (C1), so the definition of $n_0(A)$ and the proof are
unaffected; and the source remarks of the proof's Section 4 stand: "earlier
version" fairly renders the paper's "previous version of the paper", the
grader checked and found true the sentence that the paper is a refereed
journal article, which the reviewer could not check, and the corrigendum
stays unread by both.
The report's note that the "previous version" is v2 is right and immaterial.
Limitation 1, that the Lean theorems were not built or replayed, is upheld
as the boundary of the named exception. Limitation 2, that the paper's
Lemmas 2.1 to 2.4 were taken as stated, is narrowed: the grader rederived
Lemmas 2.1 and 2.4 by residues under the Riemann hypothesis, and Lemmas 2.2
and 2.3 stay taken as stated, with their structure read. Limitation 3, the
journal version and the corrigendum, is upheld, the grader's requests having
been refused, and the reviewer's assessment of the risk stands: the error the
authors acknowledged is in Lemma 6.1, used only in §6, and Theorem 1.1, the
statements of Lemmas 2.1 to 2.4 and §3 agree in content at v1 and v3.
Limitation 4, that the reviewer did not compare the extraction with the
repository, is closed by the grader's comparison. Limitation 5, that the
sampled computation is information only, is upheld. The report's remark that
`LFunction_eq_zero_re` rests on a narrower public record than
`riemannHypothesis` is ruled not to affect the grade, since the named
exception admits a published verification record stated on the source card,
and the accepted judgment names it. The grade finds no assignment defect
that affects the review; it observes that the last clause of the problem
page's Formulation, kept in the extraction, is standing text, and rules it a
minor over-inclusion, immaterial. It records two disagreements of detail
with the report, neither touching the verdict: versions 1 and 3 of the paper
are not byte-identical in §§1.1, 2 and 3, though Theorem 1.1, the statements
of Lemmas 2.1 to 2.4 and the argument of §3 agree in content; and two
Mathlib line ranges and one account of the differences between the Mathlib
revisions are imprecise. It checks every sentence of the frozen pages that
characterizes a verifier's ruling or a premise's standing and finds each
true, among them the premise pages' Standing sections against the two public
records; it records that the card's "from refereed inputs" in its
Significance is accurate for Theorem 1.1, the one refereed input, while the
Lean theorems are accepted on public verification records, not refereed, and
that the sentences giving L293 tier 0, true at the freeze, are to be
reconciled at filing.

Exposures. The review reports that no message was sent or received about the
subject, that no web search was made, and that nothing about Problem 770,
L293, the bound, the Lean development or any review was read beyond the
allowed material. It discloses two incidental exposures: a listing of the
review folder showed the name of the grading task, which it did not open;
and, while locating the two allowed sections of `docs/anatomy.md`, it saw
that page's front matter, opening paragraphs and headings, part of the
allowed command's output. The grade rules both immaterial by the content
test: nothing in the report could only have come from excluded material, and
neither the direction of the attacks nor the strength of the refutation
charge followed any; the strongest attack, the calibration against Bach's
constants, is drawn from the paper's §1.1, not from the card's cut
Significance. It finds the general working instructions, tool and shell
rules that the reviewer received apart from the assignment, not excluded
material, and upholds the reviewer's independence. The grader's own
exposures are recorded as well: it read the six frozen pages in full with
their cut text, the card's Significance and Current standing included, the
two premise source cards, part of the Lean card's filed statement-fidelity
record, the lines of two Problem 770 claim pages that mention L293 and the
grading task's account of the preparation; its finding is derived from the
proof, the paper and the Lean and Mathlib sources.

Roles. Reviewer: an independent whole-claim reviewer in a fresh context,
given only its assignment, charged to refute, with no part in the claim, its
proof, the premise pages or the problem page (model: Claude Opus 5.5).
Grader: a distinct grader in a fresh context, given only its grading task,
who wrote none of the subject's pages, the assignment, the extraction or the
report and took no part in the review or in the Lean development the proof
cites (model: Claude Opus 5.5). Preparer: a third fresh-context instance of
the same model, distinct from the reviewer and the grader, who built the
assignment, the extraction and the grading task. Author: Plasma AI, as the
card records. Filing: the integrator of this record (model: Claude Opus
5.5), who adds paths, dates and page metadata and asserts nothing of its
own. Author, reviewer and grader are three distinct roles.

## What the grade accepts

The grade is PASS and accepts the verdict **refutation-failed**. It accepts
that, as the pages stood at 2026-11-25T19:22:28Z, the proof establishes the
card's statement exactly as stated, with natural logarithms: $P(n)\le h(n)$
for every integer $n\ge2$; for every real $A>4$ there is $n_0(A)$ with
$h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ for every $n\ge n_0(A)$;
consequently, for every fixed $\epsilon>0$ there is $n_1(\epsilon)$ such that
$P(n)>n^\epsilon$ gives $h(n)=P(n)$ for every $n\ge n_1(\epsilon)$; and this
answers yes to the third question of Problem 770 as the problem page's
Formulation states it. The statement is unconditional. Under
`docs/verification.md` "Independence and the assignment", this PASS grade on
a whole-claim review under a refutation charge, with the verdict
refutation-failed, is itself the acceptance for tier 1: the card records tier
1, cites this record and asserts no tier of its own.

The proof rests on three external premises. The first is Theorem 1.1, part
(2), of Lamzouri, Li and Soundararajan (arXiv:1309.3595v1 and v3, §1.1;
Math. Comp. 84 (2015)), accepted at proof partially verified: its statement
and the convention of §2 were read clause by clause; the deduction of part
(2) in §3.2 from Lemmas 2.1 to 2.4 was verified line by line by the reviewer
and the grader; Lemmas 2.1 and 2.4 were rederived by the grader, and Lemmas
2.2 and 2.3 are taken as stated; the journal version and the corrigendum
were not read. The others are the Lean theorems `LFunction_eq_zero_re` and
`riemannHypothesis`, which discharge the paper's generalized Riemann
hypothesis and Riemann hypothesis, accepted at claims checked: their
statements were read against the Lean and Mathlib sources at both commits and
revisions. They are accepted as the library accepts them, under the named
exception of `docs/anatomy.md` "Tiers": on the public verification records
the Lean card names, with no rebuild or kernel replay in this repository, and
with their statements graded faithful by that card's filed
statement-fidelity record. `riemannHypothesis` rests on the joint statement
of the Lean FRO and the Mathlib Initiative and on the verification page;
`LFunction_eq_zero_re` rests on the verification page alone. The claim is
unconditional exactly as far as the library's acceptance of those two
theorems. The acceptance is read at its filing: if the library withdraws its
acceptance of either Lean theorem, or either is refuted, the card discloses
the premise's live standing and its verification is reassessed under
`docs/verification.md` "Grading and claim standing".

The grade does not cover the proofs of the two Lean theorems, of the Riemann
hypothesis or of the generalized Riemann hypothesis; the proofs of Lemmas 2.2
and 2.3 beyond their structure, the journal version or the corrigendum; the
card's Significance, Proof outline, How to verify and Current standing,
which were outside the reviewed subject; any value of $n_0(A)$ or
$n_1(\epsilon)$ or any sharpness of $A>4$; the first and second questions of
Problem 770, which stays open; or the note results/0770, Korsky's manuscript
and proof-claim post, Zeng's claim or any claim page, and it does not by
itself change any claim page's status or evidence.

The grade asks for no correction and attaches no condition. The current
statement, Statement section and proof are the reviewed text.

## Rerunning the reviewer's program

From this folder, run `python3 -I util/sampled_checks.py 20000`, as the
report gives it, or from the repository root

```sh
python3 -I wiki/theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/verify/whole_statement/util/sampled_checks.py 20000
```

The program uses the standard library only and reads no file. It computes
$h(n)$ and $P(n)$ from their definitions in exact integer arithmetic for every
$2\le n\le20000$. It exits 1 if $P(n)\le h(n)\le n+1$ fails for some such $n$
(check 1) or if the problem page's sample values $h(2)=3$, $h(3)=3$,
$P(3)=2$, $h(86)=5$ and $P(86)=3$ are not reproduced (check 2), and it
reports for information the number of $n$ with
$h(n)>\max\{P(n),\lfloor(4+10^{-6})(\log n)^2\rfloor\}$, raising an error if
such a floor is not certified. The report records both checks passing,
$h(n)=P(n)$ for 9784 of the 19999 values of $n$, the largest $h(n)/(\log n)^2$
over $n\ge3$ with $h(n)>P(n)$ equal to $2.4856$, at $n=3$, and no $n\le20000$
above the stated maximum. The grader's rerun with Python 3.14.7 gave the same
output and exit 0 in 16.6 seconds, and two mutants showed that each
exit-status check fails on a named input: one that computes $h$ under the
pairwise reading fails check 1 at each even $n\le200$ and fails check 2, and
one that expects $h(86)=7$ fails check 2 alone. The integrator reran both
commands above from these filed paths on 2026-11-25 with Python 3.14.7, with
the same output and exit 0, in about 20 and 18 seconds. The program is
information only and bears on nothing asymptotic; the verdict rests on the
mathematical review.

## Filing edits

The records were written in working storage and are filed under these names:
the report as `review.md` and the grade as `grade.md` in this folder, the
reviewer's support folder `review_support/` as `util/`, its program byte for
byte, and the assignment and the extraction under
`../../assets/whole_statement/` as `assignment.md` and `extraction/`, the five
files `01_card.txt` to `05_problem.txt` byte for byte. The grading task, which
the report mentions by its file name, stays in working storage and is not
filed. Each working-storage path in the filed text is replaced by the
repository-relative path of the file or folder as filed here, or, where the
text gives a path within the record's folder, by the path within this folder;
each machine-local path of the corpus checkout is replaced by `.`, the
repository root. The replaced paths name where each file is filed, not where
it was written; the reviewer and the grader wrote nothing in the repository.
The assignment and the extraction index name the corpus commit only by its
UTC committer time, 2026-11-25T19:22:28Z, and the commands of the assignment
and the grade by the placeholder `<the commit of 2026-11-25T19:22:28Z>`, so no
commit id is replaced. The edits, file by file:

- `review.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; in section 1, under
  "Frozen subject", the extraction folder; under "Independent reasoning and
  code", the program's path, its path in the record's folder, which becomes
  `util/sampled_checks.py`, and the rerun command, which becomes
  `python3 -I util/sampled_checks.py 20000`, run from the record's folder as
  the report says.
- `grade.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; under "What was graded",
  the paths of the report, the program, the assignment and the extraction
  folder, and the sentence after them, which called them working-storage
  paths and states instead that they are the filed paths; under "Checks,
  each repeatable", in check 3, the program's path, which the grade wrote as
  the review folder followed by `review_support/sampled_checks.py` and which
  becomes the program's repository path. The filing notes at the end are kept
  as the grader wrote them and describe the records as graded, before filing.
- `assignment.md`: in section 3.1, the extraction folder; in section 3.3,
  item 5, in each of the two commands, the corpus checkout, replaced by `.`;
  in section 5, the report's path and the support folder, `util/` as filed.
  The assignment holds no passage of instructions about tools or shells, so
  none is removed.
- `extraction/index.txt`: the five extraction files' paths.

No other byte, date, path, scope or verdict changed. The record names no
commit, tree or blob id of this repository and no per-file hash; the commits
of the Lean development and the Mathlib revisions are the external versions
the review and the grade rely on.

Edits after filing, file by file:

- `review.md`: in section 6, under "External premise 2", the quotation of the
  definition of `DirichletLZerosOnLine` from `src/Statements.lean` is not
  reproduced; in its place the item gives the definition's header line, states
  it in ordinary mathematics and says that its full text is to be read at the
  source. Under "External premise 2" and "External premise 3", the proof
  terms quoted after the headers of `LFunction_eq_zero_re` and
  `riemannHypothesis` at the archive commit, Lean published without a
  license, are not reproduced; each item keeps the header and says that the
  proof is one term, to be read in full at the source.
- `../../assets/whole_statement/extraction/03_premises.txt`: in the Statement
  section of the second premise page, the quotation of the declaration and the
  definition its type names is not reproduced; after the sentence that
  introduces it stand a block of the declaration's header and the definition's
  header line, and a bracketed line that names the definition with its file
  and the pinned commit, states it in ordinary mathematics and says that its
  full text is to be read at the source.
- `../../assets/whole_statement/extraction/index.txt`: after its sentence
  "Nothing else was added.", one sentence says that a quotation of Lean
  published without a license was replaced in some files by a block of header
  lines and one bracketed line.
- This page: one of its statements above is no longer so. The Statement
  section of the second premise page,
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`,
  quotes only header lines, with the sentence introducing them reworded, so
  that page's text above its Bears-on section differs from the kept text of
  the extraction; the card's standing discloses this, and the grade does not
  cover the changed sentences.

No date, path, scope or verdict changed with these edits.

This is the first review record for the claim; there is no earlier filed
record. It confers no review or grade on the card's Significance, Proof
outline, How to verify or Current standing text, on the premise pages'
Bears-on rows, on the problem page's status and assessment text, on the Lean
theorems' acceptance on the public verification records, or on the premises'
proofs beyond the reading depths stated above.
