---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify
desc: |
  Kernel replay and statement-fidelity records for the two Problem 1132
  theorems, with the Palomar registry's run of the first, reported and not
  counted.
created: 2026-12-02T23:06:00Z
updated: 2026-12-07T22:41:48Z
---

# polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/_index|..]]

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/registry/_index|registry/]]: Copies of the Palomar registry's entry record and verification run report
for the Problem 1132 target, read on 2026-12-05; reported, not counted.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/registry_record|registry_record]]: The Palomar registry's sandboxed rebuild and Comparator check of
Erdos1132.nested_unbounded_excess at the pinned commit, accepted by the Lean
and nanoda kernels with the three standard axioms; it and the authors' own
Comparator runs are reported, not counted.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|replay_receipt]]: Successful pinned build, Comparator, axiom checks and empty-environment
kernel replay of the Problem 1132 target, and the compile of the
second-question theorem.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt_2|replay_receipt_2]]: Successful pinned build, Comparator check against the corpus's own statement
file, axiom check and empty-environment kernel replay of the second-question
theorem, with a repeat of the first theorem's checks.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/_index|statement_fidelity/]]: Independent statement-fidelity review and grading for the Problem 1132 target.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/_index|statement_fidelity_2/]]: Independent statement-fidelity review and grading for the Problem 1132 second-question theorem.

***

The records here check the formalization held in the
[archive](../assets/erdos_1132_formalization.tar.gz) one step at a time. The
replay receipt records its rebuild, Comparator's check of the target against
`Challenge.lean`, its kernel replay from an empty environment and the compile
of the second-question theorem. The statement-fidelity review compares the
target with Problem 1132's Statement and Formulation and the Claim and Covers
paragraphs of Plasma AI's claim page. The registry record gives the Palomar
registry's verification run of the same commit, reported and not counted; that
run compared only the first theorem. The second receipt and the second
statement-fidelity record check the second-question theorem against the
corpus's own statement file: the receipt records its Comparator check and kernel
replay, and the review compares it with the problem's second question and part
(ii) of Gu's claim.
