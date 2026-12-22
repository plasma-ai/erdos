---
name: problems/unit_fractions/E0311/claims/evidence/verify/whole_claim
desc: |
  Written proof that the two minima coincide and no finite positive
  limiting exponential rate is possible, using the external theorem.
created: 2026-12-22T05:12:08Z
updated: 2026-12-22T05:43:40Z
---

# problems/unit_fractions/E0311/claims/evidence/verify/whole_claim

[[problems/unit_fractions/E0311/claims/evidence/verify/_index|..]]

[[problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/grade|grade]]: Grade of 22 December 2026. PASS for the full written deduction with
the external premise and the indicated limits on imported definitions.

[[problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/report|report]]: Review of 22 December 2026. The verdict is refutation-failed for
Astra's written disproof using the specified external inequality
at statement depth with the ordinary rational conventions.

***

## Review inputs

The [subject](../../assets/whole_claim/subject.md) gives the Statement
and Claim frozen on 22 December 2026 at 04:37:38 UTC. They agree with
the corresponding passages on the problem and claim pages. The supplied
`verification.md` was `docs/verification.md` that day. The following
filenames refer to reading copies, identified here by their sources.

- `reciprocal-gap.md` was the title and §§1–5 of Astra,
  [No positive limiting exponential rate for reciprocal subset sums near one](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md),
  18 December 2026. The extract joins lines 1 and 11–98, omitting
  the last two sentences on line 44 about verification.
- The six files with suffix `.lean.txt` were the texts listed in the
  [report](report.md) under the source paths of
  [project 06](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta),
  Sutherland's readable edition of 16 December 2026. Only
  `Point.lean` was excerpted, lines 1–27. The theorem [AV] is
  `Arithmetic.V.SharpForm.towerCondition_5` in `AdjoinRange.lean`,
  line 44.
- `tower.md` was the text after **Source.** through the end of the
  Statement on the
  [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5|external result page]].
  This secondary description served for comparison.

## Scope and independence

The independent mathematical reviewer and the distinct grader (both
GPT-6) worked in separate fresh contexts. The reviewer reported no
excluded exposure and the grader found none. On 22 December 2026 the
[review](report.md) at 04:48:47 UTC found **refutation-failed** for
the complete written deduction and the [grade](grade.md) at 04:51:54
UTC was **PASS**. There is no native L-claim premise or computation.

The review covers equality of the minima at every positive integer,
Lemma 1, the bound on distinct large logarithmic errors, exclusion of
every finite positive limit and the precise application to the question.
It takes [AV] at statement depth using ordinary rational conventions.
The imported definitions missing from these six files were outside
this grade. The separate
[rational specialization review](../rational_specialization/_index.md)
addresses that issue. Neither review verifies the proof of [AV] or
assesses the formalization of the disproof.

Filing omitted the local revision identifier and assignment instructions,
recast the subject's scope and source notes declaratively, added links
and formatted filenames. The report and grade gained page metadata and
a separator after the title. Math delimiters use dollars. Mathematical
text, reading limits and verdicts are unchanged.
