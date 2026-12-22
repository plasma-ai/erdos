---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_996/grade
title: "Problem 996 statement fidelity grade"
desc: Pass for the Problem 996 statement review. The negative answer covers only part of the stronger Claim.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 996 statement fidelity grade

***

**PASS** for independence and the full statement review contract.
I accept **refutation-failed** for the result Statement and the full negative
answer to Problem 996 under the conventions below. The type covers only part
of the mathematical Claim. No correction is required for this verdict.

## Record and independence

Graded on 2026-12-21 at 22:09 UTC. Under
`library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`,
I graded `evidence/verify/statement_fidelity/erdos_996/report.md` against
the Statement of `erdos_996.md` and the external `erdos-996/Challenge.lean`
for PALOMAR-2026-12-09-000008-v1, declaration `Erdos996.erdos_996`.
The 2026-12-21 UTC freeze also supplies the Statement in
`wiki/problems/analysis/E0996/_index.md` and the Claim in
`wiki/problems/analysis/E0996/claims/2026_12_01_leung.md`.

I am the independent grader (GPT-6), distinct from the author and statement
reviewer (GPT-6). I had no part in preparing the subject or report. In a
fresh isolated context I read only the assignment and its extracts, the
verification contract, the challenge and the report. The reviewer records
a separate fresh context, no prior construction or use, the allowed reading
and no outside exposure. The assignment charges refutation and supplies all
three comparison texts without standing, prior judgments or advocacy.
The challenge comments add no evidence. I found no sign of contamination
or missing mathematical input. I rely on the supplied source mapping.

## Contract and mathematical checks

The report identifies its subject, restates the negation and addresses the
canonical modes, named patterns and problem-specific checklist. It derives
three vulnerable transfers and tests a concrete obstruction at zero. It
records assumptions, reading depth and limits. No ledger premise, external
proof inference, batch ordering or computation enters the comparison.
The retained reasoning suffices without a reproduction program.

- Negating the nested implications gives a witness pair for each positive
  real exponent. Both the gap and the eventual bound must hold. Failure of
  almost-everywhere convergence to the mean requires positive measure of
  failure, with no prescribed alternative limit. This matches the result.
- The integer interval includes both endpoints and both frequency signs.
  On the unit circle the characters have modulus one, so L² integrability
  gives finite coefficients and a bounded finite sum. The error has finite
  extended norm. Conversion to real therefore preserves it. The reciprocal
  power is positive eventually, which suffices for the stated big O.
- With the stated measure conventions, fractional parts identify interval
  integration with Haar probability. Each nonzero integral multiplier
  preserves null preimages by partition into equal branches and reflection
  when needed. Countably many samples still admit one common null set.
  The strict gap forces positivity after at most one further step. Even a
  prefix of zeros contributes only a fixed sum divided by N. Removing any
  fixed prefix rescales the tail average by a factor tending to one and adds
  a vanishing term. This works in both directions. Shrinking a uniform gap
  ratio toward one handles a non-strict ratio bound.
- Symmetric sums commute with conjugation, so each real component inherits
  the bound. Almost-everywhere success of both would give complex success.
  Real witnesses embed back, and centering preserves the error and failure.
  Thus even the real interval formulation with increasing sequences and
  Hadamard gaps throughout receives a full negative answer.

## Limit of the verdict

A common mean-zero pair with increasing powers of two, every exponent and
almost-everywhere failure would suffice. The type allows different pairs
for different exponents, general lacunary sequences and positive-measure
failure. The report correctly uses its examples to distinguish those
conditions without claiming to disprove the stronger assertion.

This grade assumes the stated meanings of the imported operations. It
does not check elaboration, solution identity, a build, kernel replay or
any manuscript. The challenge contains a placeholder. Proof validity is
separate from statement sufficiency. I make no standing or tier decision.
