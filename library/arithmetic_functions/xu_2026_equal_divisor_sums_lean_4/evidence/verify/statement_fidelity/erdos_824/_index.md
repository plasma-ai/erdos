---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824
desc: |
  Review and grade comparing Xu's full result, the claim and Problem 824
  with the selected Lean theorem and counting function.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/_index|..]]

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/grade|grade]]: Pass for the comparison with Xu's full result and the affirmative
answer to Problem 824, including real cutoffs.

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/report|report]]: Independent comparison of the proposed Problem 824 result, claim
and problem with the selected Lean statement.

***

## Review inputs

The [frozen extracts](../../../assets/statement_fidelity/erdos_824/subject.md)
of 22 December 2026 at 04:36:54 UTC include the Statement and
Formulation of
[[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]],
the mathematical assertion in
[[../wiki/problems/arithmetic_functions/E0824/claims/2026_10_14_xu|Xu's claim]]
and the proposed Statement of
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824|Xu's result]].
Lines 51–66 of the extracts match the complete Statement on the
result page byte for byte. The review covers that section alone
on the result page.

The [archive](../../../assets/erdos_824_formalization.tar.gz)
holds the supplied `Challenge.lean`, `comparator.json`, `NOTICE`
and `LICENSE` at its root. The review contract was
`docs/verification.md` as read on 22 December 2026.

The [report](report.md) compares `Erdos824.h` and
`Erdos824.erdos_824` with all three passages. The independent
[grade](grade.md) passes the full affirmative answer, including
the passage from integer to real cutoffs. The
[kernel replay](../../replay_receipt.md) checks the proof separately.

In both records `subject.md` denotes the frozen extracts above.
Filing replaced the internal revision in that file with its UTC date
and time. All mathematical text and line numbers are unchanged.
Filing added page metadata and a separator after each title and
corrected the report path in the grade to name the report in this
directory. The original path names the first review. No finding,
scope or verdict changed.
