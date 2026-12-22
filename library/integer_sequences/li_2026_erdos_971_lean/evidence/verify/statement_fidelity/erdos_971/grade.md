---
name: integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/grade
title: "Problem 971 — statement review grade"
desc: |
  Pass for the statement review covering Li's full result and the
  affirmative answer to Problem 971.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# Problem 971 — statement review grade

***

**PASS** for the independent statement review in `report.md` beside this
grade. I agree with its **refutation-failed** verdict. The challenge states
the full affirmative answer under the residue-class convention.

## Subject and independence

I graded the report on 2026-12-22 at 04:39:39 UTC as an independent grader
(GPT-6) in a fresh context. I had no part in writing the challenge, source
proof or review. The reviewer (GPT-6) records a separate fresh assignment,
no authorship or prior reliance, an unchanged subject and no excluded
exposure. The allowed and actual reading, scope, assumptions and limitations
are explicit. I found no evidence of contamination. My only substantive
inputs were the supplied report, `subject.md`, `docs/verification.md` and
the two comparison files below.

The subject was frozen on 2026-12-22 at 04:36:54 UTC. Under items 5 and 7
of “A separate Lean formalization” I checked the following files relative
to `library/integer_sequences/li_2026_erdos_971_lean/`.

- `evidence/assets/comparator/comparator.json` selects only
  `Erdos971.erdos_971` from `Erdos971.Challenge` against `Erdos971.Main`.
- `evidence/assets/comparator/Challenge.lean` imports only Mathlib.
  The closed target at line 29 reaches both `Erdos971Statement` and
  `leastCongruentPrime`. The report examines both despite the empty list
  of separately selected definitions.

## Checks

The report matches the actual result excerpt in `erdos_971.md`, lines
18–29. The positive real constants are fixed before the eventual quantifier.
A natural tail can start at the larger of its cutoff and two, and every
integer cutoff at least two gives such a tail. The finite set counts each
reduced residue below the modulus once. The real lower bound on the count
is inclusive. The prime bound is strict and uses the natural logarithm.
These are also exactly the requirements of
`wiki/problems/integer_sequences/E0971/claims/2026_09_28_li.md`, lines 34–37.

For a nonempty class of primes the natural infimum is its minimum, including
the representative when prime. An empty class gives zero and cannot pass
the positive threshold. The equivalence therefore needs no external
existence theorem. I checked the boundary example at modulus five. With
the threshold at eleven, the minima 11, 2, 3 and 19 give exactly one
success, which attains the proposed lower bound.

The Statement in `wiki/problems/integer_sequences/E0971/_index.md`, lines
25–32, asks for a positive proportion for every large modulus. It leaves the range
of “values of a” implicit. The report explicitly counts distinct residue
classes having a least prime. Its attack on the coprimality restriction
succeeds in showing equality of counts on a tail. A prime in a nonunit
class divides the modulus. For $k$ distinct prime factors, the product
bound $d/\varphi(d)\le k+1$ follows by ordering them, and
$d\ge 4^{k-2}$ gives $k+1\le 3+\ln(d)/\ln 4<\ln d$ eventually.
Thus all such primes fall below the threshold. Counting repeated integer
representatives or assigning infinity to missing primes would be different
conventions outside the finding.

## Limits

The report supplies the restatement, clause checks, independent attacks,
checklist and premise assessment. The finite example tests conventions
only. No computational evidence or local theorem is needed for this
comparison. I relied on the supplied extracts and ordinary Lean and Mathlib
semantics. I did not inspect the archive, solution, imported sources or
receipt, run a build or replay, or establish identity with the solution's
elaborated declarations. This grade covers statement fidelity alone.
