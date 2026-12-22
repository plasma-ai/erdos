---
name: problems/additive_bases/E0345/claims/evidence/verify/whole_claim
desc: |
  Review of Theorem 1.1 on sums of distinct powers, including the local
  correction in Lemma 2.1.
created: 2026-12-22T04:48:11Z
updated: 2026-12-22T05:02:25Z
---

# problems/additive_bases/E0345/claims/evidence/verify/whole_claim

[[problems/additive_bases/E0345/claims/evidence/verify/_index|..]]

[[problems/additive_bases/E0345/claims/evidence/verify/whole_claim/grade|grade]]: PASS on 22 December 2026 for the whole-claim review, excluding the false
radial identity and the numerical prefactor in (2.1).

[[problems/additive_bases/E0345/claims/evidence/verify/whole_claim/report|report]]: The written review of Problem 345 on 22 December 2026 returned
refutation-failed for the whole theorem with a correction to Lemma 2.1.

***

## Review inputs

The [frozen extracts and source locators](../../assets/whole_claim/subject.md)
identify `subject.md`, frozen on 22 December 2026 at 04:33:26 UTC.
The contract `verification.md` was `docs/verification.md` as read
that day. Both readers received the six prints listed there. The
mathematical grader also read the [independent review](report.md).
The file labels identify the copies used. No reading copies are
included here.

The subject was the written proof of
[[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|Theorem 1.1]]
in the 8 November manuscript at the 10 November posting. The readers
checked five outside statements and their applications. Kim supplies
finiteness of the largest exception. Fan and Pollack supply the
unconditional bound (4). Belov and Konyagin's short note supplies the
cosine bound. Nair and Tenenbaum state Shiu's estimate. Lev supplies
the interval for the sum of distinct sets. Proofs of these premises,
the longer Belov–Konyagin paper, Shiu's original and the authors'
formalization were outside the examination.

## Verdict

The independent mathematical reviewer (GPT-6) examined the subject
at 04:37–04:41 UTC on 22 December 2026 and reported **refutation-failed**
for the full theorem and its application. The separate mathematical
grader (GPT-6) gave the [grade](grade.md) **PASS** at 04:44:33 UTC.
They worked in separate fresh contexts and disclosed no excluded exposure.

The first equality in the proof of Lemma 2.1 on p. 2 is false. The
displayed series is the log modulus of a product with $\rho$ applied
to each exponential factor. The review gives a counterexample to the
radial evaluation and uses the correct product in the next inequality.
The verdict covers the resulting bound and excludes the numerical
prefactor of (2.1). It yields arbitrarily large indices of strict
decrease and makes no density assertion.

## Filing

The subject omits the internal revision and handling instructions.
It retains the Statement and Claim verbatim. Their mathematical text
agrees with the problem and claim pages. The proof and premise directions
are restated as source locators and reading scope. Filing added page
metadata, title separators and line wrapping. The grade omits one
adjective about circulation. The mathematics, dates and verdicts are
unchanged.
