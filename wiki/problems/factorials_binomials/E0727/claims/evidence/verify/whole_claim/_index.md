---
name: problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim
desc: |
  Review of the infinitude assertions for $k=3$ and $k=2$ in Johan Land's
  September 2026 manuscript.
created: 2026-12-22T06:32:21Z
updated: 2026-12-22T06:38:29Z
---

# problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim

[[problems/factorials_binomials/E0727/claims/evidence/verify/_index|..]]

[[problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 727. The written proof gives infinitely many solutions for
$k=3$ and uses the same integers for $k=2$.

[[problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 727. The written proof gives infinitely many solutions
for $k=3$ and uses the same integers for $k=2$.

***

## Review inputs

The [frozen subject and analytic premise](../../assets/whole_claim/subject.md)
give the Statement, Claim and Covers read on 22 December 2026 UTC, frozen
at 06:20:45. The [verification contract](../../../../../../../../docs/verification.md)
was read that day.

The reading copy `Land.pdf` comprised the mathematical text of §§1–7,
pp. 1–7, of Johan Land's
[6 September 2026 manuscript](https://github.com/beetree/math_erdos_727/blob/2c0f2bbbbba46f82011a232233bd0c852c197439/erdos_727_partial_proof.pdf),
posted 7 September. It omitted the status paragraph on p. 1 and the
post-proof material on p. 8. The matching `Land.tex.txt` was the
[TeX source](https://github.com/beetree/math_erdos_727/blob/2c0f2bbbbba46f82011a232233bd0c852c197439/erdos_727_partial_proof.tex),
lines 1–591 with lines 66–71 blanked. The two readers used the
mathematical text and the credits supplied with the subject.

The external premise in `NIST.md` is the prime number theorem for
fixed arithmetic progressions and the unrestricted count. The readers
checked the supplied statements of (27.12.5), (27.12.8) and (6.2.8)
in the NIST Digital Library of Mathematical Functions, version 1.2.9
of 15 December 2026. Their proofs were outside the review. The
[report](report.md) derives the reciprocal sums and weighted limit,
and treats the varying primes in the carry calculation separately.

## Findings

On 22 December 2026 UTC an independent GPT-6 reviewer reported
**refutation-failed** for each infinitude assertion. A distinct GPT-6
grader in a separate fresh context gave the [grade](grade.md) of
**PASS** for both. The review checks the five estimates in §7,
the passage to infinitely many distinct integers for $k=3$ and the
transfer to $k=2$. It includes all finite residue checks. No outside
computation or formal proof is used.

The [[problems/factorials_binomials/E0727/claims/2026_09_07_land|reviewed claim]]
is partial. Neither the counting statement as a separate result, the
Lean development, historical priority, other values of $k$ nor Dai's
argument received a verdict.

## Filing

The subject omits the private revision and handling instructions.
It describes the scope in prose, marks reading-copy names as code and
appends the supplied text of `NIST.md` under a subordinate heading.
Edition links and locators stand in place of the PDF and TeX copies.
Filing added page metadata and separators to the report and grade
and adjusted display spacing. Their wording, calculations, dates and
verdicts are unchanged.
