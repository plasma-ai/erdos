---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify
desc: |
  Statement review and Plasma AI's reported checks of the 41 Problem 1160
  targets by Lean's kernel and con-ron. No independent replay receipt is
  filed.
created: 2026-12-17T08:50:21Z
updated: 2026-12-20T02:20:52Z
---

# group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/_index|..]]

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement_fidelity/]]: Independent statement-fidelity review of the 41 Problem 1160 targets, with its grade of record and a second grade.

***

The subject is the [held tree](../assets/erdos_1160_formalization.tar.gz).
The
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
of 2026-12-17 compares the 41 targets with the mathematical statements,
the claim page and the problem. It includes the report and two grades.
The verdict is refutation-failed for statement fidelity. The formal
coverage is partial. The four inputs to the general reduction remain
hypotheses.

## Source verification

The held commit is Plasma AI's [commit of 20 December 2026 UTC](https://github.com/plasma-ai/erdos-1160/commit/9227238a3b0f33dab835ff61abf13090d9863b58).
Relative to the first public commit
`4adc0f7d55d1036cea15475f9c030da1bb107dc2`, it changes `README.md`,
`formalization.yaml`, the paper with its TeX source and six Lean files
under `Erdos1160/`. The Lean changes give new proofs of five theorems
and add four auxiliary theorems. None of the five is among the 41
targets, and no statement of theirs changes. `Challenge.lean`,
`Solution.lean`, `comparator.json`, the other 6,125 Lean files, the
build configuration and the scripts are unchanged. The paper changes its
abstract, one sentence on earlier work, its credits and its statement on
the use of AI. Its theorems are unchanged.

The review notes report their results for the Lean sources in the tree.
Those sources are the ones of Plasma AI's
[report of 19 December 2026 UTC](https://github.com/plasma-ai/erdos-1160/commit/4b0bf5cc7be91047ab9f697038a699f8da3d5274).
The notes give neither a run date nor the exact commit checked.

The [review notes](https://github.com/plasma-ai/erdos-1160/blob/9227238a3b0f33dab835ff61abf13090d9863b58/formalization.yaml#L426-L443)
state that the human project lead checked the statements in
`Challenge.lean` against the problem. This check is Plasma AI's own.
The notes report a clean Lean build and a successful axiom check. Comparator
accepted the 41 selected theorems with Lean's own kernel, with its
sandbox disabled. The axiom check also covers the separate four-input
theorem. Its hypotheses remain open in the formalization. Separately,
`blueprint/verify.sh` reproduced the pointwise calculation logs.

The notes also report that con-ron from Lean 4.37.0-rc2, run directly
on the Comparator export, accepted the 41 selected theorems and
everything they depend on. The formalization pins Lean v4.35.0, so
con-ron is a checker from a later toolchain. NanoDa and con-leche were
not run on these sources. The notes add that NanoDa ran out of memory on
an earlier version of them. The report contains no per-target output from
`Replay.lean`. No independent build and replay receipt is filed here.
