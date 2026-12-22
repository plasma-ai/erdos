---
name: problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates
desc: |
  A second check of An's use of Theorem 2.1 and a separate
  assessment of the alternate spectral deduction.
created: 2026-12-22T05:47:04Z
updated: 2026-12-22T06:05:09Z
---

# problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates

[[problems/diophantine_problems/E0672/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates/grade|grade]]: Both spectral deductions pass within the scope of their
respective premises. The grade covers no full formalization.

[[problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates/report|report]]: Focused review of the spectral deductions. The first uses a
written literature theorem. The second is separate.

***

## Scope

The [subject](../../assets/spectral_estimates/subject.md) identifies
the two spectral arguments, source versions and supplied filenames.
The problem and claim were extracted on 22 December 2026 at
05:03:01 UTC. The additional sources were fixed at 05:22:39 UTC.
The guide was `docs/verification.md` as read that day. The first
paper and the four classical excerpts were the same as for the
[whole review](../whole_claim/_index.md).

An independent mathematical reviewer (GPT-6) completed the
[report](report.md) at 05:39 UTC. A distinct GPT-6 grader
[passed both deductions](grade.md) at 05:43 UTC, each within its
stated hypotheses. They worked in separate fresh contexts.

## Written argument

The first **refutation-failed** verdict concerns §§2–4 of An's
version 1. It takes (1) of §1 and the power hypothesis as inputs.
It checks the rational specialization of Theorem 2.1 on p. 9 of
OpenAI's [spectral height preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
including stability at equality, the scalar calculation and the
first two layers at each prime. For the evaluation ring see also
[the companion on powerful progressions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf),
§§2.1–2.3, pp. 7–12, Lemmas 2.3 and 2.7 with $K=\mathbb Q_p$.
Both papers are dated 14 December 2026.

The global inequality is an external premise at claims checked
depth. The reviewer inspected parts of its derivation and the
underlying comparisons. The calibration argument, joint window
estimate and underlying geometric construction lack complete proof
coverage here. The report records the individual reading depths.
The reviewer found no dispute with the premise. The grade supports
its use as stated. Neither verdict proves that premise independently.

## Separate argument

The second **refutation-failed** verdict concerns a replacement
assuming the inequality in the supplied Lean extracts with the
stated place conventions. The weighted implication assumes its
certificate hypotheses. The seventeen certificates, further searches,
transitive imports and a full formalization check are outside this
grade. The written solution uses none of this argument.

## Filing

The five complete spectral source texts were supplied without live
links or annotations. The copy of the second argument's TeX omitted
line 32 and lines 2140–2159 on attribution and audits. Application
files omitted axiom print commands. These were reading copies only.
The subject omits the internal revision identifier and assignment
instructions and states the scope declaratively. The report and
grade gained page metadata and a separator below the title. Inline
and display mathematics use dollar delimiters. The mathematical
text, qualifications, dates and verdicts are unchanged.
