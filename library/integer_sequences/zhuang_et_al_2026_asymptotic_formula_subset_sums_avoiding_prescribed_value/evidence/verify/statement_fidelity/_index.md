---
name: integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity
desc: |
  The statement review of 2026-12-22 of Zhuang, Li, Cai and Yang's Lean theorem
  on the leading term in Problem 361, verdict refutation-failed, and its grade.
created: 2026-12-22T03:40:04Z
updated: 2026-12-22T05:05:41Z
---

# integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity

[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/_index|..]]

[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/grade|grade]]: The grade passes the review and accepts refutation-failed. It replaces one
sentence of the claim page's Covers and says that the verdict holds once that is
done.

[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/review|review]]: The statement review of 2026-12-22 of Zhuang, Li, Cai and Yang's Lean theorem
on the leading term in Problem 361. Its verdict is refutation-failed. It finds
one sentence of the claim page's Covers imprecise at c >= 1.

***

## What the record is

The review of 2026-12-22 compared the Lean theorem
`Erdos361.Final.erdos361_unconditional` with Problem 361, the result page and
the claim page of Zhuang, Li, Cai and Yang. Its verdict is
**refutation-failed**: the Lean targets state their parts of the text
faithfully, and the theorem answers the problem in part. It found one sentence
of the claim page's Covers imprecise at $c\ge1$ and gave a replacement. The
grade is a **pass**. It accepts the verdict once that sentence is replaced, and
the page now carries the replacement.

The record concerns statements. It does not say that the theorem is proved. The
grade notes that acceptance under `docs/verification.md` "A separate Lean
formalization" also needs a replay receipt, and that it does not stand in for
one. No receipt is held here. The source card accepts the theorem as a named
exception of `docs/anatomy.md` "Tiers" instead, on the public verification
record it names. Neither the review nor the grade assesses that choice.

## Subject custody

The subject was frozen at 2026-12-22T03:38:29Z. It and the assignment are under
`evidence/assets/statement_fidelity/`.

- `mathematical_subject.md` holds the Statement and Formulation of the problem
  page, the Statement section of the result page `erdos361_unconditional.md`,
  and the first paragraphs of Claim and Covers of the claim page
  `2026_12_16_zhuang_et_al.md`. Each extract carries its page's path. The rest
  of the three pages was left out, their standing text included, and the grade
  lists it.
- `Challenge.lean` is the statement file of
  [`dyzz/erdos-361`](https://github.com/dyzz/erdos-361/tree/a27274845ab5c3d995cc07c37b3219f3b29c5247)
  at commit `a27274845ab5c3d995cc07c37b3219f3b29c5247`.
- `assignment.md` maps the two Lean targets to the text and gives the read set,
  the checklist and the report contract.

The reviewer and the grader also read three statement files of that commit,
which are not held here: `CoreJia/Erdos361/Main.lean`,
`E361/Erdos361/Model/Final/Statement.lean` and `E361/Erdos361/W0/Contract.lean`.
They read the definitions the statement uses in Lean `v4.36.0` and Mathlib
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag `v4.36.0`).

## The assignment

`scripts/review/prepare_review.py` wrote the assignment from the standard
template, `scripts/review/templates/assignment_statement_fidelity.md`. It
differs from the template as follows, and the grader's task was changed to
match.

- The template assumes a built copy of a held tree and lets the reviewer compile
  Lean. Here the tree is neither held nor built, so the reviewer read source and
  computed in Python.
- The claim under review includes the result page's Statement section.
- The reviewer could read the development's own statement files.
- The reviewer had to disclose each general instruction file in its context, and
  the grader had to rule on each.

The grade resolves four points in the assignment. None leaves the verdict
unsupported.

- The table calls `exists_nondivisor` the existence of the least positive
  nondivisor. The theorem gives the existence of one, and the definition of
  $q(n)$ takes the least.
- The read set leaves out `Erdos361.W0.Foundations` and the modules between
  `Main.lean` and `Statement.lean`. So the review shows that the development's
  statement files hold the same text as `Challenge.lean`. It does not show that
  the text elaborates to the same terms there. The grade leaves that to the
  mechanical check, and it read no such record. Here that check is Palomar's
  Comparator run, which the source card names and which compares the elaborated
  terms.
- The extracts leave out the pages' text on the preprint, and with it two
  sentences on what the Lean theorem does not state. The review does not cover
  them. The grader read both against the theorem and found them true.
- The assignment speaks of the claim page's Claim paragraph, and that section
  has two paragraphs. The subject holds the first.

## Independence and exposures

The reviewer and the grader are separate instances of Claude Fable 5.2, each in
a fresh context with only its own task. Neither wrote the pages, the assignment
or the Lean development. The author of the pages also prepared the subject and
the assignment and filed this record.

- The reviewer had three general instruction files in its context: a user-level
  file, an organization-level file and this repository's root file. It also had
  its operating instructions, the file names in two folders and the comments in
  the Lean files. The grade rules each immaterial. The grader did not see the
  operating instructions and ruled on the report's account of them.
- The grader had the same three kinds of instruction file, and rules each
  immaterial. It also saw the file names in the report's folder. To check the
  extracts it read the three pages in full as they stood at the freeze, with
  their standing text and other claimants' results. It states that its finding
  uses none of that text.

## The programs

All three are under `util/`. Each was rerun from its filed path on 2026-12-22
and printed exactly what the reports show. The reports give the commands.

- `evaluate_definitions.py`, the reviewer's, mirrors the Lean definitions in
  exact arithmetic and compares them with the claim's formulas on small cases.
  It needs nothing else.
- `compare_statement_text.py`, the reviewer's, compares `Challenge.lean` with
  the development's statement files. It needs a copy of `dyzz/erdos-361` at the
  commit above, which is not held here.
- `grader_scope_capture.py`, the grader's, searches Mathlib and Lean core for a
  declaration that could capture a name `Challenge.lean` uses, and finds none.
  It needs both sources, which are not held here.

## Changes the filing made

`scripts/review/file_record.py` added the page metadata and the separator to
`review.md` and `grade.md`. Nothing else in them changed.

## The reviewed pages now

One sentence differs from the reviewed text. The last sentence of the first
Covers paragraph on the claim page is the grade's replacement, word for word,
and the grade says that it needs no second review. The standing text of the
three pages, which the extracts leave out, now states the acceptance.
