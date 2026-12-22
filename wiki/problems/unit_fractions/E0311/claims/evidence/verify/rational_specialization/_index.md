---
name: problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization
desc: |
  Review of the declaration, its rational interpretation and the
  deduction of the height inequality in Astra's Lemma 1.
created: 2026-12-22T05:12:08Z
updated: 2026-12-22T05:43:40Z
---

# problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization

[[problems/unit_fractions/E0311/claims/evidence/verify/_index|..]]

[[problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/grade|grade]]: Grade of 22 December 2026. PASS for the focused review of the
theorem's meaning over the rationals and its use in Lemma 1.

[[problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/report|report]]: Review of 22 December 2026. The verdict is refutation-failed for the
deduction of Lemma 1 from the named external theorem and for the
mathematical restatement of that theorem.

***

## Review inputs

The [subject](../../assets/rational_specialization/subject.md) identifies
the editions, excerpts and source paths frozen on 22 December 2026 at
05:01 UTC. The supplied `verification.md` was `docs/verification.md`
that day. The short filenames in the [report](report.md) refer to the
following reading copies.

- `lemma.md` was §2 of Astra's
  [paper of 18 December 2026](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md#L27-L60)
  through line 60, omitting the final two sentences of line 44.
  Its mathematical text agrees with §2 of the whole review's extract.
- `tower.md` and the six project 06 files supplied in the
  [whole review](../whole_claim/_index.md) were identical in this
  reading set. Lines 10–45 of `tower.md` give the mathematical statement.
  Five additional project files and the selected source and reference
  rows in `references.tsv` trace imports, declaration uses and external
  bindings in
  [Sutherland's readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta).
- `Mathlib.txt` and `Lean.txt` were numbered excerpts from
  [the project's Mathlib edition](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612)
  and the installed Lean 4.34.1 sources. The report gives original
  line numbers for the definitions and results used. The comparison
  assumes the installed Lean sources correspond to that release.

## Scope and independence

An independent mathematical reviewer and a distinct grader (both GPT-6)
worked in separate fresh contexts. The reviewer reported no excluded
exposure and the grader found none. On 22 December 2026 the
[review](report.md) at 05:04–05:06 UTC found **refutation-failed**
for the mathematical restatement and for the implication from the
external theorem to Lemma 1. The [grade](grade.md) at 05:07 UTC
was **PASS**. There is no native L-claim premise or computation.

The review checks the imported meanings, place choices, finite support,
exceptional alternative, graph construction and aggregate bound. It
takes the external theorem and Mathlib results at **claims checked**
depth. It identifies a source dependency in the Vojta proof. Acceptance
of the written deduction also relies on the edition and reported checks
documented on the
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5|external result page]].
The focused verdict covers neither those checks nor the rest of
Astra's disproof.

Filing recast the subject's question and reading instructions as a
scope description. The report and grade gained page metadata and a
separator after the title. Math delimiters use dollars. Mathematical
text, reading limits and verdicts are unchanged.
