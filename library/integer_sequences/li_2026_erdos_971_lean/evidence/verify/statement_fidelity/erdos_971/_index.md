---
name: integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971
desc: |
  Review and grade comparing Li's full result, the claim and Problem 971
  with the selected Lean statement.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971

[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/_index|..]]

[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/grade|grade]]: Pass for the statement review covering Li's full result and the
affirmative answer to Problem 971.

[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/report|report]]: Independent comparison of the Problem 971 result, claim and question
with the selected Lean statement.

***

## Review inputs

The [frozen extracts](../../../assets/statement_fidelity/erdos_971/subject.md)
of 22 December 2026 at 04:36:54 UTC include the complete Statement of
[[integer_sequences/li_2026_erdos_971_lean/erdos_971|Li's result]],
the mathematical passage from
[[../wiki/problems/integer_sequences/E0971/claims/2026_09_28_li|his claim]]
and the Statement of
[[../wiki/problems/integer_sequences/E0971/_index|Problem 971]].
The [challenge](../../../assets/comparator/Challenge.lean) and
[configuration](../../../assets/comparator/comparator.json) are the
same files used for the [kernel replay](../../replay_receipt.md).

The [report](report.md) compares `Erdos971.erdos_971` and both local
definitions with all three passages. The [grade](grade.md) passes
that comparison for the full affirmative answer, counting each
reduced residue class once. The independent reviewer and grader
used the same inputs and the contract in `docs/verification.md`
as read on 22 December 2026. The grader also read the report.

In both records `subject.md` denotes the frozen extracts above.
Filing replaced the internal revision in that file with its UTC date
and time. All mathematical text and line numbers are unchanged.
Filing added page metadata and a separator after the title of each
record. The report and grade retain their original wording.
