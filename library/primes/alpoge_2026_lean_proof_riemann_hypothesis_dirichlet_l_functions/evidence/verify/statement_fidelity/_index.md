---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity
title: Statement-fidelity review and grade of the five Alpöge Lean theorems
desc: |
  The statement-fidelity review of 2026-11-25 of the five Lean theorems at
  both pinned commits against their result pages' readings, verdict
  refutation-failed for each, its distinct grade, PASS for each with one
  correction to the card's Scope section, and the reviewer's quotation check.
tags: []
sources: []
created: 2026-11-25T08:28:26Z
updated: 2026-11-26T22:18:14Z
---

# Statement-fidelity review and grade of the five Alpöge Lean theorems

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/_index|..]]

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/grade|grade]]: PASS for each of the five statements. The report meets the whole contract,
its reviewer was independent, and the grader's own reading of the Lean and
Mathlib sources finds every page's reading faithful at both commits. The
card's Scope sentence on non-abelian and automorphic L-functions is
overstated and takes the correction given here.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/review|review]]: The reviewer's report of 2026-11-25 comparing the five Alpöge Lean theorems,
at both pinned commits, with their result pages' readings and the card's
scope text: verdict refutation-failed for each, with wording weaknesses P1
and P2 on two result pages and the overstated card sentence C1.

***

This record assesses six pages of the library as they stood at
2026-11-25T05:23:37Z, the freeze, each named by its repository-relative path;
the pages also changed later that day, so the record gives the time. They are
the source card
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`
and its five result pages in the same folder, `riemann_hypothesis.md`,
`riemann_zeta_eq_zero_re.md`, `l_function_ne_zero_of_half_lt_re.md`,
`l_function_eq_zero_re.md` and `l_function_eq_zero_re_of_is_primitive.md`. The
subject is the cut of them that `docs/verification.md` "Independence and the
assignment" prescribes for a reviewer: each result page's title, description
and Statement section, which are the readings of the five claims, and the
card's title, description and the paragraphs that say what the five theorems
are and what they cover. The standing, read-status, source, authorship and
terms text and the Bears-on sections were cut. The Lean side is `src/Main.lean`
and `src/Statements.lean`, with `lean-toolchain` and `lake-manifest.json`, of
<https://github.com/leanprover-community/riemann-hypothesis> at the archive
commit `40e56bab026552e089d7afcfeff08d2defb9c005` and at the cleanup commit
`fcb6eac7534875d32d68030967e2deae6d686151`, read against Mathlib at the
revisions they pin, `0df444a360eaa60ab8c11dca51a86af692955474` (tag `v4.33.1`)
and `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` (tag `v4.37.0-rc1`), and against
Lean core at the tags `v4.33.1` and `v4.37.0-rc1`. These external versions are
the ones the review and the grade rely on.

The files filed here:
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/review|review]],
the reviewer's report, verdict **refutation-failed** for each of the five
statements: at both commits each declaration says what its page's reading says,
with every definition unfolded to Mathlib's and Lean core's objects, an
explicit verdict on every item of the audit checklist and on every canonical
failure mode and named pattern for each statement, the weakest steps rederived
and the strongest attacks given, and the findings P1, P2 and C1 and the
read-set limits L1 to L3;
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/grade|grade]],
the distinct grade of that report, dated 2026-11-25: PASS for each of the five
statements, the reviewer's independence upheld, the grader's own reading of the
Lean, Mathlib and core sources finding every reading faithful at both commits,
P1 and P2 confirmed as wording weaknesses that need no correction, C1 confirmed
with a replacement sentence, and the limits narrowed or closed in part; and,
under `util/`, outside the wiki's pages, the reviewer's quotation check
`check_quotes.sh`, which checks every line of Lean the five pages quote against
its source at both commits and compares the four definitions of
`src/Statements.lean` between them. The assignment the review answered,
`assignment.md`, and the frozen extraction it read, `extraction/` (the index
`index.txt` and the six files `00_card.txt` to
`05_l_function_eq_zero_re_of_is_primitive.txt`), are retained under
[`../../assets/statement_fidelity/`](../../assets/statement_fidelity/assignment.md),
outside the wiki's pages. The extraction is a snapshot of the reviewed text:
each file is its page's text at the freeze with every cut marked, and within the
kept text the current pages differ from it only in the last two sentences of the
card's Scope paragraph: the sentence that takes the grade's correction C1 and
the sentence after it, a rewording that the grade does not cover.

Exposures. The review reports no exposure to excluded material and discloses
two facts: one listing of the assignment's folder, which showed only the
assignment and the extraction folder, and general working instructions in its
context (coding style and communication guidance) that carry nothing about the
subject. The grade rules the instructions immaterial and independence upheld.
It also records that the extraction folder in working storage held five older
files that the assignment told the reviewer not to open, which the reviewer did
not list and which hold no standing, acceptance or verification text; that an
earlier review and grade of the same subject were read by neither the reviewer
nor the grader, so the grade rests on this report alone and on no second cycle;
and that the card's cut Authorship paragraph quotes the development's author as
having found the proof "working with Claude", while the reviewer and the
grader, fresh-context instances of a Claude model, took no part in the
development, the pages or the extraction, a fact the grade rules immaterial.
The grader's own exposures are recorded as well: it read the full frozen pages
with their standing text, and a task text that summarized the report's verdicts
and findings; its finding uses none of the standing text.

Roles. Reviewer: the statement-fidelity reviewer, in a fresh context, given
only its assignment, charged to refute, with no part in the card, the result
pages or the Lean development (model: Claude Opus 5.5). Grader: a distinct
grader in a fresh context, given only its grading task, who wrote none of the
pages, the extraction or the report and took no part in the Lean development
(model: Claude Opus 5.5). Extraction preparer: a preparer distinct from the
reviewer, whose index names the source paths and the cut. Filing: the
integrator of this record (model: Claude Opus 5.5), who adds paths and dates,
applies the grade's correction C1 to the card and asserts nothing of its own.
Author, reviewer and grader are three distinct roles.

## What the grade accepts

The grade accepts that, at the archive commit with Mathlib `v4.33.1` and at the
cleanup commit with Mathlib `v4.37.0-rc1`, each of the five declarations says
what its page's reading says, as the six pages stood at 2026-11-25T05:23:37Z:
`riemannHypothesis`, that every zero of $\zeta$ other than $-2,-4,-6,\ldots$
has real part $1/2$; `riemannZeta_eq_zero_re`, the same statement with
Mathlib's definition written out and $n$ ranging over $0,1,2,\ldots$;
`LFunction_ne_zero_of_half_lt_re`, that no Dirichlet $L$-function of any
modulus $N\ge1$ vanishes in $\operatorname{Re}s>1/2$, apart from the principal
character's pole at $s=1$; `LFunction_eq_zero_re`, that every zero of every
Dirichlet $L$-function, primitive or not, with $0<\operatorname{Re}s<1$ has
real part $1/2$; and `LFunction_eq_zero_re_of_isPrimitive`, the same for
primitive characters.

The judgment concerns statements only. It does not say that any theorem is
proved, and it assesses no build, kernel check or axiom report. It warrants no
tier, since the subject is a library card's result pages and not a native
claim; under `docs/anatomy.md` "Tiers" it supplies only the graded
fresh-context fidelity finding. Documented independent acceptance under that
section's rebuild rule also needs a local rebuild and kernel replay, which
this record does not supply; the card accepts the theorems instead under the
section's named exception for an external Lean proof, on the published
verification records it names, and this finding is the statement review that
exception requires. It covers none of the Bears-on rows and none of the
release facts the grade lists as unchecked: the release date, the
announcement's length, the absence of a paper, the fourteen-part archive and
the word "community".

The grade's correction C1 replaces the card's Scope sentence on Dedekind zeta
functions of non-abelian number fields, Hecke, Artin, Hasse--Weil and other
automorphic $L$-functions with the sentence the grade gives, word for word, and
the card's standing discloses that this sentence differs from the reviewed text;
made so, the grade says, the correction leaves the grade in force. The card's
standing also discloses that the sentence after it, the last of the Scope
paragraph, differs from the reviewed text: it is a rewording that the grade does
not cover. P1 and P2 need no correction for the grade, and the result pages keep
the reviewed wording: a rewording of a page's title, description or Statement
section would be a change to an examined reading, which this grade would not
cover.

## Rerunning the reviewer's quotation check

From the repository root, with a clone of
<https://github.com/leanprover-community/riemann-hypothesis> that holds both
commits and with network access to `raw.githubusercontent.com`, run

```sh
sh library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/util/check_quotes.sh \
  library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction \
  <a clone of the development> "$(mktemp -d)"
```

The script takes the lines of Lean that the extraction files `01_*.txt` to
`05_*.txt` quote, reads `src/Main.lean` and `src/Statements.lean` at each commit
from the clone with `git show`, and fetches
`Mathlib/NumberTheory/LSeries/RiemannZeta.lean` at each pinned Mathlib
revision, the two fetches running back to back. It prints `found` or `MISSING`
for each quoted line at each commit, then whether the four definitions of
`src/Statements.lean` are identical between the commits, and exits 0 only when
every line is found and the definitions agree. The review records `found` for
all 18 quoted lines at both commits and `identical (4 definitions)`, exit 0.
The grader's rerun, with a 3-second pause before each fetch, gave the same
output, and on a copy of the extraction with one constant and one theorem type
changed it printed `MISSING` for both lines at both commits and exited 1. The
integrator reran the command above from these filed paths on 2026-11-25, with
the same output and exit 0. The script reads text only and builds nothing.

## Filing edits

The records were written in working storage and are filed under these names:
the report as `review.md` and the grade as `grade.md` in this folder, the
support script as `util/check_quotes.sh` byte for byte, and the assignment and
the extraction under `../../assets/statement_fidelity/` as `assignment.md` and
`extraction/`, the six files `00_card.txt` to
`05_l_function_eq_zero_re_of_is_primitive.txt` byte for byte. Each
working-storage path in the filed text is replaced by the repository-relative
path of the file or folder as filed here, apart from the working-storage root
the assignment names, which has no counterpart here and is replaced by words;
each machine-local path is replaced by a repository-relative path or, for the
clone of the Lean development, by the words `<a clone of the development>`. The
commit of this repository that the assignment and the extraction index named
is replaced by its UTC date and time, 2026-11-25T05:23:37Z. The replaced paths
name where each file is filed, not where it was written; the reviewer wrote
nothing in the repository. The edits, file by file:

- `review.md`: page metadata added before its first heading, which is kept,
  and the wiki separator `***` after that heading; in section 1.2, the
  extraction folder; in section 1.4, the clone in the reviewer's `git show`
  command; in section 1.7, the assignment's folder, which the report wrote in
  shortened form and which is `../../assets/statement_fidelity/` as filed,
  with that list item rewrapped; in section 1.8, the script's path and, in the
  rerun command, the script, the extraction folder and the clone.
- `grade.md`: under "What was graded", the paths of the report, the script,
  the assignment and the extraction folder, and the sentence after them, which
  called them working-storage paths and states instead that they are the filed
  paths. The filing notes at the end are kept as the grader wrote them and
  describe the records as graded, before filing. Under "Rulings on the
  report's findings and limits", a blank line is added before the item on L2,
  so that the wiki tool reads it as a new item of the list.
- `assignment.md`: in section 2, the extraction folder; in section 3.1, the
  corpus commit, replaced by its UTC date and time with its paragraph
  rewrapped, and the seven extraction files; in section 3.3, the clone in the
  command of item 3, and in the three commands of item 6 the corpus checkout,
  replaced by `.`, the repository root, and the corpus commit, replaced by
  `<the commit of 2026-11-25T05:23:37Z>`; in section 3.4, the working-storage
  root, replaced by the words "the working storage that holds this assignment",
  and the clone; in section 5, the report's path and the support folder,
  `review_support/` in working storage, which is `util/` in this folder. The
  closing section of shell rules, which are instructions to the reviewer's
  tooling and no part of the review, is removed.
- `extraction/index.txt`: the corpus commit, in its opening paragraph and at
  each of the six entries, replaced by its UTC date and time, and the six
  extraction files' paths.

No other byte, date, path, scope or verdict changed. The record names no
commit, tree or blob id of this repository and no per-file hash; the commits
of the development and the Mathlib revisions are the external versions the
review and the grade rely on.

Edits after filing, file by file:

- `review.md`: in section 2.1, the quotation of the four definitions of
  `src/Statements.lean` is not reproduced; after the paragraph on the
  definitions' lines stand a paragraph that names the four definitions with
  that file and the pinned commit, states each in ordinary mathematics and says
  that the full text of each is to be read at the source, and a block of their
  header lines, before the quotation of Mathlib's definition, which the words
  before it name as a definition: "and Mathlib's definition, quoted from" where
  the review wrote "and Mathlib's, quoted from".
- `../../assets/statement_fidelity/extraction/02_riemann_zeta_eq_zero_re.txt`,
  `03_l_function_ne_zero_of_half_lt_re.txt`, `04_l_function_eq_zero_re.txt` and
  `05_l_function_eq_zero_re_of_is_primitive.txt`: the quotation of the
  declaration and the definition its type names is not reproduced; after the
  sentence that introduces it stand a block of the declaration's header and the
  definition's header line, and a bracketed line that names the definition with
  its file and the pinned commit, states it in ordinary mathematics and says
  that its full text is to be read at the source. The quotation check reads
  every line of Lean in the extraction files' Lean blocks, so it checks these
  header lines.
- `../../assets/statement_fidelity/extraction/index.txt`: after its sentence
  "Nothing else was added.", one sentence says that a quotation of Lean
  published without a license was replaced in some files by a block of header
  lines and one bracketed line.
- `riemann_zeta_eq_zero_re.md`, the result page: its Statement section and
  description write "every integer $n\ge0$" where the reviewed text wrote
  "every natural number $n$", since the page no longer quotes the Lean line
  that showed $n$ ranging over Lean's natural numbers, which start at 0; the
  paragraph of `review.md` and the bracketed line of
  `02_riemann_zeta_eq_zero_re.txt` added above use the same words.
- This page: two of its statements above are no longer so. The current pages
  do not keep the reviewed wording: the Statement sections of the four result
  pages other than `riemann_hypothesis.md` quote only header lines, with the
  sentence introducing them reworded, and that of `riemann_zeta_eq_zero_re.md`
  is reworded as the item above says, so the kept text of the extraction
  differs from the current pages beyond the card's Scope paragraph; the card's
  standing discloses these changes, which the grade does not cover. And the
  extraction files' Lean blocks now hold 11 lines, header lines among them,
  where the review checked 18, so a rerun of the quotation check reads 11
  lines; the counts of the review, the grade and the integrator's rerun above
  are those of the files as filed.

No date, path, scope or verdict changed with these edits.

This is the first statement-fidelity record for the card; there is no earlier
filed record. It confers no review or grade on the Bears-on rows, on the card's
acceptance of the theorems on the public verification records, or on their
proofs.
