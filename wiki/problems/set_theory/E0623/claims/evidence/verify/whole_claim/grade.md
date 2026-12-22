---
name: problems/set_theory/E0623/claims/evidence/verify/whole_claim/grade
title: "Problem 623 — Grade of the free-set and consistency review"
desc: |
  Grade for Problem 623. The proof gives both relative consistency results.
  Independence uses the consistency of ZFC with a measurable cardinal.
created: 2026-12-22T02:43:23Z
updated: 2026-12-22T02:43:23Z
---

# Problem 623 — Grade of the free-set and consistency review

***

**PASS** for the report and its independence record. The
**refutation-failed** verdict covers the equivalences in ZFC and both
relative consistency conclusions on the stated literature premises.
Independence from ZFC follows assuming the consistency of ZFC with a
measurable cardinal.

## Record and scope

I graded the adjacent `report.md` on 2026-12-22 UTC as an independent
mathematical grader (GPT-6). I worked in a fresh context distinct from
the author and the proof reviewer (GPT-6). I had no part in writing the
proof or the review. My complete allowed and actual reading consisted of
`verification.md`, `subject.md` and `report.md` for each of Problems 623
and 514. The reviewer records a separate fresh context with only the
rules and frozen subjects of these two problems. Neither problem supplies
a premise for the other. I found no indication of excluded exposure.

I checked the following excerpts frozen at 2026-12-22 02:32:00 UTC.

- `wiki/problems/set_theory/E0623/_index.md`, lines 25–28.
- `wiki/problems/set_theory/E0623/claims/2026_06_04_lee.md`, lines 49–62.
- `library/set_theory/lee_2026_erdos_problem_623_free_subset_property/lee_2026_erdos_problem_623_free_subset_property.md`,
  lines 13–15, 29–300 and 314–316, version of 4 June 2026.
- `library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_2_2.md`,
  lines 15–26, and `theorem_4_4.md` in that directory, lines 15–25.
  The subject also supplies Scott's implication, Gödel's constructibility
  facts and the qualification on independence.

## Checks supporting the grade

The report covers the whole claim, identifies the external assumptions,
rederives the delicate implications and gives a finding for each checklist
item. I tested the following points.

1. **Avoiding the input.** The case split in Proposition 2.2 uses
   inclusive containment. For an empty value or a singleton already
   in the input, the free-set condition imposes no constraint there.
   Choosing the least unused ordinal makes the new function legal,
   including at the empty input. Every actual violation of freedom
   prescribes the offending value. Conversely, input avoidance turns
   the singleton condition into exclusion from the whole independent
   set. Transport by bijection and thinning preserve the needed property.
2. **Recovering every forbidden point.** A countably infinite set of
   ordinals can have a last element. Taking its first $\omega$ elements makes
   every finite prefix extendible, even after excluding the witness.
   For any finite subset $A$ of this thinned set, the size
   $2^i(2|A|+1)$ uniquely codes the required index and input size.
   For nonempty $A$, filling above $\max A$ while omitting the witness
   makes $A$ the initial segment of the padded set, even if it had gaps
   in the original order. The empty input only needs $2^i$ other points.
   This proves the difficult direction of Proposition 3.1. The reverse
   is restriction to a smaller class of maps.
3. **The structure may exceed $\kappa$.** Finite terms are evaluated in
   the full universe before intersecting their values with $\kappa$.
   Each uses finitely many parameters, possibly none. Over a fixed finite
   input there are at most $\mu$ terms for infinite $\mu$, even singular.
   Conversely, the operations for all positive arities and the unary
   constants together have size at most $\mu$. A second point is always
   available for a unary constant. Closure is monotone, so a free set
   of size at least $\lambda$ can be thinned to exactly $\lambda$.
   The equivalence uses infinite $\mu$ only after the singleton step.
   This gives precisely the ordinal, signature and size requirements of
   Koepke's definition at $\omega_\omega=\aleph_\omega$.
4. **Consistency transfer.** The report correctly challenges a literal
   demand for a generic filter over an arbitrary given model. Under the
   ordinary forcing reading of Koepke's Theorem 4.4, a condition in the
   iteration forces the free-subset property. A contradiction from ZFC
   and the positive answer would use finitely many axioms. Each is
   forced, and the equivalences hold in the extension, so that condition
   would force a contradiction. This justifies the transfer without a
   transitive model or preservation of the original $\aleph_\omega$.
   In reverse, Theorem 2.2 gives a measurable in an inner model, enough
   to interpret the required finite fragments of ZFC with a measurable.
5. **Negative answer.** Inside $V=L$ an inner model containing all
   ordinals contains the entire universe by constructibility. Scott's
   theorem excludes a measurable there. The contrapositive of Theorem
   2.2 and the equivalences give the negative answer internally. Gödel's
   result transfers consistency from ZFC, and restriction to ZFC gives
   the converse. This direction alone would not establish independence.

The report's account of Koepke's definitions and theorems matches the
supplied excerpts from pages 1198, 1201 and 1204 of the 1984 paper. I checked their
application and the stated Scott and Gödel inputs at statement level.
I did not reconstruct these external proofs, authenticate transcriptions
or establish consistency of a measurable cardinal. There is no consumed
local claim or computational evidence requiring a separate check.
