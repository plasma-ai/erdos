---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify
desc: Kernel replay, statement-fidelity and full-scope review records for the eight Problem 122 targets.
created: 2026-12-02T23:26:00Z
updated: 2026-12-04T02:18:57Z
---

# arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/_index|..]]

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/_index|full_scope/]]: Second-cycle review and grading of the Problem 122 claim as an answer to the whole question.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt|replay_receipt]]: Successful pinned build, Comparator, axiom checks and empty-environment
kernel replay of the eight Problem 122 targets.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/_index|statement_fidelity/]]: Independent statement-fidelity review and grading for the eight Problem 122 targets.

***

The records here check the formalization held in the
[archive](../assets/erdos_122_formalization.tar.gz) one step at a time. The
replay receipt records its rebuild, Comparator's check of the eight targets
against `Challenge.lean` and their kernel replay from an empty environment. The
statement-fidelity review compares the targets with the problem page's
Statement, modified Statement and Notes and the claim page's Claim and Covers
paragraphs; the full-scope review asks, of the same subject, whether the
targets answer the question as the Statement poses it.

The [replay receipt](replay_receipt.md) is kept as filed. Its count of the Lean
files compiled from source, "The formalization itself and its two vendored
libraries, 806 Lean files", is the count of the vendored files alone: the held
archive `../assets/erdos_122_formalization.tar.gz` lists 847 Lean files, 806
under `vendor/` (792 in `vendor/OAI/` and 14 in
`vendor/PrimeNumberTheoremAnd/`) and 41 of the project's own, `Challenge.lean`,
`Solution.lean` and 39 under `Erdos122/`.
