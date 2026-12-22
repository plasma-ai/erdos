---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/grade
title: "Problem 1101, first question — statement review grade"
desc: |
  Grade for Problem 1101. The review covers the polynomial question and
  eventual growth beyond every fixed power under the positive integer
  convention.
created: 2026-12-22T03:22:07Z
updated: 2026-12-22T03:22:07Z
---

# Problem 1101, first question — statement review grade

***

**PASS** for focused statement fidelity. Graded 2026-12-22T03:09:02Z by an
independent grader (GPT-6).

I graded
`library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/report.md`,
examined 2026-12-22T03:07:16Z against the subject frozen 2026-12-22T03:06:07Z.
I used the supplied extracts of the problem Statement, the claim and
`superpolynomial.md`, the task metadata excerpt, the card's
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`, and `docs/verification.md`.

I was separate from the authors, the preparer of the comparison statements
and the reviewer. I graded in a fresh context confined to the supplied
materials. The reviewer records the same separation from authorship, the
allowed and actual reading, unchanged inputs and no excluded exposure.
I found no indication of contamination. The report meets the focused
review contract.

## Findings

The configuration selects both declarations reviewed. The report checks
the common definitions at lines 33–57 against the positive integer sieve.
Pairwise coprimality with a later modulus above one excludes zero. A unit
forces the product to vanish and the strict gap condition then forces
infinite descent. The logarithm estimate makes the remaining product
positive. Counting over complete periods and subtracting the reciprocal
tail proves infinitely many survivors, so the enumeration cannot run out.

The cutoff attack succeeds in identifying a possible rounding error and
resolves it. The ceiling preserves precisely the eligible left endpoints,
including gaps crossing the cutoff. It adds at most one to the factor
count. The stated threshold absorbs that one with half the tolerance,
uniformly over all gap indices, while preserving strictness.

`Bounty.Sieve1101.Finish.superpolynomial` (lines 65–66) gives an eventual
bound for each fixed power. Increasing the power absorbs the index shift
and excludes a constant times a fixed power even along unbounded indices.
The increasing example correctly separates this consequence from mere
failure of eventual polynomial boundedness. `Bounty.target` (lines 69–71)
negates the equivalence with true, so it denies existence of a good sieve
with any fixed polynomial bound. This answers the first question in full
under the stated convention. The growth rates alone leave the second
question open.

## Limits and permitted use

I found no unresolved gap in the statement comparison. The positive
integer convention is explicit. The signed-modulus discussion is a
one-way reduction, and the rate example asserts no sieve construction.
This grade supports the statement-review part of external formal proof
acceptance for both declarations. The challenge uses placeholder proofs.
The displayed task metadata and configuration cannot establish equality
with the submitted types and definitions. That link and proof validity
require separate verification. I checked no build, replay, proof or axiom
audit. This grade alone confers no formal acceptance or tier.
