---
name: problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim
desc: |
  Review of the sharp exponents of Howe, Huffman, Kohlmeyer and Kruer for
  Problem 875.
created: 2026-12-22T04:47:30Z
updated: 2026-12-22T05:01:40Z
---

# problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim

[[problems/additive_combinatorics/E0875/claims/evidence/verify/_index|..]]

[[problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 875. The proof covers the joint region and both gap
conventions. It uses the restricted-sum theorem of Szemerédi and Vu.

[[problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 875. The proof covers the joint region and both gap
conventions. It uses the restricted-sum theorem of Szemerédi and Vu.

***

## Review inputs

The [frozen subject](../../assets/whole_claim/subject.md) preserves
the Statement, Formulation and Claim as read on 22 December 2026
at 04:35:35 UTC. Its page and line references are to that reading.
The claim page spells out the joint region and the additional conclusions
specified in the subject. The review contract `verification.md` was
`docs/verification.md` as read that day.

- `howe.pdf` was an extract of the
  [17 November 2026 paper](https://hexagonmath.org/pdf/2611.00581v1)
  by Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer.
  Use p. 1 through the definitions of $c_0,p_*,P(c)$ and pp. 2–8 of
  Hexagon 2611.00581v1. The historical discussion and footnotes on
  p. 1 were omitted.
- `sv.pdf` comprised pp. 12–13, 16 and 31–32 of
  [Szemerédi and Vu, arXiv math/0507539v2](https://arxiv.org/pdf/math/0507539v2).
  The definitions and
  [[../library/integer_sequences/szemeredi_2005_long_arithmetic_progressions_sumsets_thresholds_bounds/theorem_7_1|Theorem 7.1]]
  were checked at statement depth. Its use in §4 was verified. The
  proof of this external theorem and comparison with the journal
  edition were outside the review.

The [review](report.md) returned **refutation-failed** and the
independent [grade](grade.md) was **PASS** for the full written
argument. Coverage includes Theorem 1.1, Lemma 2.1, the counting and
arbitrary growth consequences, §7 and both readings of the gap question.
It excludes finer nonpolynomial envelopes and formal verification.

## Arithmetic checks

The report and grade include separate Python 3 checks of the eight
discriminants on p. 5. Each block contains its inputs and uses only
the standard library. The first recovers the coefficients by evaluating
the quadratic at $0,\pm1$. The second clears the denominators directly.
Both give floors $-4812,-3176,-2811,-1988,-1713,-921,-668,-1470$,
one below the respective strict bounds. The report also proves the
required sign on the whole interval by a continuous estimate.

## Filing

The subject omits the local revision identifier and handling directions.
The source descriptions restate the scope of the review. The PDF names
refer to the supplied extracts identified above. No extract is filed
here. Both assessments have page metadata and a separator below the
title. Their shell wrappers were replaced by instructions to run the
unchanged Python blocks from files. The grade omits a sentence about
relative paths in the original folder. No mathematical check, date,
scope or verdict changed.
