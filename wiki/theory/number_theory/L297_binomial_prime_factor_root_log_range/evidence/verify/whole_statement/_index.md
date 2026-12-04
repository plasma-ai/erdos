---
name: theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement
title: Whole-claim review and grade of L297
desc: |
  The whole-claim review of 2026-11-25 of L297's statement and proof as they
  stood at 2026-11-25T13:23:02Z, verdict refutation-failed, its distinct
  grade, PASS, which is the claim's tier-1 acceptance, and the reviewer's two
  cross-check programs; Theorem 5's proof is partly verified, the computation
  behind its range below 4*10^18 is not, and the Lean theorem's proof is not
  assessed.
tags: []
sources: []
created: 2026-11-25T14:24:59Z
updated: 2026-12-04T01:47:33Z
---

# Whole-claim review and grade of L297

[[theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/_index|..]]

[[theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/grade|grade]]: PASS. The report meets the whole contract, its reviewer was independent,
and the grader's own reading of the proof, the paper and the Lean and
Mathlib sources finds that the proof establishes the statement exactly as
stated; the grade accepts the verdict refutation-failed and asks for no
correction.

[[theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/review|review]]: The reviewer's report of 2026-11-25 on L297's statement and proof as they
stood at 2026-11-25T13:23:02Z: verdict refutation-failed, with two notes
on source fidelity, two limits of the read set, two finite cross-checks
kept under util/, and five limitations.

***

This record assesses five pages of the corpus as they stood at
2026-11-25T13:23:02Z, the freeze, each named by its repository-relative path;
the card also changed later that day, so the record gives the time. They are
the claim card
`wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/_index.md`
and its proof `_proof.md` in the same folder; the premise pages
`library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5.md`
and
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`;
and the problem page `wiki/problems/factorials_binomials/E0683/_index.md`. The
subject is the cut of them that `docs/verification.md` "Independence and the
assignment", item 3, prescribes for a claim card: the card's title,
description, `id`, `statement:` and `depends_on` fields and its Statement
section; the proof page's title, description and whole body; each premise
page's title, description, Source paragraph and Statement section, and its
Proof pointer and Dependencies sections where it has them; the premises'
standing, each premise page's Read status paragraph and the Lean page's
Standing section; and the problem page's Statement and Formulation
paragraphs. The card's status, tier, Significance, Proof outline, How to
verify and Current standing, the premise pages' Bears-on sections and the
problem page's front matter, Status, Source, References, Formalization and
Current assessment were cut. The external versions the review and the grade
rely on are E. Carneiro, M. B. Milinovich and K. Soundararajan, "Fourier
optimization and prime gaps", arXiv:1708.04122v2; the Lean development
<https://github.com/leanprover-community/riemann-hypothesis> at the archive
commit `40e56bab026552e089d7afcfeff08d2defb9c005` and the cleanup commit
`fcb6eac7534875d32d68030967e2deae6d686151`; and Mathlib at the revisions
those commits pin, `0df444a360eaa60ab8c11dca51a86af692955474` and
`31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. The grade also reads the joint
statement of the Lean FRO and the Mathlib Initiative, "Lean verification of
the Riemann Hypothesis", at
<https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>,
retrieved 2026-11-25T14:09:13Z, only to check a sentence of the Lean premise
page that characterizes its ruling.

The files filed here:
[[theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/review|review]],
the reviewer's report, verdict **refutation-failed**: the proof establishes
the frozen statement exactly as stated, with an explicit verdict on each of the
29 checklist rows, three weakest steps rederived, the strongest attack on the
Riemann-hypothesis interface made five ways, further attacks on the range,
the Problem 683 sentence and the proof's Section 6, two notes on source
fidelity, two assignment defects and five limitations;
[[theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/grade|grade]],
the distinct grade of that report, dated 2026-11-25: PASS, the reviewer's
independence upheld, and the grader's own reading of the proof, the paper and
the Lean and Mathlib sources finding that the proof establishes the statement
exactly as stated, with both premises supplied at the strength the proof
consumes; and, under `util/`, outside the wiki's pages, the reviewer's two
cross-check programs `l297_arithmetic.py` and `l297_range_check.py`. The
assignment the review answered, `assignment.md`, and the frozen extraction it
read, `extraction/` (the index `index.txt` and the five files `01_card.txt` to
`05_problem.txt`), are retained under
[`../../assets/whole_statement/`](../../assets/whole_statement/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze, or two pages' text for
`03_premises.txt` and `04_premise_standing.txt`, with every cut marked, and the
grade's alignment of each file with its frozen page found every kept line
unchanged and every cut what its marker says, apart from one immaterial
omission: the first marker of each page in `04_premise_standing.txt` does not
name the page's `***` rule, which it also removes.

The grade's rulings on the report's findings and limits. The report's two
assignment defects, that the proof's Section 6 characterizes other claims on
Problem 683 in text the read set cut, and that the Lean development's module
`Statements` and its `lean-toolchain` lay outside the read set, are ruled
design limits of a blind read set, not defects; the grader checks the first
against the claim pages and narrows the second by reading the import closure.
Note 1 of the report, that the Lean premise page's one-line statement omits
$s\ne1$, is resolved with no correction: Mathlib proves
`riemannZeta 1 ≠ 0`, so the statement is exact. Note 2 is resolved and
limitation 4 narrowed: Section 6's characterization of the claims of Erdős
(1955) and of Jutila, Ramachandra and Shorey matches their claim pages. The
report's side remarks are confirmed: the paper's Lemma 7 writes
$|\mathrm{Re}(\gamma)|<\frac12$ for $|\mathrm{Im}(\gamma)|<\frac12$, a typo on
which nothing depends; the
strict form of Problem 683's inequality also holds on the range, which the
claim does not assert; and $n=55$ admits no $k$, which the claim never denies.
Limitations 1, 3 and 5 are upheld: the claim is unconditional exactly as far
as the library accepts the Lean theorem, whose proof the review did not read;
Theorem 5's proof is only partly verified; and the reviewer's computations
cover $n\le10^7$ and $9\le k\le20000$ and are cross-checks, not coverage. The
grade also finds that the paper uses its hypothesis at (6.4) as well as in
§6.1, which the subject's locators do not name; the discharge covers the whole
hypothesis, so no correction is needed. It records four disagreements of
detail with the report, none touching the verdict: the Section 6 leg of the
range check makes some comparisons in plain floating point; the premise page
restates the display before Theorem 5 without quotation marks; Mathlib's
definition sits at lines 185 to 186, its docstring and attribute at 182 to
184; and the two assignment defects are design limits. It checks every
sentence of the frozen pages that characterizes a verifier's ruling and finds
none absent or reversed. As an observation outside the reviewed text and the
grade, it flags that the card's How to verify section says that the proof's
Section 6 proves consequences that the card and the claim page state,
including the first instance, while neither states the first instance
$(54,27)$.

Exposures. The review reports that no excluded material reached it and
discloses one fact: a listing of the review folder, made to place its support
files, showed the name of the grading task, which it did not open. The grade
rules that sighting immaterial, finds immaterial the general working
instructions, such as tool and shell rules, that the reviewer received apart
from the assignment, and upholds the reviewer's independence. It records that
the Lean source card's cut Authorship paragraph quotes the development's
author as having found the proof "working with Claude", and that the card
names the claim's author as an AI system, while the reviewer and the grader,
fresh-context instances of a Claude model, helped build none of the
development, the paper, the pages, the assignment or the extraction; it rules
this immaterial, as the Lean card's filed grade ruled the same fact. The
grader's own exposures are recorded as well: it read the five frozen pages in
full with their standing text, the Problem 683 claim pages, the Lean card's
filed statement-fidelity grade and the joint statement; its finding uses the
standing text only for the check of sentences that characterize a verifier's
ruling.

Roles. Reviewer: an independent whole-claim reviewer in a fresh context,
given only its assignment, charged to refute, with no part in the claim, its
proof, the premise pages or the problem page (model: Claude Opus 5.5).
Grader: a distinct grader in a fresh context, given only its grading task,
who wrote none of the pages, the assignment, the extraction or the report and
took no part in the review, the paper or the Lean development (model: Claude
Opus 5.5). Preparer: a preparer distinct from the reviewer, who built the
assignment and the extraction. Author: Plasma AI, as the card records.
Filing: the integrator of this record (model: Claude Opus 5.5), who adds
paths, dates and page metadata and asserts nothing of its own. Author,
reviewer and grader are three distinct roles.

## What the grade accepts

The grade is PASS and accepts the verdict **refutation-failed**. It accepts
that, as the pages stood at 2026-11-25T13:23:02Z, the proof establishes the
card's statement exactly as stated: for all integers $n$ and $k$ with
$1+\frac{22}{25}\sqrt n\log n\le k\le n/2$, with the natural logarithm,
$\binom nk$ has a prime factor $p$ with $n-k+1\le p\le n$; consequently
$P(\binom nk)\ge n-k+1\ge\min(n-k+1,k^{1+c})$ for every $c>0$; and every such
pair satisfies the inequality of Problem 683, as its page reads it
(non-strict, for $1\le k\le n-1$), for every constant $c>0$. Under
`docs/verification.md` "Independence and the assignment", this PASS grade on a
whole-claim review under a refutation charge, with the verdict
refutation-failed, is itself the acceptance for tier 1: the card records tier
1, cites this record and asserts no tier of its own.

The proof rests on two external premises, both supplied at the strength it
consumes: Theorem 5 of Carneiro, Milinovich and Soundararajan
(arXiv:1708.04122v2, §1.2), a refereed theorem read at claims checked and
proof partially verified, with the estimates (6.9) and (6.12) to (6.15), the
values of $J(F)$ and $\|F\|_1$, the contour shift of Lemma 7 and the
computation behind (1.15) not verified and the journal version not compared;
and the Lean theorem `riemannHypothesis`, accepted in the library under the
named exception of `docs/anatomy.md` "Tiers", whose statement was read against
Mathlib's definition and found to give the classical Riemann hypothesis. The
grade does not cover the Lean theorem's proof, its build, its kernel checks or
the public verification records it is accepted on, so the claim is
unconditional exactly as far as the library's acceptance of that theorem; the
unverified parts of Theorem 5's proof, the computation behind (1.15) and the
journal version; Problem 683 itself, which stays open, the instances with
$k<1+\frac{22}{25}\sqrt n\log n$, and any bound of the form $k^{1+c}$; the
proof's Section 6 as a separate result, whose sentences were attacked and
survive; the card's cut sections and the Bears-on rows, beyond the sentences
it checks that characterize a verifier's ruling; and any Lean proof of L297,
which has none.

The grade asks for no correction and attaches no condition. The current
statement, Statement section and proof are the reviewed text.

## Rerunning the reviewer's programs

From the repository root, run

```sh
python3 -I wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_arithmetic.py
python3 -I wiki/theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/verify/whole_statement/util/l297_range_check.py
```

The first prints the exact rational and 50-digit values of the proof's hand
arithmetic, asserts each inequality the review relies on, prints `PASS` and
exits 0 in under a second. The second checks, for every $n\le10^7$, that the
window $[n-k+1,n]$ at the least admissible $k$ holds a prime, that the first
pair is $(54,27)$, and the range and reach sentences of the proof's Section 6
for $9\le k\le20000$; it prints `PASS` and exits 0 in about five seconds. Each
leg can fail: with `--n-max 1000000 --k-max 2000 --constant 0.05` the second
program reports 227 windows without a prime, the first pair $(4,2)$ and 1992
failures of the Section 6 sentences, and with `--constant 2.0` and the same
bounds it reports the first pair $(688,344)$ and range failures from $k=241$;
both runs exit 1. Neither program reads a file.
The grader's rerun with Python 3.14.7 gave the output the report states, and
the integrator reran all four commands from these filed paths on 2026-11-25
with Python 3.14.7, with the same outputs and exit codes. The programs are
cross-checks, not coverage of the statement, and the verdict rests on the
mathematical review.

## Filing edits

The records were written in working storage and are filed under these names:
the report as `review.md` and the grade as `grade.md` in this folder, the
reviewer's support folder `review_support/` as `util/`, its two programs byte
for byte, and the assignment and the extraction under
`../../assets/whole_statement/` as `assignment.md` and `extraction/`, the five
files `01_card.txt` to `05_problem.txt` byte for byte. The grading task stays
in working storage and is not filed. Each working-storage path in the filed
text is replaced by the repository-relative path of the file or folder as
filed here, and each machine-local path of the corpus checkout by `.`, the
repository root. The replaced paths name where each file is filed, not where
it was written; the reviewer and the grader wrote nothing in the repository.
The commit of this repository that the assignment named is replaced by its UTC
date and time, 2026-11-25T13:23:02Z. The edits, file by file:

- `review.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; in section 1, under
  "Frozen subject", the extraction folder; under "Independent computation",
  the support folder, `util/` as filed, and the two programs' paths in the
  list and in their rerun commands. The shortened commands that follow, which
  begin `... l297_range_check.py`, are kept as written.
- `grade.md`: page metadata added at its top and the wiki separator `***`
  after it; under "What was graded", the paths of the report, the two
  programs, the assignment and the extraction folder, and the sentence after
  them, which called them working-storage paths and states instead that they
  are the filed paths. Under "The assignment", in the Exclusions paragraph,
  the quoted name of the working-storage folder is removed, and the sentence
  that held it is rewrapped. The filing notes at the end are kept as the grader
  wrote them and describe the records as graded, before filing. A blank line
  is added before three list items that follow an indented paragraph, so
  that the wiki tool reads each as a new item of its list: under "Contract,
  part by part", the item on the Restatement; and under "Filing notes", the
  items on the working-storage paths and on the observation outside the
  reviewed subject.
- `assignment.md`: in section 3.1, the clause that gave the corpus commit's id
  is removed, since the sentence already names that commit by its UTC
  committer time, 2026-11-25T13:23:02Z, and the paragraph is rewrapped; the
  extraction folder; in section 3.3, item 5, in each of the two commands, the
  corpus checkout, replaced by `.`, and the corpus commit, replaced by
  `<the commit of 2026-11-25T13:23:02Z>`; in section 5, the report's path and
  the support folder, `util/` as filed. The assignment holds no passage of
  instructions about tools, so none is removed.
- `extraction/index.txt`: the five extraction files' paths.

No other byte, date, path, scope or verdict changed. The record names no
commit, tree or blob id of this repository and no per-file hash; the commits
of the Lean development and the Mathlib revisions are the external versions
the review and the grade rely on.

Edits after filing, file by file:

- `review.md`: in section 6, under "External premise 2", in the reading-depth
  item on the proof, the quotation of the proof's terms at the two commits of
  the Lean development, Lean published without a license, is not reproduced;
  the item says that the proof is one term at each commit, to be read in full
  at the source, and that its terms come from modules outside the read set.

No date, path, scope or verdict changed with this edit.

This is the first review record for the claim; there is no earlier filed
record. It confers no review or grade on the card's Significance, Proof
outline, How to verify or Current standing text, on the Bears-on rows, on the
Lean theorem's acceptance on the public verification records, or on the
premises' proofs beyond the reading depths stated above.

The Problem 683 claim page that the grade names as
`wiki/problems/factorials_binomials/E0683/claims/2026_11_25_plasma_ai.md` is
now `wiki/problems/factorials_binomials/E0683/claims/2026_12_03_plasma_ai.md`.
