---
name: problems/analysis/E1038/claims/evidence/verify/whole_claim
desc: |
  Review of Theorem 1.1 of Darvas, Peng and Tao and the use of Elbert's bound
  in Problem 1038.
created: 2026-12-22T04:20:27Z
updated: 2026-12-22T04:32:36Z
---

# problems/analysis/E1038/claims/evidence/verify/whole_claim

[[problems/analysis/E1038/claims/evidence/verify/_index|..]]

[[problems/analysis/E1038/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1038. The infimum is defined by the contact equations. The
paper's 30-place decimal is rounded. The supremum uses Elbert's published
theorem.

[[problems/analysis/E1038/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1038. The infimum is defined by the contact equations.
The paper's 30-place decimal is rounded. The supremum uses Elbert's
published theorem.

***

## Review inputs

The [frozen subject](../../assets/whole_claim/subject.md) identifies
the two claims and the material examined on 22 December 2026 UTC.
It preserves the original decimal with an ellipsis, which the
[review](report.md) and [grade](grade.md) find correct only as a
rounded value. The review contract was `docs/verification.md` as read
that day. The input names in the records refer to the source pages,
excerpts and program versions listed in the subject. The repository
holds none of those third-party files.

The reviewer and grader read Theorem 1.1 and its proof from §2
through Appendix C in the 20 July 2026 edition by Darvas, Peng
and Tao. They checked the parts of Terence Tao's 27 December 2025
note needed for the infimum. For the supremum they checked the
statement of Elbert's theorem on pp. 299 and 320 of Part II and
verified its application to the strict set. Elbert's proof and
Tao's separate proof of the supremum were outside the review.

## Independent numerical proof

Run the [reviewer's calculation](check.py) from this directory with
Python 3.13.12, as in the report and grade.

```sh
nice -n 19 python3 -I -B "$(pwd -P)/check.py"
```

All inputs are in the file. The only import is `math.isqrt`.
The full calculation takes about one second on a single core.
Raw integer bounds are in units of $10^{-64}$. The check encloses
the contact roots and their signs, proves the three-atom comparison
on 1,238 boxes plus a separate corner, and checks seven endpoint
inequalities on four boxes, one line and one boundary value.
A failed bound or exhausted subdivision raises an error. The report
derives the symbolic identities and the complex logarithm branches
by hand.

The six programs in the authors' directory listed in the subject
were read as text. The review certifies no run of them or particular
FLINT build. The authors' `contact_isolator.py` is outside the subject.
Neither the driver nor its five programs use it.

## Filing

The subject omits a local revision identifier and handling instructions
and describes the supplied certificate filenames in the past tense.
The report and grade have page metadata and a separator below the
title. Extra blank lines in the report were removed. The independent
program is unchanged. All checks, dates, qualifications and verdicts
are preserved.
