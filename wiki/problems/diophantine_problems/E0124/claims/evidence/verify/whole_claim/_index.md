---
name: problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim
desc: |
  Review of the cutoff-zero deduction and Theorem 1 on finite deletion.
created: 2026-12-22T05:43:40Z
updated: 2026-12-22T05:43:40Z
---

# problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim

[[problems/diophantine_problems/E0124/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/grade|grade]]: Grade for the review of the two written arguments for Problem 124.

[[problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/report|report]]: Review of the two written arguments for Problem 124.

***

## Review inputs

The [extracts and source locators](../../assets/whole_claim/subject.md)
give both formulations, the two claim statements and the complete
cutoff-zero deduction frozen on 22 December 2026 at 04:52:30 UTC.
The review contract was `docs/verification.md` as read that day.
The extracts omit the private revision identifier and initial
handling instructions. The report and grade retain their full
text with page metadata and a separator added.

**A.** Plasma AI wrote the elementary deduction from the gap argument
in Aristotle's proof posted by Boris Alexeev. This part needs only
geometric sums and addition of integer intervals.

**B.** The written proof is
[[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1|Theorem 1]]
of Howe, Huffman, Kohlmeyer and Kruer, 12 December 2026, Sections
1–27 and Appendix A, pp. 1–85. The extracts identify the five
supporting papers by version and original page numbers. The reviewer
checked the statements and their applications, including the degree
and curve facts as given in the manuscript.

## Verdicts

Plasma AI's independent [review](report.md) returned
**refutation-failed** separately for A and B, including their
applications to the modified Statement. The independent
[grade](grade.md) was **PASS** for each. The two GPT-6 readers
worked in separate fresh contexts. The review excludes the
underlying proofs of the literature premises, the alternate
argument by Elias and any formal verification.

## Independent finite checks for B

The review appendix contains all numerical inputs, one Python
block and the command to run it from the directory containing
`report.md`. It requires Python 3.9 or later and its standard
library. Neither reader ran the authors' optional programs.

Both readers ran the independent calculation. It checked all
41 transfer bounds on the 2,048-cell grid, enumerated 251,221
choices below the cost limit and found six possible lists.
The bit convolutions covered 312 independent cases and 33 with
a relation. The original calculation exited 0. Each of the five
single changes recorded in the grade caused an assertion to fail
and exited 1.
