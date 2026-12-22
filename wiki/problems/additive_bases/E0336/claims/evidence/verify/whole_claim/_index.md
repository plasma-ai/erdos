---
name: problems/additive_bases/E0336/claims/evidence/verify/whole_claim
desc: |
  Review of the transfer, upper bound and periodic example for Problem 336.
created: 2026-12-22T06:05:09Z
updated: 2026-12-22T06:05:09Z
---

# problems/additive_bases/E0336/claims/evidence/verify/whole_claim

[[problems/additive_bases/E0336/claims/evidence/verify/_index|..]]

[[problems/additive_bases/E0336/claims/evidence/verify/whole_claim/grade|grade]]: Grade of the whole written proof review for Problem 336.

[[problems/additive_bases/E0336/claims/evidence/verify/whole_claim/report|report]]: Independent review of the compact group argument and its application.

***

## Scope and verdict

On 22 December 2026 the independent [reviewer](report.md) (GPT-6)
returned **refutation-failed** at 05:35:05 UTC. A separate
[grader](grade.md) (GPT-6) gave **PASS** at 05:39:56 UTC. Each worked
in a fresh isolated context. The checks cover the complete
[written proof](../../assets/whole_claim/derivation.md) and its
application to the Statement, including the least fixed length,
attainment for every $r\ge2$ and the limit $1/3$.

The [subject](../../assets/whole_claim/subject.md) identifies the
mathematical claim by its earlier statement on Colin Snyder's page.
The argument examined is Plasma AI's. The checks do not assess
Snyder's argument, the reported repairs to Lev, any formalization,
the source history or priority.

The project owner authorized acceptance on independently reviewed
and graded written evidence without a Lean proof. Plasma AI made
both checks.

## Inputs and filing

The review assumes the analysis statements listed in the subject
at lines 51–64, ordinary measure theory and elementary mathematics.
These include Haar measure and continuity of translations, weak
compactness of probability measures, Stone–Weierstrass, density in
$L^2$, Parseval and the unitary spectral theorem. The proof supplies
its own growth, covering and transfer arguments.

The freeze was at 05:31:34 UTC on 22 December 2026. In both records
`subject.md` and `derivation.md` refer to the two files linked above,
`verification.md` to
[the contract](../../../../../../../../docs/verification.md) and
`report.md` to the adjacent review. Filing replaces the subject's
administrative header at lines 3–6 with a reading guide and adds page
metadata and separators to the review and grade. The mathematical
extracts, line references and all 369 lines of the proof are unchanged.
