---
name: problems/integer_sequences/E0538/claims/evidence/verify/whole_claim
desc: |
  Review of the reconstruction of Snyder's matching construction.
created: 2026-12-22T05:33:48Z
updated: 2026-12-22T05:33:48Z
---

# problems/integer_sequences/E0538/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0538/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0538/claims/evidence/verify/whole_claim/grade|grade]]: Grade of the independent review of the fixed-cap argument.

[[problems/integer_sequences/E0538/claims/evidence/verify/whole_claim/report|report]]: Independent review of the finite bounds and their fixed-cap application.

***

## Scope and verdict

On 22 December 2026 the independent [reviewer](report.md) (GPT-6)
found **refutation-failed** at 05:27:56 UTC. A distinct [grader](grade.md)
(GPT-6) gave **PASS** at 05:31:29 UTC. Both had fresh isolated contexts.
The grade covers the entire derivation and the application to the
modified Statement for every fixed $r\ge2$. It leaves the exact maximum,
leading constant and dependence on a varying cap undetermined.

## Inputs and filing

The [subject](../../assets/whole_claim/subject.md) and
[derivation](../../assets/whole_claim/derivation.md) are the unchanged
texts frozen at 05:25:53 UTC on 22 December 2026. The extracts date
from 04:57:20 UTC. In both records the short names `subject.md` and
`derivation.md` refer to those files, `verification.md` to
[the contract](../../../../../../../../docs/verification.md) and
`report.md` to the adjacent review. Filing adds page metadata and
separators to the review and grade.

The derivation reconstructs Erdős's weighted count and the construction
credited to Colin Snyder and Star Fleet Math. Its source notes identify
the report and archive consulted as text. The reviewers used only the
supplied mathematics and elementary background. They did not assess
the original sources, attribution, priority or a Lean development.
