---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/grade
title: "Problem 824 — grade of the statement review"
desc: |
  Grade of statement fidelity for Problem 824.
created: 2026-12-22T04:43:54Z
updated: 2026-12-22T04:43:54Z
---

# Problem 824 — grade of the statement review

***

**PASS** for `report.md` beside this grade in the source card's
`evidence/verify/statement_fidelity/`. The challenge states the full
affirmative answer under the problem's Formulation.

## Subject and independence

I graded the report on 2026-12-22 at 04:02 UTC as an independent mathematical
grader (GPT-6). I had a fresh context, separate from the authors and the
reviewer, and no role in producing the subject or report. I read only the
frozen extracts, comparison files, verification rules, notice and final
report. The reviewer (GPT-6) records a separate fresh context, unchanged
inputs, the permitted and actual reading, and no excluded exposure. The
supplied material gives no indication of contamination.

The subject frozen on 2026-12-22 at 03:54:18 UTC comprises
`wiki/problems/arithmetic_functions/E0824/_index.md` lines 27–38,
`claims/2026_10_14_xu.md` lines 35–45 under that problem, and
`Challenge.lean` and `comparator.json` from the source card's
`evidence/assets/erdos_824_formalization.tar.gz`. I applied
`docs/verification.md` under “A separate Lean formalization”, item 5.

## Grounds

- The configuration selects `Erdos824.h` and `Erdos824.erdos_824`.
  In `Challenge.lean` lines 14–16, the two half-open intervals and strict
  ordering give each positive increasing pair below the cutoff exactly once.
  Coprimality requires gcd one. `ArithmeticFunction.sigma 1` sums all positive
  divisors, including the number itself. The pair $(14,23)$ has equal sums
  of 24 and unequal proper-divisor sums. It enters just above 23. The report
  correctly preserves separate pairs with the same sum and rejects pairs
  sharing a prime factor.
- Lines 18–19 give a threshold for each positive real loss and a strict
  inequality at every natural at or above that threshold. The exponent and
  bound are real. The report correctly derives the logarithmic exponent
  and explains why a uniform threshold would change the claim.
- The report identifies the reversal of power monotonicity for losses above
  two. Independently, for such a loss the natural bound forces a positive
  integer count at the ceiling of each sufficiently large real cutoff. That
  count is unchanged at the cutoff and is at least one, while the real power
  is below one. For smaller losses and at two, ceiling preserves the required
  weak comparison of powers. Restriction to natural cutoffs gives the converse.

The restatement, checklist, derivations, attack, premises and verdict meet
the review contract for this scope. The reasoning uses standard Mathlib
meanings and elementary inequalities. It consumes no local theorem or
external proof and requires no computational reproduction.

## Limits

This grade covers statement fidelity alone. The challenge's `sorry` and the
configured axioms establish no proof. I did not inspect the solution module
or check a build, comparison or kernel replay. Separate evidence must link
the proof to this target and its definitions. This grade confers no tier.
